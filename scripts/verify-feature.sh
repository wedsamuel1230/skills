#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."

feature="${1:-}"
if [ -z "$feature" ]; then
  feature=$(find memory-bank/plans -mindepth 1 -maxdepth 1 -type d 2>/dev/null | sort | tail -1)
fi

if [ -z "$feature" ] || [ ! -d "$feature" ]; then
  echo "usage: $0 memory-bank/plans/<feature>" >&2
  exit 2
fi
if [ ! -s "$feature/features.json" ]; then
  echo "missing $feature/features.json" >&2
  exit 2
fi

python3 - "$feature" <<'PY'
import json
import pathlib
import subprocess
import sys

feature = pathlib.Path(sys.argv[1])
data = json.load(open(feature / "features.json"))
failed = False
for item in data["items"]:
    result = subprocess.run(item["check"], shell=True, capture_output=True, text=True)
    if item["passes"]:
        if result.returncode != 0:
            print(f"FAIL  {item['id']} {item['description']}")
            failed = True
        else:
            print(f"PASS  {item['id']} {item['description']}")
    else:
        print(f"FAIL  {item['id']} pending (fail-closed)")
        failed = True
sys.exit(1 if failed else 0)
PY
