#!/usr/bin/env python3
"""llm-watch post_chatbot.py - 検知した新着情報を Chabot API の専用スペースへ投稿する。

使い方:
  # 1. 開発環境（既定: --env dev）で送信内容を確認（APIへは送信しない）
  python3 post_chatbot.py --dry-run

  # 2. 本番環境（--env prod）で送信内容を確認
  python3 post_chatbot.py --env prod --dry-run

  # 3. .env.dev / .env.prod に環境別設定を置いて実行（Git管理対象外）
  python3 post_chatbot.py --env dev --max-items 3
  python3 post_chatbot.py --env prod
"""
import argparse
import json
import os
import re
import sys
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone
from pathlib import Path

from verify import fetch as fetch_hf_api, summarize as summarize_hf_api

BASE = Path(os.environ.get("LLM_WATCH_HOME", str(Path(__file__).resolve().parent)))
JST = timezone(timedelta(hours=9))
MAX_BODY_CHARS = 5000
MAX_DETAIL_CHARS = 1800
DEFAULT_JUDGMENT_MAX_CHARS = 1600
DEFAULT_INTERVAL_SEC = 20.0
SESSION_COOKIE_NAMES = ("chabot_session", "chabot_dev_session")
ATOM_NS = {"a": "http://www.w3.org/2005/Atom"}
DECISION_ICONS = {"要検討": "🔵", "要実測": "🟢", "保留": "🟡", "対象外": "🔴"}
URL_IN_TEXT_RE = re.compile(r"https?://[A-Za-z0-9._~:/?#@!$&*+,;=%+-]+")

ENV_PROFILES = {
    "dev": {
        "base_url": "http://127.0.0.1:3000",
        "cookie_name": "chabot_dev_session",
    },
    "prod": {
        "base_url": "http://127.0.0.1:3001",
        "cookie_name": "chabot_session",
    },
}


def items_path(base: Path = BASE) -> Path:
    return base / "reports" / "items.jsonl"


def sent_state_path(base: Path = BASE, env: str = "dev", source: str = "items") -> Path:
    prefix = "chatbot_judgments_sent" if source == "judgments" else "chatbot_sent"
    return base / "state" / f"{prefix}.{env}.json"


def item_identity(item: dict) -> str:
    return f"{item.get('source', '')}|{item.get('key', '')}"


def load_env_file(path: Path) -> dict[str, str]:
    """シンプルな .env ファイルを読み込み、os.environ 未設定のキーだけ反映する。"""
    loaded: dict[str, str] = {}
    if not path.exists():
        return loaded
    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("export "):
            line = line[len("export "):].strip()
        if "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in ('"', "'"):
            value = value[1:-1]
        if key:
            loaded[key] = value
            os.environ.setdefault(key, value)
    return loaded


def load_env_profile_files(base: Path, env: str) -> None:
    """環境別設定ファイル（.env.<env> / .env.chatbot.<env> / .llm-watch.env）が存在すれば読み込む。"""
    for name in (f".env.chatbot.{env}", f".env.{env}", ".llm-watch.env"):
        load_env_file(base / name)


def resolve_runtime_config(env: str) -> dict[str, str]:
    """選択された環境プロファイル（dev/prod）と環境変数から実行設定を解決する。"""
    if env not in ENV_PROFILES:
        raise ValueError(f"未対応の環境です: {env} (dev または prod を指定)")
    profile = ENV_PROFILES[env]
    return {
        "env": env,
        "base_url": os.environ.get("CHATBOT_BASE_URL") or profile["base_url"],
        "cookie_name": os.environ.get("CHATBOT_COOKIE_NAME") or profile["cookie_name"],
        "login_id": os.environ.get("CHATBOT_LOGIN_ID", ""),
        "password": os.environ.get("CHATBOT_PASSWORD", ""),
        "room_id": os.environ.get("CHATBOT_ROOM_ID", ""),
        "room_name": os.environ.get("CHATBOT_ROOM_NAME", ""),
        "interval": os.environ.get("CHATBOT_POST_INTERVAL_SEC", str(DEFAULT_INTERVAL_SEC)),
    }


