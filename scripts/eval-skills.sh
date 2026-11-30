#!/usr/bin/env bash
set -uo pipefail
cd "$(dirname "$0")/.."

pass=0
fail=0
ok()  { printf 'PASS  %s\n' "$1"; pass=$((pass + 1)); }
bad() { printf 'FAIL  %s\n' "$1"; fail=$((fail + 1)); }

python3 - <<'PY'
import json
import pathlib
import sys

data = json.load(open("evals/cases.json"))
failed = False
for case in data["cases"]:
    name = f"{case['command']}: {case['prompt'][:48]}"
    command = pathlib.Path(".opencode/commands") / f"{case['command']}.md"
    skill = pathlib.Path(case["skill"]) / "SKILL.md"
    problems = []
    if not command.is_file():
        problems.append(f"missing {command}")
    if case["skill"] != "-" and not skill.is_file():
        problems.append(f"missing {skill}")
    low = case["prompt"].lower()
    if not any(t.lower() in low for t in case["triggers"]):
        problems.append("no trigger in prompt")
    if problems:
        print(f"FAIL  {name} -> {', '.join(problems)}")
        failed = True
    else:
        print(f"PASS  {name}")
sys.exit(1 if failed else 0)
PY
status=$?
if [ "$status" -eq 0 ]; then
  ok "static trigger matrix"
else
  bad "static trigger matrix"
fi

printf '\n%d passed, %d failed\n' "$pass" "$fail"
[ "$fail" -eq 0 ]
