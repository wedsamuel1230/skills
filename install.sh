#!/usr/bin/env bash
# Thin cross-platform wrapper around install.py.
# Probes Python >= 3.9 by executing a version check; copy-only installation.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SCRIPT="$ROOT/install.py"

if [ ! -f "$SCRIPT" ]; then
  echo "error: missing $SCRIPT" >&2
  exit 1
fi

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

probe_candidate python3 || true
if [ ${#PY_CMD[@]} -eq 0 ]; then
  probe_candidate python || true
fi
if [ ${#PY_CMD[@]} -eq 0 ]; then
  probe_candidate py -3 || true
fi
if [ ${#PY_CMD[@]} -eq 0 ]; then
  probe_candidate uv run --no-project python || true
fi

if [ ${#PY_CMD[@]} -eq 0 ]; then
  echo "error: Python >= 3.9 is required, but no suitable runtime was found." >&2
  printf '%s\n' \
    "Install Python 3.9 or newer, then rerun ./install.sh:" \
    "  Windows: winget install -e --id Python.Python.3.12" \
    "  macOS:   brew install python@3.12" \
    "  Debian/Ubuntu: sudo apt-get install python3" \
    "  Any OS:  install uv from https://docs.astral.sh/uv/ and rerun" >&2
  exit 1
fi

exec "${PY_CMD[@]}" "$SCRIPT" "$@"