def load_latest_items(path: Path) -> tuple[str | None, list[dict]]:
    """items.jsonl から最新の fetched 時刻に該当する新着アイテム一覧を取得する。"""
    if not path.exists():
        return None, []

    rows = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        rows.append(json.loads(line))

    if not rows:
        return None, []

    latest_fetched = max(r.get("fetched", "") for r in rows)
    latest_items = [r for r in rows if r.get("fetched", "") == latest_fetched]
    return latest_fetched, latest_items


def load_sent_keys(path: Path) -> set[str]:
    """送信済みアイテムID集合を chatbot 専用状態ファイルから読み込む。"""
    if not path.exists():
        return set()
    data = json.loads(path.read_text(encoding="utf-8"))
    return set(data.get("sent", []))


def save_sent_keys(path: Path, keys: set[str]) -> None:
    """送信済みアイテムID集合を chatbot 専用状態ファイルへ原子的に書き込む。"""
    path.parent.mkdir(parents=True, exist_ok=True)
    text = json.dumps({"sent": sorted(keys)}, ensure_ascii=False, indent=2) + "\n"
    temp = None
    try:
        with tempfile.NamedTemporaryFile("w", encoding="utf-8", dir=path.parent, delete=False) as f:
            temp = Path(f.name)
            f.write(text)
        os.replace(temp, path)
    finally:
        if temp:
            temp.unlink(missing_ok=True)


def format_jst(iso_str: str | None) -> str:
    """ISO8601 文字列を JST 表示に整形する。"""
    if not iso_str:
        return "不明"
    try:
        dt = datetime.fromisoformat(iso_str.replace("Z", "+00:00"))
        return dt.astimezone(JST).strftime("%Y-%m-%d %H:%M JST")
    except ValueError:
        return iso_str


def format_item_block(idx: int, item: dict) -> str:
    """1件分のアイテムを Markdown リスト項目に整形する。"""
    kind = item.get("kind", "unknown")
    title = item.get("title", "(no title)")
    url = item.get("url", "")
    event_jst = format_jst(item.get("event_time"))
    return f"{idx}. **[{kind}]** {title}\n   - URL: {url}\n   - 発生日時: {event_jst}"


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


def _clean_judgment_text(text: str, limit: int) -> str:
    """冗長なインラインURL・日付カッコ書きを除去して指定文字数以内に丸める（トークン節約）。"""
    cleaned = URL_IN_TEXT_RE.sub("", str(text or ""))
    cleaned = re.sub(r"[、,]\s*(?:取得日|確認日)?\s*\d{4}-\d{2}-\d{2}(?=\s*[）)])", "", cleaned)
    cleaned = re.sub(r"[（(]\s*[、,]?\s*(?:取得日|確認日)?\s*\d{4}-\d{2}-\d{2}[^）)]*[）)]", "", cleaned)
    cleaned = re.sub(r"(?:[、,]\s*){2,}", ", ", cleaned)
    cleaned = re.sub(r"([（(])\s*[、,]+\s*", r"\1", cleaned)
    cleaned = re.sub(r"\s*[、,]+\s*([）)])", r"\1", cleaned)
    cleaned = re.sub(r"[（(]\s*[）)]", "", cleaned)
    cleaned = re.sub(r"\s{2,}", " ", cleaned).strip()
    if len(cleaned) <= limit:
        return cleaned
    return cleaned[: max(1, limit - 1)].rstrip() + "…"


