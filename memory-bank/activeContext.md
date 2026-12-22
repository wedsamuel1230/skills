# Active Context

## Agent Context

This repo is a portable snapshot of the core engineering skills plus a pipeline. It is not an application. Root skill folders are pinned upstream snapshots (17 bundled skills; `writing-plans` is optional); treat them as read-only outside `overrides/descriptions.json`-driven frontmatter descriptions. Plans, specs, tickets and TDD cards live under `memory-bank/plans/`. The stdlib installer targets omp, Claude Code, Codex, AntiGravity and project-local agents on Windows, macOS and Linux.

## Current Task

2026-12-22 mega-improvement **T01-T10 are complete**. T10 closed at `25a8f632ac3a956fc700ca063d3651b5c371be40` plus the final Learn commit: fresh plain-agent rating **85/100 (B)** recorded and applied (`rating-2026-12-22.md`, `RATING.md`, `RATING-EVIDENCE.md`, `README.md`, explainer page), and release zip `D:/Github/skills-2026-12-22.zip` built and integrity-verified (`unzip -t` OK, `zipfile.testzip` OK; sha256 recorded in `memory-bank/SESSION.md` and `verification.md`).

**Active validation `memory-bank/plans/2026-12-23-real-project-a-grade/` (kit) on Ledgerly (`D:/Github/skills-e2e-project-2026-12-23`) is integrated.** Ledgerly is complete at final commit `43c208c8f0e1a600855480df851127c756bf5d07` (baseline `4174309`): CSV export delivered end to end, 60 tests OK, 10 feature gates PASS, payload eval static 48/48 and outcome 7/7, bank validator 31/0, fresh-context review at `960cb5a` (F1-F7) remediated in `0595a50`, re-review at `17f6308` verdict `ready for kit closure`, N1 fixed in `49435a0`; evidence pack copied under `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/e2e/` with `ledgerly-summary.md`. Kit fixes from that validation are done (stale docs, behavioral/consistency checks in `scripts/verify.py`, `--target project --payload` wrapper-pollution fix in `install.py`, generated `verify-*` exclusion in `scripts/eval_skills.py`) and recorded in `evidence/kit-fixes-2026-12-23.md`. Runtime matrix (Windows PowerShell 5.1/pwsh 7/Git Bash, WSL Ubuntu) is recorded in `evidence/runtime-2026-12-23.md`. Live trigger eval completed: pinned `opencode-go/deepseek-v4.1-flash` (`omp/19.8.9`), 2026-12-23, smoke 1/1 passed (4.03s); full run `python scripts/eval_skills.py --live --model opencode-go/deepseek-v4.1-flash --trials 3` in a temp copy: **exit 0**, 68/68 cases ≥0.5, every case 3/3 (**204/204 trials**), all 17 skills avg **1.00**, 686.89s (03:29:43→03:41:10 +08:00), no errors/timeouts; results `evals/results-live-2026-12-23.md` (sha256 `6db28b4a6bf4d31deaf4c98e9639dda155fec334280cb13c68a4a30be5e13bdb`) + `evidence/live/{summary.md,results-live-2026-12-23.md}`. Task-level A/B and harness-level Ledgerly session remain parked (no lift claim). The kit integration commit is `feat: validate kit on real Ledgerly project and close E2E evidence` (local, no push). No new rating or Grade A is claimed; prior **85/100 (B)** remains the last recorded rating.

**Next step:** fresh kit re-review of `f57e8d5fee77099c9ccc52448760c86a2c819718` (F-01..F-07 fixes) against `evidence/kit-review-fresh.md`, then external fresh-context AI rating with raw report under `evidence/rater/` and only then the release zip / rating update. No Grade A or new score claimed.

## Pending (parked only)

- [x] T01-T05 and T07 Ledgerly validation, kit fixes, runtime matrix and evidence pack complete.
- [x] Fake-`omp` live-runner mechanics and Codex/AntiGravity checks recorded (Codex limits noted; AntiGravity CLI absent).
- [x] Full 68×3 live trigger eval completed on `opencode-go/deepseek-v4.1-flash` (`omp/19.8.9`): exit 0, 68/68 cases, 204/204 trials, 17 skills avg 1.00, 686.89s; results in `evals/results-live-2026-12-23.md` and `evidence/live/`.
- [ ] T08 fresh kit review of `e23a5f1a633fc2e6ae31fc731932cd0fd3765143` recorded findings F-01..F-07 in `evidence/kit-review-fresh.md`; fixes committed at `f57e8d5fee77099c9ccc52448760c86a2c819718` (`fix: address fresh kit review findings`). **Next step:** fresh kit re-review of `f57e8d5`, then external fresh-context AI rating with raw report under `evidence/rater/`; no Grade A or new score claimed yet.
- [ ] T08 rebuilt release zip including new plan/evidence/fixes with integrity + sha256 (deferred until after fresh kit re-review/external rating; existing `D:/Github/skills-2026-12-22.zip` unchanged).
- [ ] Live eval status: bounded 2026-12-23 trigger eval recorded (68/68 cases, 204/204 trials, single model `opencode-go/deepseek-v4.1-flash`); task-level A/B and live Codex/AntiGravity runtime remain parked; further paid evaluations need approval and a pinned model.
- [ ] Remote CI matrix run (ubuntu/macos/windows) and any private remote/push — parked; requires Wed's confirmation, no push performed.
- [ ] Task-level outcome A/B on Ledgerly copies — parked (no lift claim); harness-level Ledgerly skill-session test deferred.
- [ ] Live Codex/AntiGravity runtime verification — parked (Codex CLI present but temp-home skill load not observable and `exec` blocked 403; AntiGravity CLI absent).
- [ ] Live paid eval approval caveat: the bounded trigger eval was approved and run; any further paid evaluations need approval and a pinned model (`omp` 19.8.9 present).
- [ ] Real Bash 3.2 / Docker Linux container / macOS runtime — parked (daemon stopped, no runtime; static Bash-4 scan only; no runtime claim).

## Recovery Instructions

Read `PIPELINE.md`, then the active `memory-bank/plans/2026-12-23-real-project-a-grade/` plan, tickets, verification, risks and evidence (start with `evidence/kit-review-fresh.md` and `evidence/e2e/ledgerly-summary.md`), plus the prior `memory-bank/plans/2026-12-22-mega-improvement/` spec, tickets and verification, `RATING.md` and `memory-bank/SESSION.md`. Run `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py` to confirm the current baseline. Ledgerly is managed by its own tickets and is not edited from this repo. The fresh kit review at `e23a5f1` found F-01..F-07; fixes are applied on top pending re-review, then the external fresh rating and release zip; do not push a remote or claim Grade A / a new score without recorded output. Do not recreate the memory bank or re-copy the skills.

---
*Last Updated: 2026-12-23*
