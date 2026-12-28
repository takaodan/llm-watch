"""検証結果からサマリー、詳細、履歴付きの索引を生成する。"""
from datetime import datetime
import re

from update_readme import START, END, PROGRAM_URL, REPORTS_URL
from .models import (DECISION_ICONS as ICONS, DECISIONS, JST, Judgment, URL_IN_TEXT,
                     MAX_CONSECUTIVE_FAILURES, identity, item_time, newest_items)


def md(text):
    # タイトルや生成文による表の崩れと更新マーカーの混入を防止
    return (str(text).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
            .replace('|', '&#124;').replace('\n', ' ').replace('\r', ' ')
            .replace('[', '\\[').replace(']', '\\]'))


def safe_url(url):
    return url.replace(' ', '%20').replace('(', '%28').replace(')', '%29').replace('<', '%3C').replace('>', '%3E')


def prose(text):
    """日本語の句読点をリンクに含めないようURLだけを分けて描画する。"""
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
    """表では出典を省略し、詳細に残す。"""
    text = URL_IN_TEXT.sub('', str(text))
    text = re.sub(r'[（(]\s*[、,]?\s*(?:取得日|確認日)?\s*\d{4}-\d{2}-\d{2}[^）)]*[）)]', '', text)
    text = re.sub(r'[（(]\s*[）)]', '', text).strip()
    return md(text[:limit]) + ('…' if len(text) > limit else '')


def render_reports(result: Judgment, items: list[dict], run_id: str, now: datetime):
    index = {identity(item): item for item in items}
    by_id = {candidate['id']: candidate for candidate in result['candidates']}
    candidates = [by_id[identity(item)] for item in newest_items(items)]
    complete = sum(candidate['verification_status'] == 'complete' for candidate in candidates)
    counts = [sum(candidate['decision'] == d for candidate in candidates) for d in DECISIONS]
    stamps = [s['checked_at'] for candidate in candidates for s in candidate['sources']]
    evidence = max((datetime.fromisoformat(t.replace('Z', '+00:00')) for t in stamps), default=None)
    input_times = [stamp for item in items if (stamp := item_time(item.get('fetched')))]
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
    for candidate in candidates:
        item = index[candidate['id']]
        status = ICONS[candidate['decision']] + ' ' + candidate['decision']
        if candidate['verification_status'] == 'failed':
            status += '（検証不能）'
        summary.append(f"| New [{md(item['title'])}]({safe_url(item['url'])}) | {brief(candidate['change'], 140)} | {status} | {brief(candidate['environment'], 100)} |")
    summary += ['', '> [!NOTE]', '> 投稿者の測定・第三者による再現・利用者の実測を区別します。「要検討」は、採用の決定や性能の優位性を示すものではありません。', '',
                f'**[詳細レポート](judgments/{run_id}/README.md)**', '']
    for candidate in candidates:
        if candidate['unknowns']:
            summary.append(f"- **{md(index[candidate['id']]['title'])}：** 未確認 — {brief('／'.join(candidate['unknowns']), 160)}")
    detail = ['# 検証レポート', '', f'**更新：{now:%Y-%m-%d %H:%M:%S} JST**', '', '[最新の検証](../../README.md)', '']
    for candidate in candidates:
        item = index[candidate['id']]
        detail += [f"## New · {md(item['title'])}", '', f"**{ICONS[candidate['decision']]} {candidate['decision']}** · {'検証完了' if candidate['verification_status'] == 'complete' else '検証不能'}", '',
                   '### A. 更新内容と判定', '', prose(candidate['change']), '', '**判定理由：** ' + prose(candidate['reason']), '',
                   '**評価環境：** ' + prose(candidate['environment']), '', '### B. 性能報告と再現状況', '']
        detail += ['- ' + prose(x) for x in candidate['claims']] or ['未確認']
        detail += ['', '### C. 不具合・制約・注意点', '']
        detail += ['- ' + prose(x) for x in candidate['negative']] or ['今回確認した範囲では、該当する情報は見つかりませんでした。']
        detail += ['', '### D. 未確認事項', '']
        detail += ['- ' + prose(x) for x in candidate['unknowns']] or ['このほかに未確認事項の記載はありません。']
        detail += ['', '### E. 次に確認すること', '', prose(candidate['next_action']), '', '### 出典', '']
        for source in candidate['sources']:
            detail += [f"- [{md(source['url'])}]({safe_url(source['url'])}) · 確認 {md(source['checked_at'])} — {prose(source['finding'])}"]
        detail.append('')
    detail += ['## 検証データと実行記録', '', '[入力データ](input.json) · [取得したメタデータ](verify.jsonl) · [プロンプト](prompt.txt) · [検証結果（JSON）](result.json) · [実行記録](manifest.json)', '']
    return '\n'.join(summary), '\n'.join(detail), evidence.isoformat() if evidence else None


def render_index(old_report: str, summary: str, run_id: str, now: datetime,
                 count: int, publication: bool) -> str:
    """既存の検証履歴だけを引き継ぎ、生成文からは履歴を作らない。"""
    old_history = old_report.split('## 検証履歴', 1)[1].strip() if '## 検証履歴' in old_report else '| 確認日 | 対象 | 結果 |\n| --- | --- | --- |'
    row = f'| {now:%Y-%m-%d %H:%M} JST | {count}件 | [検証レポート](judgments/{run_id}/README.md) |'
    history_lines = old_history.splitlines()
    history_lines.insert(2, row)
    navigation = (f'[プログラムの説明]({PROGRAM_URL})'
                  if publication else
                  f'[最新の自動検証結果と履歴]({REPORTS_URL}/reports/README.md) · [プログラムの説明](../README.md)')
    return '# 検証レポート\n\n' + navigation + ' · [検証履歴](#検証履歴)\n\n' + START + '\n\n' + summary + '\n\n' + END + '\n\n## 検証履歴\n\n' + '\n'.join(history_lines) + '\n'
