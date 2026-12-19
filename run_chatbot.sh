#!/usr/bin/env bash
# cron から Chabot 投稿を呼ぶ入口（GitHub README 更新や detect.py とは独立）。
# ログは logs/chatbot.log に追記し、flock で二重起動を防ぐ。
set -u
cd "$(dirname "$0")" || exit 1
mkdir -p logs state
export LLM_WATCH_HOME="$(pwd)"

exec 9>"$LLM_WATCH_HOME/state/chatbot.lock"
if ! flock -n 9; then
  exit 0
fi

{
  echo "=== $(date -u +%FT%TZ) ==="
  python3 post_chatbot.py "$@"
  result=$?
  echo "exit=$result"
} >> logs/chatbot.log 2>&1
exit "$result"