def load_latest_judgments(base: Path = BASE, run_id: str | None = None) -> tuple[dict | None, list[dict]]:
    """完了済み（complete/partial）の最新ジャッジ結果から input と result を結合して返す。"""
    judgments_dir = base / "reports" / "judgments"
    if not judgments_dir.exists():
        return None, []
    candidates_dirs = [judgments_dir / run_id] if run_id else sorted(judgments_dir.iterdir(), reverse=True)
    target_dir = None
    manifest = None
    for d in candidates_dirs:
        m_path = d / "manifest.json"
        if not (d.is_dir() and m_path.exists() and (d / "input.json").exists() and (d / "result.json").exists()):
            continue
        m_data = json.loads(m_path.read_text(encoding="utf-8"))
        if m_data.get("status") in ("complete", "partial"):
            target_dir = d
            manifest = m_data
            break
    if target_dir is None or manifest is None:
        return None, []

    inputs = json.loads((target_dir / "input.json").read_text(encoding="utf-8"))
    result = json.loads((target_dir / "result.json").read_text(encoding="utf-8"))
    input_by_id = {item_identity(it): it for it in inputs}
    merged: list[dict] = []
    for cand in result.get("candidates", []):
        if cand.get("verification_status") != "complete":
            continue
        cid = cand.get("id", "")
        raw_in = input_by_id.get(cid, {})
        source, _, key = cid.partition("|")
        merged.append(
            {
                "id": cid,
                "source": raw_in.get("source", source),
                "key": raw_in.get("key", key),
                "kind": raw_in.get("kind", source or "unknown"),
                "title": raw_in.get("title") or key or cid,
                "url": raw_in.get("url", ""),
                "event_time": raw_in.get("event_time"),
                "fetched": raw_in.get("fetched"),
                "decision": cand.get("decision", "保留"),
                "change": cand.get("change", ""),
                "reason": cand.get("reason", ""),
                "environment": cand.get("environment", ""),
                "negative": cand.get("negative") or [],
                "unknowns": cand.get("unknowns") or [],
                "next_action": cand.get("next_action", ""),
                "sources": cand.get("sources") or [],
                "run_id": manifest.get("run_id", target_dir.name),
                "backend": manifest.get("backend", ""),
            }
        )
    return manifest, merged


def build_judgment_post_body(entry: dict, max_chars: int = DEFAULT_JUDGMENT_MAX_CHARS) -> str:
    """ジャッジ結果1件をトークン上限ガードレール付きで人間向けに読みやすく整形する。"""
    max_chars = max(300, min(max_chars, MAX_BODY_CHARS))
    decision = entry.get("decision", "保留")
    icon = DECISION_ICONS.get(decision, "⚪")
    kind = entry.get("kind", "unknown")
    title = entry.get("title", "(no title)")
    url = entry.get("url", "")
    event_jst = format_jst(entry.get("event_time"))
    run_id = entry.get("run_id", "")

    header = [
        f"### {icon} [{decision}] {title} ({kind})",
        "",
        f"- URL: {url}" if url else f"- ID: {entry.get('id', '')}",
        f"- 発生日時: {event_jst}" + (f" / 検証: {run_id}" if run_id else ""),
    ]

    if decision == "対象外":
        # 対象外は超コンパクト形式に抑えてチャット履歴のトークン消費を防ぐ
        lines = header + [
            f"- 理由: {_clean_judgment_text(entry.get('reason', ''), 140)}",
        ]
        body = "\n".join(lines)
        return body if len(body) <= max_chars else body[: max_chars - 1].rstrip() + "…"

    lines = list(header)
    change = _clean_judgment_text(entry.get("change", ""), 260)
    reason = _clean_judgment_text(entry.get("reason", ""), 220)
    env = _clean_judgment_text(entry.get("environment", ""), 180)
    next_act = _clean_judgment_text(entry.get("next_action", ""), 140)
    if change:
        lines.append(f"- **概要**: {change}")
    if reason:
        lines.append(f"- **判定理由**: {reason}")
    if env:
        lines.append(f"- **評価環境**: {env}")

    negatives = [_clean_judgment_text(x, 120) for x in entry.get("negative", []) if str(x).strip()][:2]
    if negatives:
        lines.append(f"- **注意点**: {' ／ '.join(negatives)}")

    unknowns = [_clean_judgment_text(x, 120) for x in entry.get("unknowns", []) if str(x).strip()][:2]
    if unknowns:
        lines.append(f"- **未確認**: {' ／ '.join(unknowns)}")

    if next_act:
        lines.append(f"- **次に確認すること**: {next_act}")

    sources = [s.get("url", "") for s in entry.get("sources", []) if isinstance(s, dict) and s.get("url")]
    if sources:
        shown = ", ".join(sources[:2])
        extra = f" (+他{len(sources) - 2}件)" if len(sources) > 2 else ""
        lines.append(f"- **出典**: {shown}{extra}")

    # ガードレール: 全体が max_chars を超えた場合は末尾の補助行から順に削る
    while len("\n".join(lines)) > max_chars and len(lines) > len(header) + 1:
        lines.pop()
    body = "\n".join(lines)
    if len(body) <= max_chars:
        return body
    return body[: max_chars - 1].rstrip() + "…"


