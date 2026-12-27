#!/usr/bin/env bash
set -uo pipefail
cd "$(dirname "$0")/.."

pass=0
fail=0
ok()  { printf 'PASS  %s\n' "$1"; pass=$((pass + 1)); }
bad() { printf 'FAIL  %s\n' "$1"; fail=$((fail + 1)); }

# 1. Skill snapshot
skills_count=$(find . -maxdepth 2 -name SKILL.md -not -path './.git/*' | wc -l | tr -d ' ')
command_count=$(find .opencode/commands -maxdepth 1 -name '*.md' | wc -l | tr -d ' ')
[ "$skills_count" -ge "1" ] && ok "$skills_count SKILL.md files" || bad "no SKILL.md files"

# 2. Installer
if bash -n install.sh; then ok "install.sh syntax"; else bad "install.sh syntax"; fi
if python3 -m py_compile scripts/sync-skills.py scripts/render-command-skill.py; then ok "sync and command scripts compile"; else bad "sync and command scripts compile"; fi
names=$(./install.sh --target omp --dry-run | tail -n +2 | wc -l | tr -d ' ')
[ "$names" = "$skills_count" ] && ok "install.sh lists $skills_count skills" || bad "install.sh lists $names skills, snapshot has $skills_count"

tmp_home=$(mktemp -d)
if HOME="$tmp_home" ./install.sh --target omp --commands "$tmp_home/commands" >/dev/null 2>&1 \
  && [ "$(find "$tmp_home/.omp/agent/skills" -maxdepth 2 -name SKILL.md | wc -l | tr -d ' ')" = "$skills_count" ] \
  && [ "$(find "$tmp_home/commands" -maxdepth 1 -name '*.md' | wc -l | tr -d ' ')" = "$command_count" ]; then
  ok "temp-HOME install with $command_count commands"
else
  bad "temp-HOME install with commands"
fi
rm -rf "$tmp_home"

# 3. Manifest
rows=$(awk '/^\| `/{c++} /^Old stage names/{print c; exit}' MANIFEST.md)
[ "$rows" = "$skills_count" ] && ok "MANIFEST has $skills_count skill rows" || bad "MANIFEST has $rows skill rows, snapshot has $skills_count"

# 4. Memory bank
if uv run memory-bank-management/scripts/validate_memory_bank.py . >/tmp/mb-validate.log 2>&1; then
  ok "memory bank validates"
else
  bad "memory bank validation"
fi

# 5. Required artifacts
required=(
  PIPELINE.md README.md AGENTS.md NOTICE.md LICENSE
  memory-bank/plans/2026-11-30-skill-pipeline/discovery.md
  memory-bank/plans/2026-11-30-skill-pipeline/principles.md
  memory-bank/plans/2026-11-30-skill-pipeline/risks.md
  memory-bank/plans/2026-11-30-skill-pipeline/verification.md
  memory-bank/plans/2026-11-30-skill-pipeline/convergence.md
  memory-bank/plans/2026-11-30-skill-pipeline/features.json
  memory-bank/plans/2026-11-30-skill-pipeline/research/agent-viability-2026-11-30.md
  memory-bank/plans/2026-11-30-skill-pipeline/research/grade-a-2026-11-30.md
  memory-bank/plans/2026-11-30-skill-pipeline/research/open-source-comparison-2026-11-30.md
  evals/results-2026-11-30.md
  evals/results-live-2026-11-30.md
  pages/skills-pipeline.html
  sources.json
  scripts/sync-skills.py
  .github/workflows/sync-skills.yml
)
for f in "${required[@]}"; do
  [ -s "$f" ] && ok "$f" || bad "missing or empty $f"
done

# 6. Stage names
if grep -qE 'Recover.*Discover.*Define.*Plan.*Build.*Verify.*Learn' PIPELINE.md; then
  ok "PIPELINE stage names"
else
  bad "PIPELINE stage names"
fi

# 7. Skill description budget (context economy)
budget=$(python3 - <<'PY'
import pathlib
total = 0
for p in sorted(pathlib.Path('.').glob('*/SKILL.md')):
    text = p.read_text()
    fm = text.split('---', 2)[1] if text.startswith('---') else text[:1000]
    lines = fm.splitlines()
    out = []
    grab = False
    for line in lines:
        if line.startswith('description:'):
            grab = True
            out.append(line)
            continue
        if grab:
            if line and not line.startswith((' ', '\t', '-')) and ':' in line:
                break
            out.append(line)
    total += len('\n'.join(out))
print(total)
PY
)
[ "$budget" -le "5000" ] && ok "skill descriptions ${budget}/5000 chars" || bad "skill descriptions ${budget}/5000 chars"

