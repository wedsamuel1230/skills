#!/usr/bin/env bash
set -uo pipefail
cd "$(dirname "$0")/.."

cases=$(python3 -c 'import json; print(len(json.load(open("evals/cases.json"))["cases"]))')

if python3 - <<'PY'
import json
import pathlib
import sys

data = json.load(open("evals/cases.json"))
failed = False
for case in data["cases"]:
    name = f"{case['command']}: {case['prompt'][:48]}"
    command = pathlib.Path(".opencode/commands") / f"{case['command']}.md"
    skill_paths = [
        pathlib.Path(case["skill"]) / "SKILL.md",
        pathlib.Path(".agents/skills") / case["skill"] / "SKILL.md",
        pathlib.Path.home() / ".omp/agent/skills" / case["skill"] / "SKILL.md",
    ]
    problems = []
    if not command.is_file():
        problems.append(f"missing {command}")
    if case["skill"] != "-" and not any(p.is_file() for p in skill_paths):
        problems.append(f"missing skill {case['skill']}")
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
then
  printf '\n%d/%d cases passed\n' "$cases" "$cases"
  exit 0
else
  printf '\n%d cases checked, at least one failed\n' "$cases"
  exit 1
fi
