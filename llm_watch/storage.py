"""状態ファイルの保存と新着候補の読み込み。"""
import json
import os
from pathlib import Path
import sys
import tempfile
from urllib.parse import urlsplit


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


def read_items(path):
    """不正行を元ファイルに残し、内容をログに出さず行番号を通知する。"""
    with path.open('rb') as stream:
        for number, line in enumerate(stream, 1):
            if not line.strip():
                continue
            try:
                item = json.loads(line)
                if not isinstance(item, dict) or not all(
                    isinstance(item.get(key), str) and item[key].strip()
                    for key in ('source', 'key', 'title', 'url')
                ):
                    raise ValueError
                url = urlsplit(item['url'])
                if url.scheme not in ('http', 'https') or not url.hostname or url.username or url.password:
                    raise ValueError
                if item.get('fetched') is not None and not isinstance(item['fetched'], str):
                    raise ValueError
            except ValueError:
                print(f'{path.name}:{number} 不正な候補をスキップしました', file=sys.stderr)
                continue
            yield item