def build_single_item_body(item: dict, detail: dict | None = None, max_chars: int = MAX_BODY_CHARS) -> str:
    """1件分のアイテムを単独投稿用の本文に整形する（詳細情報があれば同梱）。"""
    kind = item.get("kind", "unknown")
    title = item.get("title", "(no title)")
    url = item.get("url", "")
    event_jst = format_jst(item.get("event_time"))
    fetched_jst = format_jst(item.get("fetched"))
    lines = [
        f"### [{kind}] {title}",
        "",
        f"- URL: {url}",
        f"- 発生日時: {event_jst}",
        f"- 検知日時: {fetched_jst}",
    ]
    if detail:
        for f in detail.get("facts", []):
            lines.append(f"- {f}")
        excerpt = (detail.get("excerpt") or "").strip()
        if excerpt:
            lines += ["", "**概要・本文抜粋:**", excerpt]

    body = "\n".join(lines)
    if len(body) <= max_chars:
        return body
    return body[: max_chars - 1].rstrip() + "…"


def build_post_bodies(fetched_at: str | None, items: list[dict], max_chars: int = MAX_BODY_CHARS) -> list[str]:
    """5,000文字制約を満たすように投稿本文（複数パート可）を組み立てる。"""
    if not items:
        return []

    fetched_jst = format_jst(fetched_at)
    base_title = f"LLM Watch 新着ニュース ({fetched_jst} / {len(items)}件)"
    intro = "クローラーが以下の新着を検知しました。内容の要約と一次情報の確認をお願いします。"

    blocks = [format_item_block(idx, it) for idx, it in enumerate(items, 1)]

    def render_part(part_blocks: list[str], part_no: int | None = None, total_parts: int | None = None) -> str:
        suffix = f" ({part_no}/{total_parts})" if part_no is not None and total_parts is not None else ""
        header = f"### {base_title}{suffix}\n\n"
        if part_no is None or part_no == 1:
            header += f"{intro}\n\n"
        return header + "\n".join(part_blocks)

    single = render_part(blocks)
    if len(single) <= max_chars:
        return [single]

    header_reserve = len(f"### {base_title} (99/99)\n\n{intro}\n\n")
    max_block_chars = max(1, max_chars - header_reserve)

    safe_blocks: list[str] = []
    for block in blocks:
        if len(block) <= max_block_chars:
            safe_blocks.append(block)
        else:
            safe_blocks.append(block[: max_block_chars - 1] + "…")

    groups: list[list[str]] = []
    current: list[str] = []
    current_len = 0
    for block in safe_blocks:
        added_len = len(block) + (1 if current else 0)
        if current and current_len + added_len > max_block_chars:
            groups.append(current)
            current = [block]
            current_len = len(block)
        else:
            current.append(block)
            current_len += added_len
    if current:
        groups.append(current)

    total = len(groups)
    bodies = [render_part(g, i, total) for i, g in enumerate(groups, 1)]
    return [b[:max_chars] for b in bodies if b.strip()]


def extract_session_cookie(
    set_cookie_headers: list[str],
    cookie_names: tuple[str, ...] = SESSION_COOKIE_NAMES,
) -> tuple[str, str]:
    """Set-Cookie ヘッダー群から (cookie_name, token) を抽出する（Secure属性の有無に依存しない）。"""
    for raw in set_cookie_headers:
        first_pair = raw.split(";", 1)[0].strip()
        if "=" not in first_pair:
            continue
        name, value = first_pair.split("=", 1)
        name = name.strip()
        value = value.strip()
        if name in cookie_names and value:
            return name, value
    raise RuntimeError(f"Set-Cookie から {', '.join(cookie_names)} を取得できませんでした")


