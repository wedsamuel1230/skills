# Active Context

## Agent Context
- Portable 17-skill pipeline kit (16 Matt + `memory-bank-management`); 8 model-invocable, 9 manual-only (`disable-model-invocation: true`).

## Current Task
- **Rating:** external **86.0/100 (B)** at frozen W `8b0644e4c36b2bbd1e4df3b60e2322a7278adbc4` (rater-9, 2026-12-23; raw `evidence/rater/raw-report-2026-12-23-final-verdict-4.md`, 25,711 B sha `d1f5da11...`; no P0). W is rated tree; 88.5/B at T historical; next rating follows final commit; no A/S claim.
- **Tasks:** post-W fixes: installer first-write guard refuses filesystem roots and configured/actual OS home dirs (`HOME`/`USERPROFILE`/`Path.home`) before writing while allowing legitimate subdirs; stale context/plan counts removed; `uv run`/`templates.obsidian` divergence note; context-economy trim (`evidence/docs-trim-2026-12-23.md`); R12-02/R12-03 wording/archive cleanup; validation plan `memory-bank/plans/2026-12-23-real-project-a-grade/`.
- **Evidence:** 17/17 commits/trees verified online; 16/17 upstream-identical bodies; `memory-bank-management` intentional local fork; glm-5.4 95/96 trials (one false-positive); implement-spec 678,598 B artifacts on temp clone only (44 tests/46-46 contract, not production); skill-following `skill-following-ab-2026-12-23.md` null, `skill-following-ab-2-2026-12-23.md` caveat 33 pp (no general lift claim); archive sidecar external.

## Pending
- [ ] Remote CI/push — needs Wed confirmation.
- [ ] macOS; Codex/AntiGravity runtime — parked (Bash 3.2.57/Docker proofs recorded).
- [ ] Manual Ledgerly UI/spreadsheet checks — parked (`Manual: not performed`).
- [ ] Further paid evals/new rating — require approval + pinned model.

## Recovery Instructions
- Read `RULES.md` -> this file -> `SESSION-INDEX.md` -> latest `SESSION.md` entry -> plan/verification/risks/tickets; evidence `evidence/{kit-review-fresh,zip,docs-trim}-2026-12-23.md`; `RATING.md`/`RATING-EVIDENCE.md`; history `docs/{rating-history,evidence-history}.md`.
- Run `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py`; counts from output; no push/A claim.

---
*Last Updated: 2026-12-23*
