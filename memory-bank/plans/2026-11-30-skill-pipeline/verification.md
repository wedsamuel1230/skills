# Verification (traceability)

**Feature:** skills-kit
**Date:** 2026-11-30

"Done" is checkable here: every requirement maps to a ticket, a check and evidence. Under 80 lines.

## Traceability

| Req ID | Requirement | Ticket | Check / test | Evidence | Status |
|---|---|---|---|---|---|
| F1 | Stage names are Recover -> Discover -> Define -> Plan -> Build -> Verify -> Learn | 09 | `grep -Eq 'Recover.*Discover.*Define.*Plan.*Build.*Verify.*Learn' PIPELINE.md` | match; exit 0 | ok |
| F2 | Discovery and research artifacts exist and cite sources | 07 | `test -s memory-bank/plans/2026-11-30-skill-pipeline/discovery.md` and `test -s .../research/agent-viability-2026-11-30.md` | both exit 0; 5 source URLs | ok |
| F3 | Risk, principles and verification artifacts exist | 08 | `test -s .../principles.md .../risks.md .../verification.md` | all exit 0 | ok |
| F4 | README states the count; MANIFEST lists 22 skills (18 original + 4 EasyEDA skills added 2026-12-26) | 09 | `awk '/^\| `/{c++} /^Old stage names/{print c; exit}' MANIFEST.md` plus `grep '22 skills' README.md` | `manifest_skill_rows=22`; README names 22 and points to MANIFEST | ok |
| F5 | Bank stays valid after the redesign | 09 | `uv run memory-bank-management/scripts/validate_memory_bank.py .` | `✅ Memory bank is valid` | ok |
| F6 | Independent review of the redesign passes | 10 | fresh-context review report | reviewer confirmed B1-B3/M1-M9 fixed after the template-gate fix | ok |
| F7 | Live artifacts have no template headers | 11 | `! grep -E '^\*\*Feature:\*\* <name>|^\*\*Date:\*\* YYYY-MM-DD'` on live artifacts | no match; exit 0 | ok |
| F8 | Acceptance checklist has no unchecked item | 11 | `! grep '^- \[ \]' verification.md` | no match; exit 0 | ok |
| F9 | Convergence report says converged | 11 | `grep '^\*\*Status:\*\* converged' convergence.md` | match; exit 0 | ok |
| F10 | Static trigger matrix passes | 11 | `./scripts/eval-skills.sh` | all cases pass | ok |
| F11 | Discovery and verification are substantive | 11 | section + word-count check | discovery > 80 words; traceability table present | ok |
| F12 | Behavioural trigger eval recorded 10/10 | 11 | `grep '10/10 matched' evals/results-2026-11-30.md` | 10/10 judge match | ok |

## Acceptance checklist
- [x] Every requirement row has a check that could fail.
- [x] Every status flip to done is backed by recorded command output.
- [x] No row was deleted to make the table green.
- [x] Full check suite ran once after the last edit.

## `features.json` example

Machine-readable form of the same rows; flip only `passes` after verification. Never delete or edit a check to make it pass.

```json
{
  "feature": "skills-kit",
  "updated": "2026-11-30",
  "items": [
    {
      "id": "F1",
      "description": "PIPELINE.md uses the new stage names",
      "check": "grep -Eq 'Recover.*Discover.*Define.*Plan.*Build.*Verify.*Learn' PIPELINE.md",
      "passes": true
    }
  ]
}
```
