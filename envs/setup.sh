#!/usr/bin/env bash
set -euo pipefail

VENV_ROOT="${VENV_ROOT:-$HOME/.venvs}"
HERE="$(cd "$(dirname "$0")" && pwd)"
mkdir -p "$VENV_ROOT"

for name in mmm-meridian mmm-pymc; do
  python3.12 -m venv --clear "$VENV_ROOT/$name"
  "$VENV_ROOT/$name/bin/pip" install --quiet -r "$HERE/$name.txt"
  "$VENV_ROOT/$name/bin/pip" check
done
