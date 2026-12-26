#!/usr/bin/env python3
"""Run a manual verification batch. No scheduling or Git publishing."""
import argparse
from datetime import datetime, timezone, timedelta
import fcntl
import hashlib
import json
import os
import re
from pathlib import Path
import shutil
import subprocess
import tempfile
from urllib.parse import urlsplit
import uuid

from update_readme import START, END, PROGRAM_URL, REPORTS_URL, render

BASE = Path(__file__).resolve().parent
JST = timezone(timedelta(hours=9))
DECISIONS = ('要検討', '要実測', '保留', '対象外')
ICONS = dict(zip(DECISIONS, ('🔵', '🟢', '🟡', '🔴')))
BACKENDS = ('codex', 'gemini', 'agy')
MAX_CONSECUTIVE_FAILURES = 3


def write_json(path, data):
    atomic_write(path, json.dumps(data, ensure_ascii=False, indent=2) + '\n')


def atomic_write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = None
    try:
        with tempfile.NamedTemporaryFile('w', encoding='utf-8', dir=path.parent, delete=False) as f:
            temp = Path(f.name)
            f.write(text)
        os.replace(temp, path)
    finally:
        if temp:
            temp.unlink(missing_ok=True)


def identity(item):
    return item['source'] + '|' + item['key']


def item_time(value):
    if not value:
        return None
    try:
        stamp = datetime.fromisoformat(value.replace('Z', '+00:00'))
    except (AttributeError, TypeError, ValueError):
        return None
    return stamp if stamp.tzinfo else stamp.replace(tzinfo=timezone.utc)


def newest_items(items):
    # A collection run shares one fetched timestamp across all sources.
    earliest = datetime.min.replace(tzinfo=timezone.utc)
    return sorted(items, key=lambda it: (item_time(it.get('fetched')) or earliest,
                                         item_time(it.get('event_time')) or earliest),
                  reverse=True)


def pending_items(items_path, reviewed, since_hours=None, newest_first=False, now=None):
    unique = {}
    if not items_path.exists():
        return []
    cutoff = (now or datetime.now(timezone.utc)) - timedelta(hours=since_hours) if since_hours else None
    for number, line in enumerate(items_path.read_text(encoding='utf-8').splitlines(), 1):
        if not line.strip():
            continue
        try:
            item = json.loads(line)
            key = identity(item)
            if not all(isinstance(item.get(k), str) and item[k] for k in ('source', 'key', 'title', 'url')):
                raise ValueError('required fields missing')
        except (ValueError, KeyError, TypeError) as e:
            raise ValueError(f'items.jsonl line {number}: {e}') from e
        url = urlsplit(item['url'])
        if url.scheme not in ('http', 'https') or not url.hostname or url.username or url.password:
            raise ValueError(f'items.jsonl line {number}: invalid URL')
        if key in reviewed:
            continue
        if cutoff is not None:
            fetched_dt = item_time(item.get('fetched'))
            if fetched_dt is None or fetched_dt < cutoff:
                continue
        unique[key] = item
    return newest_items(unique.values()) if newest_first else list(unique.values())


def validate_result(result, items):
    if not isinstance(result.get('summary'), str) or not result['summary'].strip():
        raise ValueError('empty summary')
    candidates = result.get('candidates')
    if not isinstance(candidates, list):
        raise ValueError('missing candidates')
    expected = {identity(it) for it in items}
    actual = [c.get('id') for c in candidates]
    if len(actual) != len(set(actual)) or set(actual) != expected:
        raise ValueError('candidate IDs do not match input')
    for c in candidates:
        if c.get('decision') not in DECISIONS or c.get('verification_status') not in ('complete', 'failed'):
            raise ValueError('invalid decision/status')
        for key in ('change', 'reason', 'environment', 'next_action'):
            if not isinstance(c.get(key), str) or not c[key].strip():
                raise ValueError(f'missing {key}')
        for key in ('claims', 'negative', 'unknowns', 'sources'):
            if not isinstance(c.get(key), list):
                raise ValueError(f'missing {key}')
        for key in ('claims', 'negative', 'unknowns'):
            if not all(isinstance(x, str) for x in c[key]):
                raise ValueError(f'invalid {key}')
        if c['verification_status'] == 'complete' and not c['sources']:
            raise ValueError('complete candidate without evidence')
        for source in c['sources']:
            u = urlsplit(source['url'])
            if u.scheme != 'https' or not u.hostname or u.username or u.password:
                raise ValueError('invalid source URL')
            checked = datetime.fromisoformat(source['checked_at'].replace('Z', '+00:00'))
            if checked.tzinfo is None or checked > datetime.now(timezone.utc) + timedelta(minutes=5):
                raise ValueError('invalid source timestamp')
            if not isinstance(source.get('finding'), str) or not source['finding'].strip():
                raise ValueError('missing source finding')
    return candidates


