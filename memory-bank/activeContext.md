# Active Context

## Agent Context

This repo is a portable snapshot of the core engineering skills plus a pipeline. It is not an application. Root skill folders are pinned upstream snapshots (17 bundled skills; `writing-plans` is optional); treat them as read-only outside `overrides/descriptions.json`-driven frontmatter descriptions. Plans, specs, tickets and TDD cards live under `memory-bank/plans/`. The stdlib installer targets omp, Claude Code, Codex, AntiGravity and project-local agents on Windows, macOS and Linux.

## Current Task

2026-12-22 mega-improvement **T01-T10 are complete**. T10 closed at `25a8f632ac3a956fc700ca063d3651b5c371be40` plus the final Learn commit: fresh plain-agent rating **85/100 (B)** recorded and applied (`rating-2026-12-22.md`, `RATING.md`, `RATING-EVIDENCE.md`, `README.md`, explainer page), and release zip `D:/Github/skills-2026-12-22.zip` built and integrity-verified (`unzip -t` OK, `zipfile.testzip` OK; sha256 recorded in `memory-bank/SESSION.md` and `verification.md`). `python scripts/verify.py` is green, `verify_feature.py` 11/11 PASS, evals static 66/66 and outcome 7/0/0, sync check OK, bank validates 42/0.

## Pending (parked only)

- [x] T01-T09 build and fresh-context review (F1-F7 closed at `8085842`).
- [x] T10 closure artifacts (convergence, verification, features F1-F11, SESSION/logs).
- [x] Fresh plain-agent rating 85/100 (B) applied to RATING/evidence/README/page.
- [x] Release zip `D:/Github/skills-2026-12-22.zip` built with integrity + sha256 evidence.
- [ ] Remote CI matrix run (ubuntu/macos/windows) and any private remote/push — parked; requires Wed's confirmation, no push performed.
- [ ] Live paid 3-trial trigger eval (`--live`) and task-level outcome A/B — parked (`omp` absent locally).
- [ ] Live Codex/AntiGravity runtime verification — parked.

## Recovery Instructions

Read `PIPELINE.md`, then `memory-bank/plans/2026-12-22-mega-improvement/spec.md`, `tickets.md` and `verification.md`, plus `RATING.md` and `memory-bank/SESSION.md`. Run `python scripts/verify.py` to confirm the green baseline. All T01-T10 work is complete; only the parked items above remain. Do not recreate the memory bank or re-copy the skills; do not push a remote or run paid live evals without Wed's confirmation.

---
*Last Updated: 2026-12-23*
