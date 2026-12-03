#!/usr/bin/env bash
# cron / タスクスケジューラ から呼ぶ入口。ログは logs/run.log に追記する。
# GITHUB_TOKEN は ~/.llm-watch.env に `export GITHUB_TOKEN=...` として置く(chmod 600)。
cd "$(dirname "$0")" || exit 1
mkdir -p logs
[ -f "$HOME/.llm-watch.env" ] && . "$HOME/.llm-watch.env"
[ -f .llm-watch.env ] && . ./.llm-watch.env
export LLM_WATCH_HOME="$(pwd)"
{
  echo "=== $(date -u +%FT%TZ) ==="
  python3 detect.py
  result=$?
  echo "exit=$result"
} >> logs/run.log 2>&1
exit "$result"