def md(text):
    # Keep untrusted titles and model output from injecting tables, HTML, or summary markers.
    return (str(text).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
            .replace('|', '&#124;').replace('\n', ' ').replace('\r', ' ')
            .replace('[', '\\[').replace(']', '\\]'))


def safe_url(url):
    return url.replace(' ', '%20').replace('(', '%28').replace(')', '%29').replace('<', '%3C').replace('>', '%3E')


URL_IN_TEXT = re.compile(r'https?://[A-Za-z0-9._~:/?#@!$&*+,;=%+-]+')


def prose(text):
    """Render URLs separately so Japanese punctuation never becomes part of a link."""
    text = str(text)
    parts, offset = [], 0
    for match in URL_IN_TEXT.finditer(text):
        url = match.group().rstrip('.,;:!?')
        end = match.start() + len(url)
        parts += [md(text[offset:match.start()]), '[出典](' + safe_url(url) + ')']
        offset = end
    parts.append(md(text[offset:]))
    return ''.join(parts)


def brief(text, limit):
    """Remove inline citations before shortening a table cell; keep full citations in detail."""
    text = URL_IN_TEXT.sub('', str(text))
    text = re.sub(r'[（(]\s*[、,]?\s*(?:取得日|確認日)?\s*\d{4}-\d{2}-\d{2}[^）)]*[）)]', '', text)
    text = re.sub(r'[（(]\s*[）)]', '', text).strip()
    return md(text[:limit]) + ('…' if len(text) > limit else '')


def render_reports(result, items, run_id, now):
    index = {identity(it): it for it in items}
    by_id = {c['id']: c for c in result['candidates']}
    candidates = [by_id[identity(it)] for it in newest_items(items)]
    complete = sum(c['verification_status'] == 'complete' for c in candidates)
    counts = [sum(c['decision'] == d for c in candidates) for d in DECISIONS]
    stamps = [s['checked_at'] for c in candidates for s in c['sources']]
    evidence = max((datetime.fromisoformat(t.replace('Z', '+00:00')) for t in stamps), default=None)
    input_times = [stamp for it in items if (stamp := item_time(it.get('fetched')))]
    input_time = max(input_times).astimezone(JST).isoformat() if input_times else '未記録'
    status_line = f'検証完了 {complete}件 ／ 検証不能 {len(candidates)-complete}件。'
    if complete < len(candidates):
        status_line += ('検証できなかった候補は、次回以降の抽出条件を満たす場合に再試行します。'
                        f'{MAX_CONSECUTIVE_FAILURES}回連続で失敗を記録した候補は除外します。')
    summary = ['## 最新の検証', '', '| レポート更新日時（JST） | 出典の最終確認日時（JST） | 最新の検知日時（JST） |', '| --- | --- | --- |',
               f'| {now:%Y-%m-%d %H:%M:%S} | {evidence.astimezone(JST).isoformat() if evidence else "未確認"} | {input_time} |', '',
               status_line, '',
               '| 要検討 | 要実測 | 保留 | 対象外 |', '| :---: | :---: | :---: | :---: |',
               '| ' + ' | '.join(f'{n}件' for n in counts) + ' |', '', prose(result['summary']), '',
               '| 新着 | 更新内容 | 判定 | 評価環境 |', '| --- | --- | --- | --- |']
    for c in candidates:
        it = index[c['id']]
        status = ICONS[c['decision']] + ' ' + c['decision']
        if c['verification_status'] == 'failed':
            status += '（検証不能）'
        summary.append(f"| New [{md(it['title'])}]({safe_url(it['url'])}) | {brief(c['change'], 140)} | {status} | {brief(c['environment'], 100)} |")
    summary += ['', '> [!NOTE]', '> 投稿者の測定・第三者による再現・利用者の実測を区別します。「要検討」は、採用の決定や性能の優位性を示すものではありません。', '',
                f'**[詳細レポート](judgments/{run_id}/README.md)**', '']
    for c in candidates:
        if c['unknowns']:
            summary.append(f"- **{md(index[c['id']]['title'])}：** 未確認 — {brief('／'.join(c['unknowns']), 160)}")
    detail = ['# 検証レポート', '', f'**更新：{now:%Y-%m-%d %H:%M:%S} JST**', '', '[最新の検証](../../README.md)', '']
    for c in candidates:
        it = index[c['id']]
        detail += [f"## New · {md(it['title'])}", '', f"**{ICONS[c['decision']]} {c['decision']}** · {'検証完了' if c['verification_status'] == 'complete' else '検証不能'}", '',
                   '### A. 更新内容と判定', '', prose(c['change']), '', '**判定理由：** ' + prose(c['reason']), '',
                   '**評価環境：** ' + prose(c['environment']), '', '### B. 性能報告と再現状況', '']
        detail += ['- ' + prose(x) for x in c['claims']] or ['未確認']
        detail += ['', '### C. 不具合・制約・注意点', '']
        detail += ['- ' + prose(x) for x in c['negative']] or ['今回確認した範囲では、該当する情報は見つかりませんでした。']
        detail += ['', '### D. 未確認事項', '']
        detail += ['- ' + prose(x) for x in c['unknowns']] or ['このほかに未確認事項の記載はありません。']
        detail += ['', '### E. 次に確認すること', '', prose(c['next_action']), '', '### 出典', '']
        for source in c['sources']:
            detail += [f"- [{md(source['url'])}]({safe_url(source['url'])}) · 確認 {md(source['checked_at'])} — {prose(source['finding'])}"]
        detail.append('')
    detail += ['## 検証データと実行記録', '', '[入力データ](input.json) · [取得したメタデータ](verify.jsonl) · [プロンプト](prompt.txt) · [検証結果（JSON）](result.json) · [実行記録](manifest.json)', '']
    return '\n'.join(summary), '\n'.join(detail), evidence.isoformat() if evidence else None


