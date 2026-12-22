#!/usr/bin/env bash
set -uo pipefail
cd "$(dirname "$0")/.."

# Compatibility wrapper for the old behaviour eval. Live trigger scoring is
# opt-in and requires omp; it exits non-zero with a parked message instead of
# silently skipping when omp is unavailable.
if [[ " $* " == *" --live "* ]]; then
  exec bash scripts/eval-skills.sh "$@"
fi

exec bash scripts/eval-skills.sh --live --model "${MODEL:-opencode-go/deepseek-v4.1-flash:low}" "$@"
