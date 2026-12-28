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
import sys
import time
from pathlib import Path

from llm_watch.chatbot_client import (MAX_BODY_CHARS, extract_session_cookie, fetch_rooms,
                                     login, post_to_room, resolve_room_id)
from llm_watch.chatbot_formatter import (DEFAULT_JUDGMENT_MAX_CHARS, PostUnit, build_batch_units,
                                        build_judgment_post_body, build_post_bodies,
                                        build_single_item_body)
from llm_watch.enrichment import enrich_item
from llm_watch.models import identity as item_identity
from llm_watch.storage import read_items, write_json

DEFAULT_INTERVAL_SEC = 20.0
BASE = Path(os.environ.get("LLM_WATCH_HOME", str(Path(__file__).resolve().parent)))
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

    rows = list(read_items(path))
    if not rows:
        return None, []

    latest_fetched = max((r.get("fetched") or "") for r in rows)
    latest_items = [r for r in rows if (r.get("fetched") or "") == latest_fetched]
    return latest_fetched, latest_items


def load_sent_keys(path: Path) -> set[str]:
    """送信済みアイテムID集合を chatbot 専用状態ファイルから読み込む。"""
    if not path.exists():
        return set()
    data = json.loads(path.read_text(encoding="utf-8"))
    return set(data.get("sent", []))


def save_sent_keys(path: Path, keys: set[str]) -> None:
    """送信済みアイテムID集合を chatbot 専用状態ファイルへ原子的に書き込む。"""
    write_json(path, {"sent": sorted(keys)})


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


def parse_args():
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
    return parser.parse_args()


def select_targets(args, sent_keys):
    """最新の検知回または指定した検証回から未送信の候補を選ぶ。"""
    fetched_at = None
    if args.source == "judgments":
        _, items = load_latest_judgments(BASE, run_id=args.run_id)
        if args.skip_excluded:
            items = [item for item in items if item.get("decision") != "対象外"]
    else:
        fetched_at, items = load_latest_items(items_path(BASE))
    if not args.force:
        items = [item for item in items if item_identity(item) not in sent_keys]
    if args.max_items > 0:
        items = items[:args.max_items]
    if not items:
        print("投稿対象のアイテムがありません。")
    return fetched_at, items


def main() -> int:
    args = parse_args()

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

    fetched_at, target_items = select_targets(args, sent_keys)
    if not target_items:
        return 0

    destination = None
    if not args.dry_run:
        if not args.login_id or not args.password:
            print("エラー: CHATBOT_LOGIN_ID と CHATBOT_PASSWORD を指定してください。", file=sys.stderr)
            return 1
        try:
            # サーバー停止中に外部API(enrich_item)を叩かないよう、先にログイン・疎通確認を行う
            session_cookie = login(base_url, args.login_id, args.password, cookie_name=args.cookie_name)
            room_id = resolve_room_id(base_url, session_cookie, args.room_id, args.room_name)
            destination = (session_cookie, room_id)
        except (RuntimeError, ValueError) as e:
            print(f"エラー: {e}", file=sys.stderr)
            return 1

    if args.source == "judgments":
        post_units = [
            PostUnit(build_judgment_post_body(it, max_chars=args.max_post_chars), [it])
            for it in target_items
        ]
    elif args.batch:
        post_units = build_batch_units(fetched_at, target_items)
    else:
        post_units = []
        for it in target_items:
            detail = None if args.no_enrich else enrich_item(it)
            post_units.append(PostUnit(build_single_item_body(it, detail=detail), [it]))

    if destination is None:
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

    session_cookie, room_id = destination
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
        sent_keys.update(item_identity(item) for item in unit_items)
        save_sent_keys(state_file, sent_keys)
    return 0


if __name__ == "__main__":
    sys.exit(main())
