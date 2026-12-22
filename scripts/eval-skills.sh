#!/usr/bin/env bash
set -uo pipefail
cd "$(dirname "$0")/.."

check_python() {
  "$@" -c 'import sys; raise SystemExit(0 if sys.version_info >= (3, 9) else 1)' >/dev/null 2>&1
}

if command -v python3 >/dev/null 2>&1 && check_python python3; then
  exec python3 scripts/eval_skills.py "$@"
elif command -v python >/dev/null 2>&1 && check_python python; then
  exec python scripts/eval_skills.py "$@"
elif command -v py >/dev/null 2>&1 && check_python py -3; then
  exec py -3 scripts/eval_skills.py "$@"
elif command -v uv >/dev/null 2>&1 && check_python uv run --no-project python; then
  exec uv run --no-project python scripts/eval_skills.py "$@"
else
  echo "error: Python >= 3.9 not found (tried python3, python, py -3, uv run --no-project python)" >&2
  exit 127
fi
