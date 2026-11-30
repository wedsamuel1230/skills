# Verification (traceability)

**Feature:** skills-kit
**Date:** 2026-11-30

"Done" is checkable here: every requirement maps to a ticket, a check and evidence. Under 80 lines.

## Traceability

| Req ID | Requirement | Ticket | Check / test | Evidence | Status |
|---|---|---|---|---|---|
| F1 | Stage names are Recover -> Discover -> Define -> Plan -> Build -> Verify -> Learn | 09 | `grep -E 'Recover\|Discover\|Define\|Plan\|Build\|Verify\|Learn' PIPELINE.md` | stage table and detail sections hit; 8+ lines | ok |
| F2 | Discovery and research artifacts exist and cite sources | 07 | `test -s discovery.md` + research note URLs | `DISCOVERY_OK`, `RESEARCH_OK`; 5 source URLs | ok |
| F3 | Risk, principles and verification artifacts exist | 08 | `test -s risks.md principles.md verification.md` | `principles.md OK`, `risks.md OK`, `verification.md OK` | ok |
| F4 | README states the count; MANIFEST lists 18 skills | 09 | `awk '/^\| `/{c++} /^Old stage names/{print c; exit}' MANIFEST.md` plus `grep '18 skills' README.md` | `manifest_skill_rows=18`; README names 18 and points to MANIFEST | ok |
| F5 | Bank stays valid after the redesign | 09 | `uv run memory-bank-management/scripts/validate_memory_bank.py .` | `✅ Memory bank is valid` | ok |
| F6 | Independent review of the redesign passes | 10 | fresh-context review report | review note | pending |

## Acceptance checklist
- [ ] Every requirement row has a check that could fail.
- [ ] Every status flip to done is backed by recorded command output.
- [ ] No row was deleted to make the table green.
- [ ] Full check suite ran once after the last edit.

## `features.json` example

Machine-readable form of the same rows; flip only `passes` after verification. Never delete or edit a check to make it pass.

```json
{
  "category": "pipeline",
  "description": "PIPELINE.md uses the new stage names",
  "check": "rg -n 'Recover|Discover|Define|Plan|Build|Verify|Learn' PIPELINE.md",
  "passes": false
}
```
