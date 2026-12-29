#!/usr/bin/env bash
# Crée l'environnement virtuel .venv et installe les bibliothèques.
set -euo pipefail
cd "$(dirname "$0")/.."

# On vérifie la version de Python
if ! python3 -c 'import sys; sys.exit(sys.version_info < (3, 12))'; then
  echo "ERREUR : il faut Python 3.12 ou plus récent." >&2
  exit 1
fi

python3 -m venv .venv
.venv/bin/python -m pip install --quiet --upgrade pip
.venv/bin/python -m pip install --quiet -r requirements.txt
echo "Installation terminée."
