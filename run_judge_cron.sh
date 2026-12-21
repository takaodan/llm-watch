#!/usr/bin/env bash
set -u
cd "$(dirname "$0")" || exit 1
mkdir -p logs state || exit 1
exec >> logs/judge.log 2>&1
export PYTHONUTF8=1
export LLM_WATCH_HOME="$PWD"
export PATH="$HOME/.gemini/bin:$HOME/.local/bin:$PATH"
export GIT_AUTHOR_EMAIL="112962304+takaodan@users.noreply.github.com"
export GIT_COMMITTER_EMAIL="$GIT_AUTHOR_EMAIL"
echo "=== $(date -u +%FT%TZ) ==="
if [[ $# == 1 && $1 == --publish-only ]]; then
  python3 scripts/publish_reports.py --publish-only
else
  python3 scripts/publish_reports.py --backend agy --model gemini-4-hydrogen-low \
    --since-hours 24 --newest-first --limit 5 "$@"
fi
result=$?
echo "exit=$result"
exit "$result"