def extract_json_object(text):
    """Extract a JSON object from raw model output, tolerating Markdown code fences."""
    cleaned = text.strip()
    if cleaned.startswith('```'):
        cleaned = re.sub(r'^```(?:json)?\s*\n?', '', cleaned)
        cleaned = re.sub(r'\n?```\s*$', '', cleaned).strip()
    try:
        data = json.loads(cleaned)
    except json.JSONDecodeError:
        start, end = cleaned.find('{'), cleaned.rfind('}')
        if start == -1 or end <= start:
            raise ValueError('JSON object not found in model output')
        data = json.loads(cleaned[start:end + 1])
    if not isinstance(data, dict):
        raise ValueError('model output JSON must be an object')
    return data


def invoke_codex(binary, work, schema, instruction, log_file, timeout, model=None):
    result_path = work / 'result.json'
    command = [binary, 'exec', '--ephemeral', '--skip-git-repo-check', '--sandbox', 'read-only',
               '-c', 'web_search="live"', '-C', str(work), '--output-schema', str(schema),
               '-o', str(result_path)]
    if model:
        command += ['-m', model]
    command.append('-')
    done = subprocess.run(command, input=instruction, encoding='utf-8', stdout=log_file, stderr=log_file, timeout=timeout)
    if done.returncode:
        raise RuntimeError(f'Codex exit {done.returncode}')
    return json.loads(result_path.read_text(encoding='utf-8'))


def invoke_gemini(binary, work, schema, instruction, log_file, timeout, model=None):
    schema_text = schema.read_text(encoding='utf-8')
    gemini_instruction = (
        instruction
        + '\n\n# 出力JSONスキーマ（厳守）\n'
        + 'Markdownのコードブロックや前置き・後書きを付けず、以下のJSON Schemaに厳密準拠したJSONオブジェクト単体だけを出力すること。\n'
        + schema_text
    )
    approval_mode = os.environ.get('GEMINI_APPROVAL_MODE', 'yolo')
    command = [binary, '--skip-trust', '--output-format', 'json', '--approval-mode', approval_mode,
               '-p', '標準入力の指示に従い、作業ディレクトリのinput.jsonとverify.jsonlを検証し、指定JSONスキーマ単体のみを出力してください。']
    if model:
        command += ['-m', model]
    done = subprocess.run(command, input=gemini_instruction, encoding='utf-8', cwd=str(work),
                          stdout=subprocess.PIPE, stderr=log_file, timeout=timeout)
    if done.stdout:
        log_file.write(done.stdout + '\n')
    if done.returncode:
        raise RuntimeError(f'Gemini CLI exit {done.returncode}')
    envelope = json.loads(done.stdout)
    if envelope.get('error'):
        raise RuntimeError(f"Gemini CLI error: {envelope['error']}")
    response_text = envelope.get('response')
    if not isinstance(response_text, str) or not response_text.strip():
        raise RuntimeError('Gemini CLI returned empty response')
    return extract_json_object(response_text)


