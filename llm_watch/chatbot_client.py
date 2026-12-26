"""Chabot APIの通信、認証、投稿先の解決。"""
import json
import urllib.error
import urllib.request

MAX_BODY_CHARS = 5000
SESSION_COOKIE_NAMES = ("chabot_session", "chabot_dev_session")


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
