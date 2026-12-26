#!/usr/bin/env python3
"""検証レポートから最新3件だけをREADMEに転記する。"""
import argparse
from pathlib import Path
import os
import posixpath
import re
import tempfile
from urllib.parse import urlsplit

from llm_watch.models import DECISION_ICONS

BLOB_URL = 'https://github.com/takaodan/llm-watch/blob'
PROGRAM_URL = f'{BLOB_URL}/main/README.md'
REPORTS_URL = f'{BLOB_URL}/reports'
START = '<!-- verification-summary:start -->'
END = '<!-- verification-summary:end -->'
SAMPLE_START = '<!-- verification-sample:start -->'
SAMPLE_END = '<!-- verification-sample:end -->'
BASE = Path(__file__).resolve().parent


def sample_rows(report):
    """検知日時順に並んだ新着表から、見出しと先頭3件を取り出す。"""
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
    start, end = section_markers(readme, SAMPLE_START, SAMPLE_END)
    source_start, source_end = section_markers(report, START, END)
    summary = report[source_start:source_end].strip()
    if not summary:
        raise ValueError('検証サマリーが空です')

    sample = sample_rows(summary)
    for decision, icon in DECISION_ICONS.items():
        sample = re.sub(r'(?:🟢|🔵|🟡|⚪|🔴)(?=\s*' + re.escape(decision) + r')', icon, sample)

    def relocate(match):
        url = match.group(1)
        if url.startswith(('#', '/')) or urlsplit(url).scheme:
            return match.group(0)
        path = posixpath.normpath('reports/' + url)
        published = f'{REPORTS_URL}/{path}'
        if published_links or '](' + published + ')' in readme:
            return '](' + published + ')'
        return '](' + path + ')'

    sample = re.sub(r'\]\(([^\s)]+)\)', relocate, sample)
    return readme[:start] + '\n\n' + sample + '\n\n' + readme[end:]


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
        print('READMEの新着一覧は最新です')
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
    print('READMEの新着一覧を更新しました')


if __name__ == '__main__':
    main()