def invoke_agy(binary, work, schema, instruction, log_file, timeout, model=None):
    mode = os.environ.get('AGY_MODE', 'auto')
    command = [binary, '--output-format', 'json', '--json-schema', str(schema),
               '--disable-slash-commands', '--mode', mode, '--dangerously-skip-permissions']
    if model:
        command += ['--model', model]
    command += ['--print', instruction]
    done = subprocess.run(command, encoding='utf-8', cwd=str(work),
                          stdout=subprocess.PIPE, stderr=log_file, timeout=timeout)
    if done.stdout:
        log_file.write(done.stdout + '\n')
    if done.returncode:
        raise RuntimeError(f'Antigravity CLI exit {done.returncode}')
    envelope = json.loads(done.stdout)
    if envelope.get('is_error') or envelope.get('error'):
        raise RuntimeError(f"Antigravity CLI error: {envelope.get('error') or envelope.get('result')}")
    structured = envelope.get('structured_output')
    if isinstance(structured, dict):
        return structured
    for key in ('result', 'response'):
        val = envelope.get(key)
        if isinstance(val, dict):
            return val
        if isinstance(val, str) and val.strip():
            return extract_json_object(val)
    raise RuntimeError('Antigravity CLI returned empty response')


BACKEND_RUNNERS = {
    'codex': invoke_codex,
    'gemini': invoke_gemini,
    'agy': invoke_agy,
}


