#!/usr/bin/env bash
# Lance le dashboard. Usage : bash scripts/run.sh [yahoo|copie|exemple]
set -euo pipefail
cd "$(dirname "$0")/.."

SOURCE="${1:-yahoo}"
if [ "$SOURCE" != "yahoo" ] && [ "$SOURCE" != "copie" ] && [ "$SOURCE" != "exemple" ]; then
  echo "Usage : bash scripts/run.sh [yahoo|copie|exemple]" >&2
  exit 2
fi

export MARKETPULSE_SOURCE="$SOURCE"
.venv/bin/python -m src.app.main
