# Risks (RAID-lite)

**Feature:** skills-kit
**Date:** 2026-11-30

Rule: a risk with no detection plan is an incident with no warning. Keep under 60 lines.

## Risks

| ID | Risk | Likelihood | Impact | Mitigation | Detection | Owner | Status |
|---|---|---|---|---|---|---|---|
| R1 | Phase rename strands older artifacts that use the old stage names | Med | Low | One-line mapping table in `PIPELINE.md` | rg for old names in owned docs | Wed | open |
| R2 | Prose-heavy bank grows; agents skip reading it | Med | Med | Hard line limits per artifact; always-on set stays four files | wc -l check on plan artifacts | Wed | open |
| R3 | "Done" claims without evidence slip in | Med | High | `verification.md` traceability; `Verified` field must name a command | validate pass + review | Wed | open |
| R4 | Unverified research quoted as fact | Med | Med | `research/` requires URL per claim; `[INFERENCE]` tag for guesses | review of research notes | Wed | open |
| R5 | Duplicate memory banks confuse recovery | Low | High | One repo one bank; `find . -path ./memory-bank-management -prune -o -name memory-bank -type d -print \| wc -l` = 1 | init script check | Wed | open |

## Assumptions

- The repo keeps a Markdown-first bank; no database or service.
- Wed remains the single decision-maker for scope and publication.

## Issues (active)

- None recorded yet.

## Dependencies

- `research` skill availability for Discover-stage desk research.
- `memory-bank-management` scripts for validation at the Recover and Learn gates.
