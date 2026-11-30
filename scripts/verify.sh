#!/usr/bin/env bash
set -uo pipefail
cd "$(dirname "$0")/.."

pass=0
fail=0
ok()  { printf 'PASS  %s\n' "$1"; pass=$((pass + 1)); }
bad() { printf 'FAIL  %s\n' "$1"; fail=$((fail + 1)); }

# 1. Skill snapshot
count=$(find . -maxdepth 2 -name SKILL.md -not -path './.git/*' | wc -l | tr -d ' ')
[ "$count" = "18" ] && ok "18 SKILL.md files" || bad "expected 18 SKILL.md files, got $count"

# 2. Installer
if bash -n install.sh; then ok "install.sh syntax"; else bad "install.sh syntax"; fi
names=$(./install.sh --target omp --dry-run | tail -n +2 | wc -l | tr -d ' ')
[ "$names" = "18" ] && ok "install.sh lists 18 skills" || bad "install.sh lists $names skills"

# 3. Manifest
rows=$(awk '/^\| `/{c++} /^Old stage names/{print c; exit}' MANIFEST.md)
[ "$rows" = "18" ] && ok "MANIFEST has 18 skill rows" || bad "MANIFEST has $rows skill rows"

# 4. Memory bank
if uv run memory-bank-management/scripts/validate_memory_bank.py . >/tmp/mb-validate.log 2>&1; then
  ok "memory bank validates"
else
  bad "memory bank validation"
fi

# 5. Required artifacts
required=(
  PIPELINE.md README.md AGENTS.md RATING.md RATING-EVIDENCE.md NOTICE.md LICENSE
  memory-bank/plans/2026-11-30-skill-pipeline/discovery.md
  memory-bank/plans/2026-11-30-skill-pipeline/principles.md
  memory-bank/plans/2026-11-30-skill-pipeline/risks.md
  memory-bank/plans/2026-11-30-skill-pipeline/verification.md
  memory-bank/plans/2026-11-30-skill-pipeline/features.json
  memory-bank/plans/2026-11-30-skill-pipeline/research/agent-viability-2026-11-30.md
  memory-bank/plans/2026-11-30-skill-pipeline/research/grade-a-2026-11-30.md
  memory-bank/plans/2026-11-30-skill-pipeline/research/open-source-comparison-2026-11-30.md
  pages/skills-pipeline.html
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
urls=$(grep -oE 'https?://' memory-bank/plans/2026-11-30-skill-pipeline/research/*.md | wc -l | tr -d ' ')
[ "$urls" -ge "20" ] && ok "research URLs: $urls" || bad "research URLs: $urls (need 20)"

# 9. Commands
commands=(pipeline recover discover define plan build verify converge learn)
for c in "${commands[@]}"; do
  [ -s ".opencode/commands/$c.md" ] && ok "/$c command" || bad "missing /$c command"
done

# 10. README count and comparison
grep -q '18 skills' README.md && ok "README names 18 skills" || bad "README does not name 18 skills"
grep -q 'open-source-comparison' README.md 2>/dev/null && ok "README links comparison" || bad "README does not link comparison"

# 11. ADRs
[ -s docs/adr/0001-seven-stage-pipeline.md ] && ok "ADR 0001" || bad "ADR 0001"
[ -s docs/adr/0002-plan-artifact-set.md ] && ok "ADR 0002" || bad "ADR 0002"
[ -s docs/adr/0003-evidence-and-fitness-checks.md ] && ok "ADR 0003" || bad "ADR 0003"

printf '\n%d passed, %d failed\n' "$pass" "$fail"
[ "$fail" -eq 0 ]
