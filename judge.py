#!/usr/bin/env python3
"""検証を実行し、結果を保存する。Gitへの公開は別ジョブが担当する。"""
import argparse
from datetime import datetime, timezone, timedelta
import fcntl
import hashlib
import json
import os
from pathlib import Path
import tempfile
import uuid

from llm_watch.storage import atomic_write, read_items, write_json
from update_readme import render
from llm_watch.backends import (BACKENDS, BACKEND_BIN_ENVS, BACKEND_RUNNERS, extract_json_object,
                                resolve_backend, resolve_backend_binary, resolve_model)
from llm_watch.models import (JST, JudgeExit, MAX_CONSECUTIVE_FAILURES, identity, item_time, newest_items)
from llm_watch.reporting import brief, prose, render_index, render_reports
from llm_watch.validation import validate_result

BASE = Path(__file__).resolve().parent


def pending_items(items_path, reviewed, since_hours=None, newest_first=False, now=None):
    unique = {}
    if not items_path.exists():
        return []
    cutoff = (now or datetime.now(timezone.utc)) - timedelta(hours=since_hours) if since_hours else None
    for item in read_items(items_path):
        key = identity(item)
        if key in reviewed:
            continue
        if cutoff is not None:
            fetched_dt = item_time(item.get('fetched'))
            if fetched_dt is None or fetched_dt < cutoff:
                continue
        unique[key] = item
    return newest_items(unique.values()) if newest_first else list(unique.values())


def collect_metadata(items, out):
    from verify import fetch, summarize
    metadata = []
    for item in items:
        if item['source'].startswith('hf:'):
            try:
                url, data = fetch(item['key'])
                metadata.append(summarize(item['key'], url, data, datetime.now(JST).isoformat()))
            except Exception as e:
                metadata.append({'repo': item['key'], 'error': type(e).__name__})
    (out / 'verify.jsonl').write_text(''.join(json.dumps(x, ensure_ascii=False)+'\n' for x in metadata), encoding='utf-8')


def execute_backend(base, out, items, prompt, backend, backend_bin, timeout, model):
    """検証CLIには作業用の入力とメタデータを渡し、公開処理から分離する。"""
    run_id = out.name
    with tempfile.TemporaryDirectory(prefix='llm-watch-judge-') as work:
        work = Path(work)
        write_json(work / 'input.json', items)
        (work / 'verify.jsonl').write_bytes((out / 'verify.jsonl').read_bytes())
        schema = (base / 'schemas/judgment.schema.json').resolve()
        with (base / 'logs' / (run_id + '.log')).open('w', encoding='utf-8') as log:
            try:
                return BACKEND_RUNNERS[backend](backend_bin, work, schema, prompt, log, timeout, model=model)
            except RuntimeError as e:
                raise RuntimeError(f'{e}; see logs/{run_id}.log') from e


def update_review_state(state, candidates, run_id):
    """検証が一部でも成功した回だけ、各候補の既読状態と失敗回数を更新する。"""
    for candidate in candidates:
        candidate_id = candidate['id']
        if candidate['verification_status'] == 'complete':
            state['reviewed'][candidate_id] = {'run_id': run_id, 'decision': candidate['decision']}
            state['failed_counts'].pop(candidate_id, None)
        else:
            count = int(state['failed_counts'].get(candidate_id, 0)) + 1
            if count >= MAX_CONSECUTIVE_FAILURES:
                state['reviewed'][candidate_id] = {'run_id': run_id, 'decision': '自動スキップ(連続失敗)'}
                state['failed_counts'].pop(candidate_id, None)
            else:
                state['failed_counts'][candidate_id] = count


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
        return JudgeExit.SUCCESS
    now = datetime.now(JST)
    run_id = now.strftime('%Y-%m-%dT%H%M%S%z') + '-' + uuid.uuid4().hex[:8]
    out = base / 'reports/judgments' / run_id
    out.mkdir(parents=True)
    write_json(out / 'input.json', items)
    prompt = (base / 'prompts/judge.txt').read_text(encoding='utf-8')
    (out / 'prompt.txt').write_text(prompt, encoding='utf-8')
    manifest = {'run_id': run_id, 'status': 'prepared', 'backend': backend, 'started_at': now.isoformat(),
                'candidate_ids': [identity(item) for item in items], 'evidence_checked_at': None}
    if model:
        manifest['model'] = model
    write_json(out / 'manifest.json', manifest)
    if prepare_only:
        print(f'入力準備のみ: {out} ({len(items)}件)。検証実行・公開・既読更新は未実行。')
        return JudgeExit.SUCCESS
    report_path = (publication or base) / 'reports/README.md'
    pending = base / 'state/pending-report.json'
    if publication and pending.exists():
        raise RuntimeError('Previous publication still pending')
    published = False
    try:
        collect_metadata(items, out)
        result = execute_backend(base, out, items, prompt, backend, backend_bin, timeout, model)
        candidates = validate_result(result, items)
        write_json(out / 'result.json', result)
        completed = sum(candidate['verification_status'] == 'complete' for candidate in candidates)
        if not completed:
            raise RuntimeError('全候補の一次ソース検証に失敗。前回の公開レポートを保持します')
        summary, detail, evidence = render_reports(result, items, run_id, datetime.now(JST))
        atomic_write(out / 'README.md', detail)
        # 検証中の編集を維持するため、保存直前に再読み込み
        previous = report_path.read_bytes()
        old_report = previous.decode('utf-8').replace('\r\n', '\n')
        old_readme = None if publication else (base / 'README.md').read_text(encoding='utf-8')
        report = render_index(old_report, summary, run_id, now, len(items), bool(publication))
        updated = None if publication else render(old_readme, report)
        manifest.update(status='complete' if completed == len(candidates) else 'partial',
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
        update_review_state(state, candidates, run_id)
        try:
            write_json(state_path, state)
        except Exception:
            if publication:
                pending.unlink(missing_ok=True)
            raise
        print(f'検証完了: {out}; 成功 {completed}/{len(items)}件')
        return JudgeExit.SUCCESS if manifest['status'] == 'complete' else JudgeExit.PARTIAL
    except Exception as e:
        # 手動実行で保存に失敗した場合は直前のレポートに復旧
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
            parser.exit(JudgeExit.LOCKED, '判断ジョブが実行中です\n')
        try:
            parser.exit(run(BASE, backend_bin, args.limit, args.timeout, args.prepare_only,
                            backend=backend, model=model,
                            publication=Path(os.environ['LLM_WATCH_PUBLICATION']) if 'LLM_WATCH_PUBLICATION' in os.environ else None,
                            since_hours=args.since_hours, newest_first=args.newest_first))
        except (Exception, KeyboardInterrupt) as e:
            parser.exit(JudgeExit.ERROR, f'判断ジョブ失敗: {e}\n')


if __name__ == '__main__':
    main()
