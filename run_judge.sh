#!/usr/bin/env bash
# Manual entry point. No cron registration or Git publishing.
set -euo pipefail
cd "$(dirname "$0")"
exec python3 judge.py "$@"
