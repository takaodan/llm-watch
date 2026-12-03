#!/usr/bin/env python3
"""llm-watch verify.py v0.2 - 検証層のうち機械的に取れる事実だけを取得する。
使い方: python3 verify.py Qwen/xxx google/yyy
出力: 1リポジトリ1行のJSON。取れない項目は「未確認」。判断はしない。
"""
import json
import sys
import urllib.request
from datetime import datetime, timezone


def fetch(rid):
    url = f"https://huggingface.co/api/models/{rid}"
    req = urllib.request.Request(url, headers={"User-Agent": "llm-watch/0.2"})
    return url, json.loads(urllib.request.urlopen(req, timeout=30).read())


def summarize(rid, url, m, fetched):
    files = [s.get("rfilename", "") for s in m.get("siblings", [])]
    st = m.get("safetensors") or {}
    return {
        "repo": rid, "source": url, "fetched": fetched,
        "license_tags": [t for t in m.get("tags", []) if t.startswith("license:")],
        "license_text_url": f"https://huggingface.co/{rid}/raw/main/LICENSE",
        "safetensors_total_params": st.get("total", "未確認"),
        "gguf_in_repo": any(f.endswith(".gguf") for f in files),
        "downloads": m.get("downloads", "未確認"),
        "lastModified": m.get("lastModified", "未確認"),
    }


def main(ids):
    for rid in ids:
        try:
            url, m = fetch(rid)
        except Exception as e:  # noqa: BLE001
            print(json.dumps({"repo": rid, "error": f"取得失敗 {e}"}, ensure_ascii=False))
            continue
        fetched = datetime.now(timezone.utc).isoformat(timespec="seconds")
        print(json.dumps(summarize(rid, url, m, fetched), ensure_ascii=False))


if __name__ == "__main__":
    main(sys.argv[1:])