def run(base, backend_bin, limit=20, timeout=1800, prepare_only=False, backend='codex', model=None,
        since_hours=None, newest_first=False, publication=None):
    if backend not in BACKEND_RUNNERS:
        raise ValueError(f'unsupported backend: {backend}')
    state_path = base / 'state/reviewed.json'
    state = json.loads(state_path.read_text(encoding='utf-8')) if state_path.exists() else {'reviewed': {}}
    state.setdefault('reviewed', {})
    state.setdefault('failed_counts', {})
    items = pending_items(base / 'reports/items.jsonl', state['reviewed'],
                          since_hours=since_hours, newest_first=newest_first)[:limit]
    if not items:
        print(f'未検証の新着なし。{backend}は起動しません。')
        return 0
    now = datetime.now(JST)
    run_id = now.strftime('%Y-%m-%dT%H%M%S%z') + '-' + uuid.uuid4().hex[:8]
    out = base / 'reports/judgments' / run_id
    out.mkdir(parents=True)
    write_json(out / 'input.json', items)
    prompt = (base / 'prompts/judge.txt').read_text(encoding='utf-8')
    (out / 'prompt.txt').write_text(prompt, encoding='utf-8')
    manifest = {'run_id': run_id, 'status': 'prepared', 'backend': backend, 'started_at': now.isoformat(),
                'candidate_ids': [identity(it) for it in items], 'evidence_checked_at': None}
    if model:
        manifest['model'] = model
    write_json(out / 'manifest.json', manifest)
    if prepare_only:
        print(f'入力準備のみ: {out} ({len(items)}件)。検証実行・公開・既読更新は未実行。')
        return 0
    report_path = (publication or base) / 'reports/README.md'
    pending = base / 'state/pending-report.json'
    if publication and pending.exists():
        raise RuntimeError('Previous publication still pending')
    published = False
    try:
        # HF metadata uses the same deterministic helper as manual verification.
        from verify import fetch, summarize
        metadata = []
        for it in items:
            if it['source'].startswith('hf:'):
                try:
                    url, data = fetch(it['key'])
                    metadata.append(summarize(it['key'], url, data, datetime.now(JST).isoformat()))
                except Exception as e:
                    metadata.append({'repo': it['key'], 'error': type(e).__name__})
        (out / 'verify.jsonl').write_text(''.join(json.dumps(x, ensure_ascii=False)+'\n' for x in metadata), encoding='utf-8')
        # Backend receives only input, prompt and schema in an isolated working directory.
        with tempfile.TemporaryDirectory(prefix='llm-watch-judge-') as work:
            work = Path(work)
            write_json(work / 'input.json', items)
            (work / 'verify.jsonl').write_bytes((out / 'verify.jsonl').read_bytes())
            schema = (base / 'schemas/judgment.schema.json').resolve()
            instruction = prompt + '''\n\n# 今回の起動契約（ファイル出力ルールに優先）
あなたは検証だけを担当する。サブエージェントを使わない。作業ディレクトリのinput.jsonとverify.jsonlを読む。
各候補のidはsource + "|" + key。Webで一次ソースを実際に開き、出力前に再取得し、確認日時をISO8601タイムゾーン付きで記録する。
検索はライブ取得を使い、取得できない候補はverification_status=failedにする。記憶や入力タイトルだけでcompleteにしない。
root README、レポート、状態、Gitを編集しない。指示書中のファイル保存・転記は呼出元が行う。
最終出力は指定JSONスキーマだけ。全候補を過不足なく含める。claimsは投稿者の主張と第三者による再現を区別し、各主張に出典URLを含める。
unknownsには未確認事項を明記。判定理由は推論と事実を区別。要素のHTMLやMarkdown装飾は不要。
'''
            with (base / 'logs' / (run_id + '.log')).open('w', encoding='utf-8') as log:
                try:
                    result = BACKEND_RUNNERS[backend](backend_bin, work, schema, instruction, log, timeout, model=model)
                except RuntimeError as e:
                    raise RuntimeError(f'{e}; see logs/{run_id}.log') from e
        candidates = validate_result(result, items)
        if not any(c['verification_status'] == 'complete' for c in candidates):
            write_json(out / 'result.json', result)
            raise RuntimeError('全候補の一次ソース検証に失敗。前回の公開レポートを保持します')
        write_json(out / 'result.json', result)
        summary, detail, evidence = render_reports(result, items, run_id, datetime.now(JST))
        atomic_write(out / 'README.md', detail)
        # Re-read immediately before publishing to preserve edits made during research.
        previous = report_path.read_bytes()
        old_report = previous.decode('utf-8').replace('\r\n', '\n')
        old_readme = None if publication else (base / 'README.md').read_text(encoding='utf-8')
        # Existing history is retained, but never copied from model-generated text.
        old_history = old_report.split('## 検証履歴', 1)[1].strip() if '## 検証履歴' in old_report else '| 確認日 | 対象 | 結果 |\n| --- | --- | --- |'
        row = f'| {now:%Y-%m-%d %H:%M} JST | {len(items)}件 | [検証レポート](judgments/{run_id}/README.md) |'
        history_lines = old_history.splitlines()
        history_lines.insert(2, row)
        navigation = (f'[プログラムの説明]({PROGRAM_URL})'
                      if publication else
                      f'[最新の自動検証結果と履歴]({REPORTS_URL}/reports/README.md) · [プログラムの説明](../README.md)')
        report = '# 検証レポート\n\n' + navigation + ' · [検証履歴](#検証履歴)\n\n' + START + '\n\n' + summary + '\n\n' + END + '\n\n## 検証履歴\n\n' + '\n'.join(history_lines) + '\n'
        updated = None if publication else render(old_readme, report)
        manifest.update(status='complete' if all(c['verification_status'] == 'complete' for c in candidates) else 'partial',
                        evidence_checked_at=evidence, presentation_updated_at=datetime.now(JST).isoformat(),
                        input_sha256=hashlib.sha256((out/'input.json').read_bytes()).hexdigest())
        write_json(out / 'manifest.json', manifest)
        if publication:
            write_json(pending, {'run_id': run_id, 'report': report,
                       'previous': hashlib.sha256(previous).hexdigest()})
        else:
            published = True
            atomic_write(base / 'reports/README.md', report)
            atomic_write(base / 'README.md', updated)
        for c in candidates:
            cid = c['id']
            if c['verification_status'] == 'complete':
                state['reviewed'][cid] = {'run_id': run_id, 'decision': c['decision']}
                state['failed_counts'].pop(cid, None)
            else:
                count = int(state['failed_counts'].get(cid, 0)) + 1
                if count >= MAX_CONSECUTIVE_FAILURES:
                    state['reviewed'][cid] = {'run_id': run_id, 'decision': '自動スキップ(連続失敗)'}
                    state['failed_counts'].pop(cid, None)
                else:
                    state['failed_counts'][cid] = count
        try:
            write_json(state_path, state)
        except Exception:
            if publication:
                pending.unlink(missing_ok=True)
            raise
        print(f'検証完了: {out}; 成功 {sum(c["verification_status"] == "complete" for c in candidates)}/{len(items)}件')
        return 0 if manifest['status'] == 'complete' else 2
    except Exception as e:
        # Failed execution cannot advance reviewed state or replace the last successful report.
        if published:
            atomic_write(base / 'reports/README.md', old_report)
            atomic_write(base / 'README.md', old_readme)
        manifest.update(status='failed', error=f'{type(e).__name__}: {e}')
        write_json(out / 'manifest.json', manifest)
        raise


