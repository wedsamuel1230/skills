# Active Context

## Agent Context
- Portable 17-skill pipeline kit (16 Matt + `memory-bank-management`); 8 model-invocable, 9 manual-only (`disable-model-invocation: true`).

## Current Task
- **Rating:** current recorded **83.0/100 (B)** at AB `ca02cf9209097beda0d08ddb42d4dd7b6764f48a` (rater-11, 2026-12-23; raw `evidence/rater/raw-report-2026-12-23-final-verdict-6.md`, 24,419 B sha `209049c5...`; no P0; criteria/gaps/historical: `RATING.md`, `RATING-EVIDENCE.md`, `docs/rating-history.md`).
- **Plan:** `memory-bank/plans/2026-12-23-real-project-a-grade/`; convergence `Status: converged`; next external rating follows final frozen commit.
- **Evidence:** provenance 17/17 commits/trees online; 16/17 upstream-identical bodies; `memory-bank-management` local fork; GLM-5.4 real-menu 32/32 cases/**95/96 trials**, one false-positive; `implement-spec` temp-only PASS, not production (44 tests/46-46; 38 files/678,598 B); skill-following #1 null 0/3 vs 0/3 (`skill-following-ab-2026-12-23.md`), #2 caveat ~33 pp (`skill-following-ab-2-2026-12-23.md`); archive metadata only in sidecar `D:/Github/skills-2026-12-23.zip.sha256`.

## Pending
- [ ] Remote CI/push — needs Wed confirmation.
- [ ] macOS; Codex/AntiGravity runtime — parked (Bash 3.2.57/Docker proofs recorded).
- [ ] Manual Ledgerly UI/spreadsheet checks — parked (`Manual: not performed`).
- [ ] Further paid evals/new external rating — approval + pinned model required.

## Recovery Instructions
- Read `RULES.md` -> this file -> `SESSION-INDEX.md` -> latest `SESSION.md` entry -> plan/verification/risks/tickets/convergence; evidence `evidence/{kit-review-fresh,zip,docs-trim}-2026-12-23.md`, `RATING.md`/`RATING-EVIDENCE.md`; history `docs/{rating-history,evidence-history}.md`.
- Run `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py`; counts from output; no push/A claim.

---
*Last Updated: 2026-12-23*
