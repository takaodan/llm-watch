#!/usr/bin/env python3
"""Copy the verification summary into the managed README section."""
import argparse
from pathlib import Path
import os
import posixpath
import re
import tempfile
from urllib.parse import urlsplit

BLOB_URL = 'https://github.com/takaodan/llm-watch/blob'
PROGRAM_URL = f'{BLOB_URL}/main/README.md'
REPORTS_URL = f'{BLOB_URL}/reports'
START = '<!-- verification-summary:start -->'
END = '<!-- verification-summary:end -->'
SAMPLE_START = '<!-- verification-sample:start -->'
SAMPLE_END = '<!-- verification-sample:end -->'
BASE = Path(__file__).resolve().parent
DECISION_ICONS = {'要検討': '🔵', '要実測': '🟢', '保留': '🟡', '対象外': '🔴'}


def section(text):
    if text.count(START) != 1 or text.count(END) != 1:
        raise ValueError('検証サマリーの開始・終了マーカーが各1個必要です')
    start = text.index(START) + len(START)
    end = text.index(END)
    if end < start:
        raise ValueError('検証サマリーのマーカー順序が不正です')
    return start, end


def sample_rows(report):
    """Take up to three rows, already ordered by detection time in judge.render_reports."""
    lines = report.splitlines()
    for index, line in enumerate(lines):
        if line.startswith('|') and '新着' in line and '判定' in line:
            rows = []
            for candidate in lines[index:index + 5]:
                if candidate.startswith('|'):
                    rows.append(candidate)
                elif rows:
                    break
            if len(rows) < 3:
                raise ValueError('検証サマリーに新着の行がありません')
            table = '\n'.join(rows)
            stamp = re.search(r'^\| (\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) \|', report, re.M)
            if not stamp:
                return table
            return f'<p align="right">Updated {stamp[1]}（JST）</p>\n\n{table}'
    raise ValueError('検証サマリーに「新着」「判定」テーブルがありません')


def render(readme, report, published_links=False):
    start, end = section(readme)
    source_start, source_end = section(report)
    summary = report[source_start:source_end].strip()
    if not summary:
        raise ValueError('検証サマリーが空です')

    for decision, icon in DECISION_ICONS.items():
        summary = re.sub(r'(?:🟢|🔵|🟡|⚪|🔴)(?=\s*' + re.escape(decision) + r')', icon, summary)

    def relocate(match):
        url = match.group(1)
        if url.startswith(('#', '/')) or urlsplit(url).scheme:
            return match.group(0)
        path = posixpath.normpath('reports/' + url)
        published = f'{REPORTS_URL}/{path}'
        if published_links or '](' + published + ')' in readme:
            return '](' + published + ')'
        return '](' + path + ')'

    summary = re.sub(r'\]\(([^\s)]+)\)', relocate, summary)
    updated = readme[:start] + '\n\n' + summary + '\n\n' + readme[end:]
    if SAMPLE_START not in readme and SAMPLE_END not in readme:
        return updated
    sample = sample_rows(summary)
    sample_start, sample_end = section_markers(updated, SAMPLE_START, SAMPLE_END)
    return updated[:sample_start] + '\n\n' + sample + '\n\n' + updated[sample_end:]


def section_markers(text, start_marker, end_marker):
    if text.count(start_marker) != 1 or text.count(end_marker) != 1:
        raise ValueError(f'{start_marker} / {end_marker} のマーカーが各1個必要です')
    start = text.index(start_marker) + len(start_marker)
    end = text.index(end_marker)
    if end < start:
        raise ValueError('マーカーの順序が不正です')
    return start, end


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--readme', type=Path, default=BASE / 'README.md')
    parser.add_argument('--report', type=Path, default=BASE / 'reports/README.md')
    parser.add_argument('--published-links', action='store_true')
    args = parser.parse_args(argv)
    target = args.readme
    original = target.read_text(encoding='utf-8')
    updated = render(original, args.report.read_text(encoding='utf-8'),
                     published_links=args.published_links)
    if updated == original:
        print('READMEの検証サマリーは最新です')
        return
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(mode='w', encoding='utf-8', dir=target.parent,
                                         prefix='.readme-', delete=False) as f:
            temporary = Path(f.name)
            f.write(updated)
        temporary.chmod(target.stat().st_mode & 0o777)
        os.replace(temporary, target)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)
    print('READMEの検証サマリーを更新しました')


if __name__ == '__main__':
    main()