def load_config(base=BASE):
    path = base / 'config.json'
    if not path.exists():
        return {}
    return json.loads(path.read_text(encoding='utf-8'))


def resolve_backend(cli_backend, config=None):
    cfg = config or {}
    return cli_backend or os.environ.get('LLM_WATCH_JUDGE_BACKEND') or cfg.get('judge_backend') or 'codex'


BACKEND_BIN_ENVS = {
    'codex': 'CODEX_BIN',
    'gemini': 'GEMINI_BIN',
    'agy': 'AGY_BIN',
}
BACKEND_MODEL_ENVS = {
    'codex': 'CODEX_MODEL',
    'gemini': 'GEMINI_MODEL',
    'agy': 'AGY_MODEL',
}


def resolve_backend_binary(backend):
    env_key = BACKEND_BIN_ENVS[backend]
    found = os.environ.get(env_key) or shutil.which(backend)
    if found:
        return found
    if backend == 'agy':
        fallback = Path.home() / '.gemini' / 'bin' / 'agy'
        if fallback.is_file():
            return str(fallback)
    return None


def resolve_model(backend, cli_model, config=None):
    if cli_model:
        return cli_model
    env_key = BACKEND_MODEL_ENVS[backend]
    if os.environ.get(env_key):
        return os.environ[env_key]
    cfg = config or {}
    return cfg.get('judge_model') or None


def main():
    config = load_config(BASE)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--prepare-only', action='store_true')
    parser.add_argument('--backend', choices=BACKENDS, default=None)
    parser.add_argument('--model', default=None)
    parser.add_argument('--limit', type=int, default=20)
    parser.add_argument('--since-hours', type=float, default=None)
    parser.add_argument('--newest-first', action='store_true')
    parser.add_argument('--timeout', type=int, default=1800)
    args = parser.parse_args()
    if args.limit < 1 or args.timeout < 1:
        parser.error('limit and timeout must be positive')
    if args.since_hours is not None and args.since_hours <= 0:
        parser.error('since-hours must be positive')
    backend = resolve_backend(args.backend, config)
    if backend not in BACKENDS:
        parser.error(f'unsupported backend: {backend}')
    for name in ('state', 'logs'):
        (BASE/name).mkdir(exist_ok=True)
    backend_bin = resolve_backend_binary(backend)
    if not backend_bin and not args.prepare_only:
        env_key = BACKEND_BIN_ENVS[backend]
        parser.error(f'{backend} not found; install CLI or set {env_key}')
    model = resolve_model(backend, args.model, config)
    with (BASE/'state/judge.lock').open('a') as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            parser.exit(3, '判断ジョブが実行中です\n')
        try:
            parser.exit(run(BASE, backend_bin, args.limit, args.timeout, args.prepare_only,
                            backend=backend, model=model,
                            publication=Path(os.environ['LLM_WATCH_PUBLICATION']) if 'LLM_WATCH_PUBLICATION' in os.environ else None,
                            since_hours=args.since_hours, newest_first=args.newest_first))
        except (Exception, KeyboardInterrupt) as e:
            parser.exit(1, f'判断ジョブ失敗: {e}\n')


if __name__ == '__main__':
    main()
