# ADR 0003: Evidence and fitness checks

**Status:** Accepted (2026-11-30)

## Context

The memory-bank format requires a `Verified` field, but a validator accepts an entry without one. A rating pass found the live bank had placeholders, no log and no commit link. Manual ceremony was the weakest dimension in both contexts.

## Decision

- Every SESSION entry names a command and result, or `Manual: <check>`, or `none`. When the work is committed, it also names the commit SHA.
- `scripts/verify.sh` is the single computational sensor. It checks the skill count, installer, manifest, memory-bank validation, required artifacts, stage names, skill-description budget, research citations and ADRs.
- CI runs the same script on push and pull request.
- `features.json` carries `passes` flags; flip a flag only with recorded evidence.
- Durable decisions are ADRs in `docs/adr/`, stored in version control, with superseded links.
- The always-on skill description budget is 5,000 characters; the body loads only when triggered. (Budget note: raised to 7,000 characters with the local wed-mode pack; see ADR 0010.)

## Consequences

- A red check blocks "done" without judgment.
- One command replaces a checklist that people forget.
- The script must stay fast and deterministic; inferential review remains a separate step.
- A check that nobody runs is a false sensor; CI and the pre-commit path must call it.

## Links

- `scripts/verify.sh`
- `.github/workflows/verify.yml`
- `memory-bank/plans/2026-11-30-skill-pipeline/verification.md`
- Fowler harness engineering: <https://martinfowler.com/articles/harness-engineering.html>
- GDS ADRs: <https://gds-way.digital.cabinet-office.gov.uk/standards/architecture-decisions.html>
