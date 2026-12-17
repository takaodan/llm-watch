#!/usr/bin/env bash
# cron から 1 日 1 回の検証ジョブ（agy / Gemini 枠）を呼ぶ入口。
# ログは logs/judge.log に追記し、検証成功時はレポート成果物だけを自動で commit & push する。
# 二重起動は judge.py 内の state/judge.lock で防止される。
set -u
cd "$(dirname "$0")" || exit 1
mkdir -p logs state
export LLM_WATCH_HOME="$(pwd)"
export PATH="$HOME/.gemini/bin:$HOME/.local/bin:$PATH"

publish_latest_report() {
  local run_id
  run_id="$(python3 - <<'PY'
import json
from pathlib import Path
best = None
for m in sorted(Path('reports/judgments').glob('*/manifest.json')):
    data = json.loads(m.read_text(encoding='utf-8'))
    if data.get('status') in ('complete', 'partial'):
        best = data.get('run_id')
if best:
    print(best)
PY
)"
  if [ -z "$run_id" ]; then
    echo "skip publish: no completed judgment found"
    return 0
  fi
  local report_dir="reports/judgments/$run_id"
  if git diff --quiet -- README.md reports/README.md && [ -z "$(git status --porcelain -- "$report_dir")" ]; then
    echo "skip publish: no report changes for $run_id"
    return 0
  fi
  git add -- README.md reports/README.md "$report_dir" &&
    git commit --only -m "Publish verification report ($run_id)" -- README.md reports/README.md "$report_dir" &&
    git push origin HEAD
}

{
  echo "=== $(date -u +%FT%TZ) ==="
  python3 judge.py --backend agy --limit 10 "$@"
  result=$?
  echo "judge_exit=$result"
  if [ "$result" -eq 0 ] || [ "$result" -eq 2 ]; then
    if ! publish_latest_report; then
      echo "publish_failed=1"
      result=1
    fi
  fi
  echo "exit=$result"
} >> logs/judge.log 2>&1
exit "$result"