def _request_json(
    url: str,
    method: str,
    payload: dict | None = None,
    session_cookie: tuple[str, str] | None = None,
    timeout: int = 30,
) -> tuple[int, dict | list | None, list[str]]:
    """Chabot API へ HTTP リクエストを送り、(status, parsed_json, set_cookie_list) を返す。"""
    headers = {"User-Agent": "llm-watch-chatbot-poster/0.2"}
    data = None
    if method != "GET":
        # Chabot の CSRF 対策（protectMutations）要件。Origin は付与しない。
        headers["Content-Type"] = "application/json"
        headers["X-Chabot-Request"] = "1"
    if payload is not None:
        data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    if session_cookie:
        cookie_name, session_token = session_cookie
        headers["Cookie"] = f"{cookie_name}={session_token}"

    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw_body = resp.read().decode("utf-8", errors="replace")
            set_cookies = resp.headers.get_all("Set-Cookie") or []
            parsed = json.loads(raw_body) if raw_body.strip() else None
            return resp.status, parsed, set_cookies
    except urllib.error.HTTPError as e:
        err_body = e.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"HTTP {e.code} ({url}): {err_body}") from e
    except urllib.error.URLError as e:
        raise RuntimeError(f"接続エラー ({url}): {e.reason}") from e


def login(
    base_url: str,
    login_id: str,
    password: str,
    cookie_name: str = "",
    timeout: int = 30,
) -> tuple[str, str]:
    """Chabot API にログインして (cookie_name, token) を返す。"""
    url = f"{base_url.rstrip('/')}/api/auth/login"
    _, _, set_cookies = _request_json(
        url,
        method="POST",
        payload={"loginId": login_id, "password": password},
        timeout=timeout,
    )
    names = (cookie_name,) if cookie_name else SESSION_COOKIE_NAMES
    return extract_session_cookie(set_cookies, cookie_names=names)


def fetch_rooms(base_url: str, session_cookie: tuple[str, str], timeout: int = 30) -> list[dict]:
    """参加・閲覧可能なスペース一覧を取得する。"""
    url = f"{base_url.rstrip('/')}/api/rooms"
    _, parsed, _ = _request_json(url, method="GET", session_cookie=session_cookie, timeout=timeout)
    if not isinstance(parsed, list):
        raise RuntimeError("GET /api/rooms の応答が配列ではありません")
    return parsed


def resolve_room_id(base_url: str, session_cookie: tuple[str, str], room_id_raw: str, room_name: str) -> int:
    """CHATBOT_ROOM_ID またはスペース名から正の整数 roomId を解決する。"""
    if room_id_raw:
        try:
            rid = int(room_id_raw)
        except ValueError as e:
            raise ValueError(f"CHATBOT_ROOM_ID は正の整数である必要があります: {room_id_raw}") from e
        if rid <= 0:
            raise ValueError(f"CHATBOT_ROOM_ID は正の整数である必要があります: {rid}")
        return rid

    if room_name:
        rooms = fetch_rooms(base_url, session_cookie)
        matched = [r for r in rooms if r.get("name") == room_name]
        if len(matched) == 1 and isinstance(matched[0].get("id"), int) and matched[0]["id"] > 0:
            return matched[0]["id"]
        if len(matched) > 1:
            raise RuntimeError(f"同名スペースが複数存在します: {room_name} -> {[r.get('id') for r in matched]}")
        raise RuntimeError(f"スペースが見つかりません: {room_name}")

    raise ValueError("CHATBOT_ROOM_ID または --room-name (CHATBOT_ROOM_NAME) を指定してください")


def post_to_room(base_url: str, session_cookie: tuple[str, str], room_id: int, body: str, timeout: int = 30) -> dict:
    """指定スペースへ投稿し、レスポンス JSON を返す。"""
    if not body.strip() or len(body) > MAX_BODY_CHARS:
        raise ValueError(f"body は空白除き1〜{MAX_BODY_CHARS}文字である必要があります (len={len(body)})")
    url = f"{base_url.rstrip('/')}/api/rooms/{room_id}/posts"
    status, parsed, _ = _request_json(
        url,
        method="POST",
        payload={"body": body},
        session_cookie=session_cookie,
        timeout=timeout,
    )
    if status not in (200, 201):
        raise RuntimeError(f"予期しないステータス {status}")
    return parsed if isinstance(parsed, dict) else {"status": status}


