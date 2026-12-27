#!/usr/bin/env bash
# Thin wrapper around scripts/verify_feature.py; preserves arguments and exit code.
set -euo pipefail

HERE="$(cd "$(dirname "$0")" && pwd)"
ROOT="$(cd "$HERE/.." && pwd)"
SCRIPT="$ROOT/scripts/verify_feature.py"
HELPER="$HERE/find_python.sh"

if [ ! -f "$HELPER" ]; then
  echo "error: missing $HELPER" >&2
  exit 1
fi
if [ ! -f "$SCRIPT" ]; then
  echo "error: missing $SCRIPT" >&2
  exit 1
fi

. "$HELPER"

if ! find_python; then
  print_python_guidance
  exit 1
fi

exec "${PYTHON_CMD[@]}" "$SCRIPT" "$@"
