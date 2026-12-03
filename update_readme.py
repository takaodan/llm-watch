#!/usr/bin/env python3
"""Copy the verification summary into the managed README section."""
from pathlib import Path
import os
import posixpath
import re
import tempfile
from urllib.parse import urlsplit

START = '<!-- verification-summary:start -->'
END = '<!-- verification-summary:end -->'
BASE = Path(__file__).resolve().parent


def section(text):
    if text.count(START) != 1 or text.count(END) != 1:
        raise ValueError('検証サマリーの開始・終了マーカーが各1個必要です')
    start = text.index(START) + len(START)
    end = text.index(END)
    if end < start:
        raise ValueError('検証サマリーのマーカー順序が不正です')
    return start, end


def render(readme, report):
    start, end = section(readme)
    source_start, source_end = section(report)
    summary = report[source_start:source_end].strip()
    if not summary:
        raise ValueError('検証サマリーが空です')

    def relocate(match):
        url = match.group(1)
        if url.startswith(('#', '/')) or urlsplit(url).scheme:
            return match.group(0)
        return '](' + posixpath.normpath('reports/' + url) + ')'

    summary = re.sub(r'\]\(([^\s)]+)\)', relocate, summary)
    return readme[:start] + '\n\n' + summary + '\n\n' + readme[end:]


def main():
    target = BASE / 'README.md'
    original = target.read_text(encoding='utf-8')
    updated = render(original, (BASE / 'reports/README.md').read_text(encoding='utf-8'))
    if updated == original:
        print('READMEの検証サマリーは最新です')
        return
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(mode='w', encoding='utf-8', dir=BASE,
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
