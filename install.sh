#!/usr/bin/env bash
# Thin cross-platform wrapper around install.py.
# Runtime probing lives in scripts/find_python.sh (Bash 3.2 compatible).
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SCRIPT="$ROOT/install.py"
HELPER="$ROOT/scripts/find_python.sh"

if [ ! -f "$SCRIPT" ]; then
  echo "error: missing $SCRIPT" >&2
  exit 1
fi
if [ ! -f "$HELPER" ]; then
  echo "error: missing $HELPER" >&2
  exit 1
fi

. "$HELPER"

if ! find_python; then
  print_python_guidance
  exit 1
fi

exec "${PYTHON_CMD[@]}" "$SCRIPT" "$@"
