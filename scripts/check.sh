#!/usr/bin/env bash
# Lance les mêmes vérifications que la CI : style (Ruff) puis tests (pytest).
set -euo pipefail
cd "$(dirname "$0")/.."

.venv/bin/ruff check .
.venv/bin/ruff format --check .
.venv/bin/python -m pytest -q
