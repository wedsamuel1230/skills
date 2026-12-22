#!/usr/bin/env bash
# Thin wrapper around scripts/verify_feature.py; preserves arguments and exit code.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SCRIPT="$ROOT/scripts/verify_feature.py"

PY_CMD=()

probe_candidate() {
  local exe="$1"
  shift || true
  local path
  path="$(command -v "$exe" 2>/dev/null || true)"
  [ -n "$path" ] || return 1
  case "${path,,}" in
    *windowsapps*) return 1 ;;
  esac
  if env PYLAUNCHER_ALLOW_INSTALL=0 "$exe" "$@" -c \
    'import sys; sys.exit(0 if sys.version_info >= (3, 9) else 1)' \
    >/dev/null 2>&1; then
    PY_CMD=("$exe" "$@")
    return 0
  fi
  return 1
}

if [ -f "$SCRIPT" ]; then
  for candidate in python3 python; do
    if [ ${#PY_CMD[@]} -eq 0 ]; then
      probe_candidate "$candidate" || true
    fi
  done
  if [ ${#PY_CMD[@]} -eq 0 ]; then
    probe_candidate py -3 || true
  fi
fi

if [ ${#PY_CMD[@]} -eq 0 ]; then
  echo "error: Python >= 3.9 is required to run scripts/verify_feature.py." >&2
  echo "Install Python (winget / brew / package manager) or use uv, then rerun." >&2
  exit 1
fi

if [ ! -f "$SCRIPT" ]; then
  echo "error: missing $SCRIPT" >&2
  exit 1
fi

exec "${PY_CMD[@]}" "$SCRIPT" "$@"
