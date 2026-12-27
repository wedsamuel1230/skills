#!/usr/bin/env bash
# Shared Python runtime probe for the Bash wrappers.
# Bash 3.2 / POSIX-safe: no Bash 4 case-modification expansions, no GNU timeout.

PYTHON_CMD=()
PYTHON_PROBE_TIMEOUT="${PYTHON_PROBE_TIMEOUT:-5}"
case "$PYTHON_PROBE_TIMEOUT" in
  ''|*[!0-9]*) PYTHON_PROBE_TIMEOUT=5 ;;
esac
if [ "$PYTHON_PROBE_TIMEOUT" -lt 1 ]; then
  PYTHON_PROBE_TIMEOUT=5
fi

print_python_guidance() {
  echo "error: Python >= 3.9 is required, but no suitable runtime was found." >&2
  printf '%s\n' \
    "Install Python 3.9 or newer, then rerun this command:" \
    "  Windows: winget install -e --id Python.Python.3.12" \
    "  macOS:   brew install python@3.12" \
    "  Debian/Ubuntu: sudo apt-get install python3" \
    "  Any OS:  install uv from https://docs.astral.sh/uv/ and rerun" >&2
}

_probe_python_candidate() {
  local exe="$1"
  shift || true
  local path=""
  path="$(command -v "$exe" 2>/dev/null || true)"
  if [ -z "$path" ]; then
    return 1
  fi
  local path_lc=""
  path_lc="$(printf '%s' "$path" | tr '[:upper:]' '[:lower:]' 2>/dev/null || true)"
  case "$path_lc" in
    *windowsapps*) return 1 ;;
  esac

  local pid=0
  local ticks=0
  local limit="$PYTHON_PROBE_TIMEOUT"
  env PYLAUNCHER_ALLOW_INSTALL=0 PIP_NO_INPUT=1 "$exe" "$@" -c \
    'import sys; sys.exit(0 if sys.version_info >= (3, 9) else 1)' >/dev/null 2>&1 &
  pid=$!
  while kill -0 "$pid" 2>/dev/null; do
    if [ "$ticks" -ge "$limit" ]; then
      kill "$pid" 2>/dev/null || true
      wait "$pid" 2>/dev/null || true
      return 1
    fi
    sleep 1 || true
    ticks=$((ticks + 1))
  done
  if wait "$pid" 2>/dev/null; then
    PYTHON_CMD=("$exe" "$@")
    return 0
  fi
  return 1
}

find_python() {
  PYTHON_CMD=()
  if _probe_python_candidate python3; then return 0; fi
  if _probe_python_candidate python; then return 0; fi
  if _probe_python_candidate py -3; then return 0; fi
  if _probe_python_candidate uv run --no-project python; then return 0; fi
  return 1
}
