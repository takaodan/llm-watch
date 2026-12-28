"""通知用の補足情報を一次ソースから取得する。"""
import json
import os
import re
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

from verify import fetch as fetch_hf_api, summarize as summarize_hf_api

ATOM_NS = {"a": "http://www.w3.org/2005/Atom"}
MAX_DETAIL_CHARS = 1800


def _fetch_text(url: str, headers: dict[str, str] | None = None, timeout: int = 15) -> str:
    """外部URLからテキストを取得する（詳細エンリッチ用）。"""
    req_headers = {"User-Agent": "llm-watch-chatbot-poster/0.2"}
    if headers:
        req_headers.update(headers)
    req = urllib.request.Request(url, headers=req_headers)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read().decode("utf-8", errors="replace")


def _clip_text(text: str, limit: int = MAX_DETAIL_CHARS) -> str:
    """余分な空行を整え、指定文字数で安全に丸める。"""
    cleaned = re.sub(r"\r\n?", "\n", text or "").strip()
    cleaned = re.sub(r"\n{3,}", "\n\n", cleaned)
    if len(cleaned) <= limit:
        return cleaned
    return cleaned[: limit - 1].rstrip() + "…"


def _github_headers() -> dict[str, str]:
    headers = {"Accept": "application/vnd.github+json"}
    token = os.environ.get("GITHUB_TOKEN", "").strip()
    if token:
        headers["Authorization"] = f"Bearer {token}"
    return headers


def enrich_item(item: dict) -> dict:
    """ソース種別に応じて一次ソースの本文・重要メタデータを取得する（失敗時はフォールバック）。"""
    source = item.get("source", "")
    url = item.get("url", "")
    key = item.get("key", "")
    facts: list[str] = []
    excerpt = ""

    try:
        if source.startswith("rel:"):
            repo = source[len("rel:"):]
            tag = url.rstrip("/").split("/")[-1] if "/releases/tag/" in url else ""
            if repo and tag:
                api_url = f"https://api.github.com/repos/{repo}/releases/tags/{urllib.parse.quote(tag)}"
                try:
                    data = json.loads(_fetch_text(api_url, headers=_github_headers()))
                except Exception:
                    # リリース報告は詳細がない場合も多いため、取得できなくてもエラー表示しない
                    return {"facts": facts, "excerpt": excerpt}
                facts.append(f"プレリリース: {'はい' if data.get('prerelease') else 'いいえ'}")
                if data.get("name"):
                    facts.append(f"リリース名: {data['name']}")
                excerpt = _clip_text(data.get("body") or "")

        elif source.startswith("pr:"):
            repo = source[len("pr:"):]
            if repo and key:
                api_url = f"https://api.github.com/repos/{repo}/pulls/{urllib.parse.quote(str(key))}"
                data = json.loads(_fetch_text(api_url, headers=_github_headers()))
                state = "merged" if data.get("merged") else data.get("state", "不明")
                if data.get("draft"):
                    state += " (draft)"
                facts.append(f"PRの状態: {state}")
                labels = [lb.get("name", "") for lb in data.get("labels", []) if lb.get("name")]
                if labels:
                    facts.append(f"ラベル: {', '.join(labels[:8])}")
                if "changed_files" in data:
                    facts.append(
                        f"変更ファイル数: {data.get('changed_files')}件 "
                        f"(+{data.get('additions', 0)} / -{data.get('deletions', 0)})"
                    )
                excerpt = _clip_text(data.get("body") or "")

        elif source.startswith("hf:") and key:
            api_url, raw_model = fetch_hf_api(key)
            summary = summarize_hf_api(key, api_url, raw_model, "")
            if summary.get("license_tags"):
                facts.append(f"ライセンス: {', '.join(summary['license_tags'])}")
            if summary.get("safetensors_total_params") != "未確認":
                facts.append(f"パラメータ数（safetensors）: {summary['safetensors_total_params']:,}")
            facts.append(f"GGUFファイルの同梱: {'あり' if summary.get('gguf_in_repo') else 'なし'}")
            if raw_model.get("pipeline_tag"):
                facts.append(f"用途: {raw_model['pipeline_tag']}")
            readme_url = f"https://huggingface.co/{key}/raw/main/README.md"
            try:
                readme = _fetch_text(readme_url)
                # YAML frontmatter を除いた冒頭を抜粋
                readme = re.sub(r"^---\n.*?\n---\n*", "", readme, flags=re.DOTALL)
                excerpt = _clip_text(readme)
            except Exception:
                pass

        elif source == "arxiv" and url:
            arxiv_id = url.rstrip("/").split("/")[-1]
            api_url = f"https://export.arxiv.org/api/query?id_list={urllib.parse.quote(arxiv_id)}"
            root = ET.fromstring(_fetch_text(api_url))
            entry = root.find("a:entry", ATOM_NS)
            if entry is not None:
                authors = [
                    a.findtext("a:name", default="", namespaces=ATOM_NS).strip()
                    for a in entry.findall("a:author", ATOM_NS)
                ]
                authors = [a for a in authors if a]
                if authors:
                    shown_authors = ", ".join(authors[:5]) + (" ほか" if len(authors) > 5 else "")
                    facts.append(f"著者: {shown_authors}")
                cats = [c.get("term", "") for c in entry.findall("a:category", ATOM_NS) if c.get("term")]
                if cats:
                    facts.append(f"カテゴリ: {', '.join(cats[:5])}")
                abstract = entry.findtext("a:summary", default="", namespaces=ATOM_NS)
                excerpt = _clip_text(" ".join(abstract.split()))

    except Exception as e:
        facts.append(f"詳細取得エラー: {type(e).__name__}: {e}")

    return {"facts": facts, "excerpt": excerpt}
