#!/usr/bin/env bash
set -uo pipefail

script_dir="$(cd "$(dirname "$0")" && pwd)"
# shellcheck source=scripts/find_python.sh
. "$script_dir/find_python.sh"

cd "$script_dir/.."

if ! find_python; then
  print_python_guidance
  exit 127
fi

exec "${PYTHON_CMD[@]}" scripts/eval_skills.py "$@"
