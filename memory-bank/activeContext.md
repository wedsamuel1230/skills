# Active Context

## Agent Context

This repo is a portable snapshot of the core engineering skills plus a pipeline. It is not an application. Root skill folders are pinned upstream snapshots (17 bundled skills; `writing-plans` is optional); treat them as read-only outside `overrides/descriptions.json`-driven frontmatter descriptions. Plans, specs, tickets and TDD cards live under `memory-bank/plans/`. The stdlib installer targets omp, Claude Code, Codex, AntiGravity and project-local agents on Windows, macOS and Linux.

## Current Task

2026-12-22 mega-improvement T01-T09 are complete at commit `8085842`; fresh-context review F1-F7 are closed. T10 closure docs, verification/convergence evidence, `features.json` F1-F11 flips and SESSION/log updates are committed. `python scripts/verify.py` runs green (249 passed, 0 failed), `verify_feature.py` 11/11 PASS, evals static 66/66 and outcome 7/0/0, sync check OK, bank validates 41/0.

## Pending

- [x] Fresh-context review of F1-F7 and verdict at `8085842`.
- [x] Rewrite `verification.md` R1-R11/edge cases and write `convergence.md` with `Status: converged`.
- [x] Flip `features.json` F1-F11 after passing checks; run full verify and feature gates green.
- [x] Update `tickets.md`, `SESSION.md`, `memory-bank/logs/2026-12-22.md` and this file.
- [ ] Next (Learn stage): collect a fresh plain-agent rating of the 2026-12-22 tree and update `RATING.md`/page only if a new score is earned.
- [ ] Next (Learn stage): rebuild the release zip in the parent directory and record `unzip -t` integrity evidence.
- [ ] Live paid 3-trial trigger eval (`--live`) and live Codex/AntiGravity runtime checks remain parked (owner Wed).
- [ ] Remote CI matrix run and any private remote/push require Wed's confirmation; static CI checks only so far.

## Recovery Instructions

Read `PIPELINE.md`, then `memory-bank/plans/2026-12-22-mega-improvement/spec.md`, `tickets.md` and `verification.md`. Run `python scripts/verify.py` to confirm the green baseline (249 passed, 0 failed). Continue with the first unchecked Pending item above: fresh plain-agent rating and rebuilt release zip + `unzip -t`. Do not recreate the memory bank or re-copy the skills; do not push a remote without Wed's confirmation.

---
*Last Updated: 2026-12-22*
