# Active Context

## Agent Context
- Portable 17-skill pipeline kit (16 Matt + `memory-bank-management`); 8 model-invocable, 9 manual-only (`disable-model-invocation: true`).

## Current Task
- **Rating:** recorded external fresh-context **87.5/100 (B)** at Z `7e3bfa3824eed326d0a90701a65810a46822e161` (rater-10, 2026-12-23; raw `evidence/rater/raw-report-2026-12-23-final-verdict-5.md`, 33,258 B sha `43875817...`, `final-verdict-5`; confidence 0.82; no P0; no A/S claim). Z is rated tree; historical 86.0/B at W and earlier ratings; next external rating follows final commit.
- **Tasks:** record rater-10 verdict; add historical aggregate-only note `evals/results-live-2026-12-23.NOTE.md`; raw reports, historical results file, review appends and Ledgerly untouched; plan `memory-bank/plans/2026-12-23-real-project-a-grade/`.
- **Evidence:** 17/17 commits/trees online; 16/17 upstream-identical bodies; intentional local fork; glm-5.4 95/96 (one false-positive); implement-spec 678,598 B temp-only (44 tests/46-46, not production); `skill-following-ab-2026-12-23.md` null 0/3 vs 0/3; `skill-following-ab-2-2026-12-23.md` caveat 33 pp (no general lift); archive sidecar `D:/Github/skills-2026-12-23.zip.sha256`.

## Pending
- [ ] Remote CI/push — needs Wed confirmation.
- [ ] macOS; Codex/AntiGravity runtime — parked (Bash 3.2.57/Docker proofs recorded).
- [ ] Manual Ledgerly UI/spreadsheet checks — parked (`Manual: not performed`).
- [ ] Further paid evals/new external rating — approval + pinned model required.

## Recovery Instructions
- Read `RULES.md` -> this file -> `SESSION-INDEX.md` -> latest `SESSION.md` entry -> plan/verification/risks/tickets; evidence `evidence/{kit-review-fresh,zip,docs-trim}-2026-12-23.md`, `evals/results-live-2026-12-23.NOTE.md`; `RATING.md`/`RATING-EVIDENCE.md`; history `docs/{rating-history,evidence-history}.md`.
- Run `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py`; counts from output; no push/A claim.

---
*Last Updated: 2026-12-23*