def main() -> int:
    # まず --env だけを先に解釈し、環境別 .env ファイルを読み込んでから各引数の既定値を決める
    pre_parser = argparse.ArgumentParser(add_help=False)
    pre_parser.add_argument("--env", choices=tuple(ENV_PROFILES), default=os.environ.get("CHATBOT_ENV", "dev"))
    pre_args, _ = pre_parser.parse_known_args()
    load_env_profile_files(BASE, pre_args.env)
    cfg = resolve_runtime_config(pre_args.env)

    parser = argparse.ArgumentParser(description="検知結果を Chabot API に投稿する")
    parser.add_argument("--env", choices=tuple(ENV_PROFILES), default=cfg["env"], help="実行環境 (dev / prod、既定: dev)")
    parser.add_argument("--base-url", default=cfg["base_url"], help="Chabot API のベース URL")
    parser.add_argument("--login-id", default=cfg["login_id"], help="ログイン ID")
    parser.add_argument("--password", default=cfg["password"], help="パスワード")
    parser.add_argument("--room-id", default=cfg["room_id"], help="投稿先スペースの数値 ID")
    parser.add_argument("--room-name", default=cfg["room_name"], help="投稿先スペース名")
    parser.add_argument("--cookie-name", default=cfg["cookie_name"], help="セッション Cookie 名")
    parser.add_argument("--interval", type=float, default=float(cfg["interval"]), help="複数回投稿する際の間隔（秒、既定: 20）")
    parser.add_argument(
        "--source",
        choices=("items", "judgments"),
        default=os.environ.get("CHATBOT_SOURCE", "items"),
        help="投稿元データ (items=生の検知結果 / judgments=ジャッジ検証結果、既定: items)",
    )
    parser.add_argument("--run-id", default=None, help="--source judgments 時に指定する特定の検証 run_id")
    parser.add_argument(
        "--max-post-chars",
        type=int,
        default=int(os.environ.get("CHATBOT_JUDGMENT_MAX_CHARS", str(DEFAULT_JUDGMENT_MAX_CHARS))),
        help=f"1投稿あたりの文字数上限ガードレール（既定: {DEFAULT_JUDGMENT_MAX_CHARS}、上限: {MAX_BODY_CHARS}）",
    )
    parser.add_argument(
        "--skip-excluded",
        action="store_true",
        default=os.environ.get("CHATBOT_SKIP_EXCLUDED", "").lower() in ("1", "true", "yes"),
        help="--source judgments 時に『対象外』候補を投稿しない",
    )
    parser.add_argument("--max-items", type=int, default=0, help="投稿する最大件数（0=全件）")
    parser.add_argument("--batch", action="store_true", help="1件ずつではなく複数件をまとめて投稿する")
    parser.add_argument("--no-enrich", action="store_true", help="一次ソースの本文・メタデータ追加取得をスキップする")
    parser.add_argument("--list-rooms", action="store_true", help="ログインしてスペース一覧を表示し終了する")
    parser.add_argument("--force", action="store_true", help="送信済み状態に関わらず最新バッチを再送する")
    parser.add_argument("--dry-run", action="store_true", help="APIへ送信せず投稿本文だけ表示する")
    args = parser.parse_args()

    if args.interval < 0:
        print("エラー: --interval は 0 以上を指定してください。", file=sys.stderr)
        return 1
    if args.max_items < 0:
        print("エラー: --max-items は 0 以上を指定してください。", file=sys.stderr)
        return 1

    if args.max_post_chars < 300 or args.max_post_chars > MAX_BODY_CHARS:
        print(f"エラー: --max-post-chars は 300〜{MAX_BODY_CHARS} の範囲で指定してください。", file=sys.stderr)
        return 1

    base_url = args.base_url.rstrip("/")

    if args.list_rooms:
        if not args.login_id or not args.password:
            print("エラー: CHATBOT_LOGIN_ID と CHATBOT_PASSWORD を指定してください。", file=sys.stderr)
            return 1
        session_cookie = login(base_url, args.login_id, args.password, cookie_name=args.cookie_name)
        rooms = fetch_rooms(base_url, session_cookie)
        for r in rooms:
            print(f"id={r.get('id')}\tname={r.get('name')}\tdescription={r.get('description', '')}")
        return 0

    state_file = sent_state_path(BASE, args.env, source=args.source)
    sent_keys = load_sent_keys(state_file)

    fetched_at = None
    if args.source == "judgments":
        manifest, merged = load_latest_judgments(BASE, run_id=args.run_id)
        if not merged:
            print("投稿対象の検証完了アイテムがありません。")
            return 0
        target_items = merged if args.force else [it for it in merged if item_identity(it) not in sent_keys]
        if args.skip_excluded:
            target_items = [it for it in target_items if it.get("decision") != "対象外"]
        if args.max_items > 0:
            target_items = target_items[: args.max_items]
        if not target_items:
            print("最新ジャッジ結果のアイテムはすべて送信済み（または対象外スキップ）です。")
            return 0
    else:
        fetched_at, latest_items = load_latest_items(items_path(BASE))
        if not latest_items:
            print("投稿対象の新着アイテムがありません。")
            return 0

        target_items = latest_items if args.force else [it for it in latest_items if item_identity(it) not in sent_keys]
        if args.max_items > 0:
            target_items = target_items[: args.max_items]

        if not target_items:
            print("最新バッチのアイテムはすべて送信済みです（再送する場合は --force を指定）。")
            return 0

    session_cookie = None
    room_id = None
    if not args.dry_run:
        if not args.login_id or not args.password:
            print("エラー: CHATBOT_LOGIN_ID と CHATBOT_PASSWORD を指定してください。", file=sys.stderr)
            return 1
        try:
            # サーバー停止中に外部API(enrich_item)を叩かないよう、先にログイン・疎通確認を行う
            session_cookie = login(base_url, args.login_id, args.password, cookie_name=args.cookie_name)
            room_id = resolve_room_id(base_url, session_cookie, args.room_id, args.room_name)
        except (RuntimeError, ValueError) as e:
            print(f"エラー: {e}", file=sys.stderr)
            return 1

    if args.source == "judgments":
        post_units = [
            (build_judgment_post_body(it, max_chars=args.max_post_chars), [it])
            for it in target_items
        ]
    elif args.batch:
        bodies = build_post_bodies(fetched_at, target_items)
        post_units = [(body, target_items) for body in bodies]
    else:
        post_units = []
        for it in target_items:
            detail = None if args.no_enrich else enrich_item(it)
            post_units.append((build_single_item_body(it, detail=detail), [it]))

    if args.dry_run:
        print("=== DRY RUN (未送信) ===")
        print(f"Env      : {args.env} (cookie={args.cookie_name}, state={state_file.name})")
        print(f"Base URL : {base_url}")
        print(f"Room ID  : {args.room_id or '(未設定)'} / Room Name: {args.room_name or '(未設定)'}")
        print(f"Mode     : {'batch' if args.batch else 'per-item'} / Interval: {args.interval:g}s")
        print(f"対象件数 : {len(target_items)}件 (投稿回数: {len(post_units)})")
        for idx, (body, _) in enumerate(post_units, 1):
            print(f"\n--- Post {idx}/{len(post_units)} ({len(body)} chars) ---")
            print(json.dumps({"body": body}, ensure_ascii=False, indent=2))
        return 0

    for idx, (body, unit_items) in enumerate(post_units, 1):
        if idx > 1 and args.interval > 0:
            print(f"次の投稿まで {args.interval:g} 秒待機中...")
            time.sleep(args.interval)
        try:
            res = post_to_room(base_url, session_cookie, room_id, body)
        except RuntimeError as e:
            print(f"エラー: {e}", file=sys.stderr)
            return 1
        print(f"投稿成功 ({idx}/{len(post_units)}): post_id={res.get('id')} room_id={res.get('roomId', room_id)}")
        if not args.batch:
            sent_keys.update(item_identity(it) for it in unit_items)
            save_sent_keys(state_file, sent_keys)

    if args.batch:
        sent_keys.update(item_identity(it) for it in target_items)
        save_sent_keys(state_file, sent_keys)
    return 0


if __name__ == "__main__":
    sys.exit(main())
