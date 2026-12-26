"""Chabotの投稿本文を生成し、文字数上限に合わせて分割する。"""
from datetime import datetime
import re
from typing import NamedTuple

from .chatbot_client import MAX_BODY_CHARS
from .models import DECISION_ICONS, JST, URL_IN_TEXT

DEFAULT_JUDGMENT_MAX_CHARS = 1600


class PostUnit(NamedTuple):
    """送信成功後に既読として保存する候補と本文の組。"""
    body: str
    items: list[dict]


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


def _clean_judgment_text(text: str, limit: int) -> str:
    """冗長なインラインURL・日付カッコ書きを除去して指定文字数以内に丸める（トークン節約）。"""
    cleaned = URL_IN_TEXT.sub("", str(text or ""))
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


def build_judgment_post_body(entry: dict, max_chars: int = DEFAULT_JUDGMENT_MAX_CHARS) -> str:
    """検証結果1件を投稿の文字数上限に合わせて整形する。"""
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


def build_batch_units(fetched_at: str | None, items: list[dict], max_chars: int = MAX_BODY_CHARS) -> list[PostUnit]:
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
        return [PostUnit(single, items)]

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
    units = []
    offset = 0
    for number, group in enumerate(groups, 1):
        body = render_part(group, number, total)
        units.append(PostUnit(body[:max_chars], items[offset:offset + len(group)]))
        offset += len(group)
    return units


def build_post_bodies(fetched_at, items, max_chars=MAX_BODY_CHARS):
    return [body for body, _ in build_batch_units(fetched_at, items, max_chars)]
