#!/usr/bin/env bash
set -uo pipefail
cd "$(dirname "$0")/.."

if ! command -v omp >/dev/null 2>&1; then
  echo "SKIP: omp not found; run this on a harness that can invoke the agent." >&2
  exit 0
fi

model="${MODEL:-opencode-go/deepseek-v4.1-flash:low}"
out="evals/results-live-$(date +%Y-%m-%d).md"

python3 - "$model" "$out" <<'PY'
import json
import pathlib
import re
import subprocess
import sys

model, out = sys.argv[1], sys.argv[2]
cases = json.load(open("evals/cases.json"))["cases"]
lines = [
    "# Live trigger eval",
    "",
    f"**Model:** `{model}`",
    "",
    "| # | Prompt | Expected | Chosen | Result |",
    "|---|---|---|---|---|",
]
passed = 0
for i, case in enumerate(cases, 1):
    prompt = (
        "You are routing one request. Reply with exactly one command name from this list, "
        "and nothing else: pipeline, setup, recover, discover, define, plan, build, verify, converge, learn, easyeda.\n\n"
        f"Request: {case['prompt']}"
    )
    proc = subprocess.run(
        ["omp", "--model", model, "-p", prompt],
        capture_output=True,
        text=True,
        timeout=120,
    )
    chosen = ""
    for token in re.findall(r"[a-z]+", proc.stdout.lower()):
        if token in {"pipeline", "setup", "recover", "discover", "define", "plan", "build", "verify", "converge", "learn", "easyeda"}:
            chosen = token
            break
    ok = chosen == case["command"]
    passed += 1 if ok else 0
    lines.append(f"| {i} | {case['prompt'][:60]} | `/{case['command']}` | `/{chosen or '?'}` | {'pass' if ok else 'fail'} |")
lines += ["", f"**Result:** {passed}/{len(cases)} matched.", ""]
pathlib.Path(out).write_text("\n".join(lines) + "\n")
print("\n".join(lines))
sys.exit(0 if passed == len(cases) else 1)
PY
