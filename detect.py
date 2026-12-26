#!/usr/bin/env python3
"""llm-watch detect.py v0.2 - 検知層。評価・推奨はしない。
記録するのは: 内容 / URL / 発生源での発生時刻 / 取得時刻 / 種別 だけ。
使い方:
  python3 detect.py             通常実行(新着だけをレポートに出す)
  python3 detect.py --baseline  現在の一覧を既読にするだけ(初回の洪水を避ける)
"""
import argparse
import fcntl
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path

from llm_watch.models import identity
from llm_watch.storage import write_json

BASE = Path(os.environ.get("LLM_WATCH_HOME", str(Path.home() / "projects" / "llm-watch")))
STATE = BASE / "state" / "seen.json"
OUT = BASE / "reports"
UA = {"User-Agent": "llm-watch/0.2"}
NS = {"a": "http://www.w3.org/2005/Atom"}


# ---------- 取得(ネットワーク) ----------
def get(url, headers=None, tries=3):
    h = dict(UA)
    h.update(headers or {})
    last = None
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers=h)
            with urllib.request.urlopen(req, timeout=30) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            remain = e.headers.get("X-RateLimit-Remaining", "-") if e.headers else "-"
            last = f"HTTP {e.code} (RateLimit-Remaining={remain})"
            if e.code in (400, 401, 403, 404):  # 再試行しても変わらない
                break
        except Exception as e:  # noqa: BLE001
            last = f"{type(e).__name__}: {e}"
        time.sleep(2 * (i + 1))
    raise RuntimeError(last)


# ---------- パース(純粋関数。テスト対象) ----------
def parse_atom_releases(data, repo):
    root = ET.fromstring(data)
    out = []
    for e in root.findall("a:entry", NS):
        link = e.find("a:link", NS)
        out.append({
            "key": e.findtext("a:id", namespaces=NS),
            "title": e.findtext("a:title", namespaces=NS),
            "url": link.get("href") if link is not None else "",
            "kind": f"GitHub release: {repo}",
            "event_time": e.findtext("a:updated", namespaces=NS) or "",
        })
    return out


def parse_prs(data, repo, keywords):
    out = []
    for p in json.loads(data):
        title = p.get("title", "")
        if any(k in title.lower() for k in keywords):
            out.append({
                "key": str(p["number"]),
                "title": title,
                "url": p.get("html_url", ""),
                "kind": f"GitHub PR: {repo}",
                "event_time": p.get("created_at", ""),
            })
    return out


def parse_hf(data, author):
    out = []
    for m in json.loads(data):
        out.append({
            "key": m["id"],
            "title": m["id"],
            "url": f"https://huggingface.co/{m['id']}",
            "kind": f"HF repo: {author}",
            "event_time": m.get("createdAt", ""),
        })
    return out


def parse_arxiv(data):
    root = ET.fromstring(data)
    out = []
    for e in root.findall("a:entry", NS):
        i = e.findtext("a:id", namespaces=NS)
        out.append({
            "key": i,
            "title": " ".join((e.findtext("a:title", namespaces=NS) or "").split()),
            "url": i,
            "kind": "arXiv",
            "event_time": e.findtext("a:published", namespaces=NS) or "",
        })
    return out


# ---------- ソースごとの取得 ----------
def build_jobs(cfg):
    jobs = []
    tok = os.environ.get("GITHUB_TOKEN")
    gh_headers = {"Accept": "application/vnd.github+json"}
    if tok:
        gh_headers["Authorization"] = "Bearer " + tok
    for r in cfg["github_repos"]:
        jobs.append((f"rel:{r}", lambda r=r: parse_atom_releases(
            get(f"https://github.com/{r}/releases.atom"), r)))
        jobs.append((f"pr:{r}", lambda r=r: parse_prs(
            get(f"https://api.github.com/repos/{r}/pulls?state=all&sort=created"
                f"&direction=desc&per_page=30", gh_headers), r, cfg["pr_keywords"])))
    for a in cfg["hf_authors"]:
        q = urllib.parse.urlencode({"author": a, "sort": "createdAt",
                                    "direction": -1, "limit": 20})
        jobs.append((f"hf:{a}", lambda a=a, q=q: parse_hf(
            get(f"https://huggingface.co/api/models?{q}"), a)))
    q = urllib.parse.urlencode({"search_query": cfg["arxiv_query"],
                                "sortBy": "submittedDate", "sortOrder": "descending",
                                "max_results": 30})
    jobs.append(("arxiv", lambda: parse_arxiv(
        get(f"https://export.arxiv.org/api/query?{q}"))))
    return jobs


def run(cfg, baseline=False, jobs=None):
    """取得開始から既読状態の保存までを同じロックで保護する。"""
    STATE.parent.mkdir(parents=True, exist_ok=True)
    with (STATE.parent / "detect.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        return collect(cfg, baseline, jobs)


def collect(cfg, baseline, jobs):
    seen = set(json.loads(STATE.read_text(encoding="utf-8"))) if STATE.exists() else set()
    jobs = jobs if jobs is not None else build_jobs(cfg)
    now = datetime.now(timezone.utc).isoformat(timespec="seconds")
    status, lines, new_items, successful_sources = [], [], [], 0
    for name, fetch_items in jobs:
        try:
            items = fetch_items()
        except Exception as e:  # noqa: BLE001
            status.append(f"FAIL {name}: {e}")
            continue
        successful_sources += 1
        new_count = 0
        for item in items:
            candidate_id = identity({"source": name, "key": item["key"]})
            if candidate_id in seen:
                continue
            seen.add(candidate_id)
            new_count += 1
            if not baseline:
                lines.append(f"[未検証] {item['title']} / {item['url']} / "
                             f"発生日時: {item['event_time'] or '不明'} / 取得日時: {now} / {item['kind']}")
                new_items.append(dict(item, fetched=now, source=name))
        status.append(f"OK   {name} (取得{len(items)}件, 新規{new_count}件)")
        time.sleep(cfg.get("sleep_between_sources_sec", 3))
    body = ("## 0. 取得結果\n" + "\n".join(status) + "\n\n## 1. 新着情報（未検証）\n"
            + ("\n".join(lines) if lines else ("`--baseline` を指定したため、新着情報は出力しません。" if baseline else "新着情報はありません。")) + "\n")
    if successful_sources:  # 1つも取得できなかった実行では既読にしない
        OUT.mkdir(parents=True, exist_ok=True)
        (OUT / (now.replace(":", "") + ".md")).write_text(body, encoding="utf-8")
        (OUT / "latest.md").write_text(body, encoding="utf-8")
        if new_items:
            with (OUT / "items.jsonl").open("a", encoding="utf-8") as f:
                for item in new_items:
                    f.write(json.dumps(item, ensure_ascii=False) + "\n")
        write_json(STATE, sorted(seen))
    return body, successful_sources


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--baseline", action="store_true")
    args = ap.parse_args()
    cfg = json.loads((BASE / "config.json").read_text(encoding="utf-8"))
    try:
        body, ok = run(cfg, baseline=args.baseline)
    except BlockingIOError:
        ap.exit(3, "検知ジョブが実行中です。\n")
    print(body)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