# 8. Research citations
urls=$(grep -ohE 'https?://[^ )|]+' memory-bank/plans/2026-11-30-skill-pipeline/research/*.md | sort -u | wc -l | tr -d ' ')
[ "$urls" -ge "15" ] && ok "unique research URLs: $urls" || bad "unique research URLs: $urls (need 15)"

# 9. Templates and commands
templates=(discovery.md spec.md tickets.md plan.md principles.md risks.md verification.md convergence.md features.json tdd.md AGENTS.md)
for t in "${templates[@]}"; do
  [ -s "templates/$t" ] && ok "template $t" || bad "missing template $t"
done
commands=(pipeline setup recover discover define plan build verify converge learn easyeda)
for c in "${commands[@]}"; do
  [ -s ".opencode/commands/$c.md" ] && ok "/$c command" || bad "missing /$c command"
done
if ./scripts/eval-skills.sh >/dev/null 2>&1; then ok "static trigger matrix"; else bad "static trigger matrix"; fi
if ./evals/eval-pcb-numbers.sh >/dev/null 2>&1; then ok "pcb numbers and placement eval"; else bad "pcb numbers and placement eval"; fi
if python3 -m unittest discover -s evals/pcb_v5 -p 'test_*.py' >/dev/null 2>&1; then ok "v5 offline verifier/defect suite"; else bad "v5 offline verifier/defect suite"; fi

# Consumer path: payload bank, local skills, eval and a sample feature gate
payload_dir=$(mktemp -d)
payload_home=$(mktemp -d)
if HOME="$payload_home" ./install.sh --target omp --payload "$payload_dir/repo" >/dev/null 2>&1 \
  && [ -s "$payload_dir/repo/README.md" ] \
  && [ -s "$payload_dir/repo/LICENSE" ] \
  && [ -s "$payload_dir/repo/NOTICE.md" ] \
  && [ -e "$payload_dir/repo/memory-bank/plans/.gitkeep" ] \
  && [ "$(find "$payload_dir/repo/.agents/skills" -maxdepth 2 -name SKILL.md | wc -l | tr -d ' ')" = "$skills_count" ] \
  && (cd "$payload_dir/repo" && uv run .agents/skills/memory-bank-management/scripts/validate_memory_bank.py . >/dev/null 2>&1) \
  && (cd "$payload_dir/repo" && ./scripts/eval-skills.sh >/dev/null 2>&1) \
  && (cd "$payload_dir/repo" && mkdir -p memory-bank/plans/demo && printf '{"items":[{"id":"D1","description":"demo","check":"test -f PIPELINE.md","passes":true}]}' > memory-bank/plans/demo/features.json && ./scripts/verify-feature.sh memory-bank/plans/demo >/dev/null 2>&1); then
  ok "consumer payload: bank, eval and feature gate"
else
  bad "consumer payload"
fi

populated="$payload_dir/populated"
mkdir -p "$populated"
printf 'CUSTOM README\n' > "$populated/README.md"
printf 'CUSTOM LICENSE\n' > "$populated/LICENSE"
if HOME="$payload_home" ./install.sh --target omp --payload "$populated" >/dev/null 2>&1 \
  && grep -q 'CUSTOM README' "$populated/README.md" \
  && grep -q 'CUSTOM LICENSE' "$populated/LICENSE" \
  && [ -s "$populated/PIPELINE.md" ]; then
  ok "payload preserves existing files"
else
  bad "payload overwrote existing files"
fi
rm -rf "$payload_dir" "$payload_home"

# 10. README count and comparison
grep -q "$skills_count skills" README.md && ok "README names $skills_count skills" || bad "README does not name $skills_count skills"
grep -q 'open-source-comparison' README.md 2>/dev/null && ok "README links comparison" || bad "README does not link comparison"

# 10b. Command targets and upstream source map
tmp_agents=$(mktemp -d)
if HOME="$tmp_agents" ./install.sh --target omp >/dev/null 2>&1 \
  && [ "$(find "$tmp_agents/.omp/agent/commands" -maxdepth 1 -name '*.md' | wc -l | tr -d ' ')" = "$command_count" ]; then
  ok "omp command install"
else
  bad "omp command install"
fi
if HOME="$tmp_agents" ./install.sh --target codex >/dev/null 2>&1 \
  && [ "$(find "$tmp_agents/.codex/skills" -maxdepth 2 -name SKILL.md | wc -l | tr -d ' ')" = "$((skills_count + command_count))" ]; then
  ok "codex skill and command install"
else
  bad "codex skill and command install"
fi
if HOME="$tmp_agents" ./install.sh --target antigravity >/dev/null 2>&1 \
  && [ "$(find "$tmp_agents/.gemini/antigravity/skills" -maxdepth 2 -name SKILL.md | wc -l | tr -d ' ')" = "$((skills_count + command_count))" ]; then
  ok "antigravity skill and command install"
else
  bad "antigravity skill and command install"
fi
rm -rf "$tmp_agents"

if python3 - <<'PY'
import json
import pathlib
import sys

skills = {path.parent.name for path in pathlib.Path(".").glob("*/SKILL.md")}
sources = json.load(open("sources.json"))
mapped = {name for source in sources["sources"] for name in source["skills"]}
missing = skills - mapped
extra = mapped - skills
if missing or extra:
    print(f"missing={sorted(missing)} extra={sorted(extra)}")
    sys.exit(1)
PY
then ok "sources.json covers $skills_count skills"; else bad "sources.json coverage"; fi

# 11. ADRs
[ -s docs/adr/0001-seven-stage-pipeline.md ] && ok "ADR 0001" || bad "ADR 0001"
[ -s docs/adr/0002-plan-artifact-set.md ] && ok "ADR 0002" || bad "ADR 0002"
[ -s docs/adr/0003-evidence-and-fitness-checks.md ] && ok "ADR 0003" || bad "ADR 0003"
[ -s .claude-plugin/plugin.json ] && ok "Claude plugin manifest" || bad "Claude plugin manifest"

# 12. Executable feature gates
if python3 - <<'PY'
import json
import subprocess
import sys

path = "memory-bank/plans/2026-11-30-skill-pipeline/features.json"
data = json.load(open(path))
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
then
  ok "features.json gates"
else
  bad "features.json gates"
fi

printf '\n%d passed, %d failed\n' "$pass" "$fail"
[ "$fail" -eq 0 ]
