# Live trigger eval bundle (2026-12-23)

> **Historical snapshot (2026-12-23):** this bundle records the bounded 68-case synthetic-menu live trigger eval run at that time. Current kit state (external fresh-context verdict **87.0/B** at frozen snapshot M `45fe1bc`; historical 85.5/B at commit K `ecff964`, 88.0/B at `eb5e88c`, 86.5/B at `4253dd7`, 84.0/B at `f95dfe4`, plain-agent 85/B at `25a8f63`; official raw-answer-backed rerun 203/204 trials, raw JSONL preserved, original aggregate-only artifact historical; authoritative real-menu run 8 model-invocable skills, **32/32 cases ≥0.5, 96/96 trials**, 36 manual-only cases skipped; second-model full real-menu copilot/gpt-4o-mini 32 cases ×3=96 trials, 27/32 cases ≥0.5, 69/96 trials passed, 27 provider HTTP 400 prompt-token-limit failures, all 69 completed correct, 36 manual-only skipped — provider-limited lower bound; provenance partial independent 16/17 online verified, hook private blocked; harness session 286/294 parsed `<skills>` entries and 362/370 listing-section `- ` bullets excluding 3 preamble bullets, total 365/373; manifest final sha256 `bdb2714ff05217f6b7c085598d661bbe91acec910b9d4850e0d7d225f3da35a9`, A/B null lift, Bash 3.2.57 and Docker Linux proofs, SESSION archive, final archive architecture final post-round-6 frozen commit + sidecar; review chain in `evidence/kit-review-fresh.md`) is in `memory-bank/activeContext.md`, `RATING.md`, `memory-bank/archive/sessions-2026.md` and current `evidence/` files (`bash32-2026-12-23.md`, `docker-2026-12-23.md`, `provenance-2026-12-23.md`, `live/{real-menu-2026-12-23.md,real-menu-copilot-2026-12-23.md,results-live-2026-12-23-realmodel.md,results-live-2026-12-23-realmodel-copilot.md,harness-2026-12-23.md,ab-2026-12-23.md,raw-live-2026-12-23.md,raw-live-realmodel-copilot-2026-12-23.jsonl.gz}`, `live/results-live-copilot-gpt-4o-mini-2026-12-23.md`, `rater/raw-report-2026-12-23-final-verdict.md`).

Full bounded live trigger eval completed by the `live-probe` worker in a temp copy of the kit working tree; raw results copied unedited from `evals/results-live-2026-12-23.md` into this folder (`results-live-2026-12-23.md`).

- **Command:** `python scripts/eval_skills.py --live --model opencode-go/deepseek-v4.1-flash --trials 3`
- **Working copy:** temp copy including current `scripts/` and `overrides/` (no descriptions or held-out cases tuned)
- **Harness:** `omp/19.8.9` at `C:\Users\samue\.local\bin\omp.EXE`
- **Model:** `opencode-go/deepseek-v4.1-flash`
- **Date:** 2026-12-23; start `2026-12-23T03:29:43+08:00` (`2026-12-22T19:29:43Z`), end `2026-12-23T03:41:10+08:00` (`2026-12-22T19:41:10Z`), elapsed `686.89s` (11m 27s)
- **Exit code:** `0`
- **stdout:** `live: 68/68 cases at >=0.5 pass rate (3 trials/case); wrote evals/results-live-2026-12-23.md`
- **stderr:** empty
- **Results:** 68/68 cases at ≥0.5 pass rate; every case 3/3 (**204/204 trials**); all 17 skills average pass rate **1.00**; no failing cases, no `?` choices, no errors/timeouts (`omp -p` hard timeout 120s not hit).
- **Split coverage:** train and held-out cases; en, yue and mixed prompts. Negative `not_trigger` cases passed by routing to a different skill or `none` (e.g. `grilling-neg` → research, `writing-for-agents-neg` → none).
- **Artifact:** `results-live-2026-12-23.md` (100 lines, 8899 bytes), sha256 `6db28b4a6bf4d31deaf4c98e9639dda155fec334280cb13c68a4a30be5e13bdb`; identical copy at kit `evals/results-live-2026-12-23.md`.
- **Feasibility/smoke record:** `../live-probe-2026-12-23.md` (smoke 1/1 exit 0, 4.03s; auth/quota/pricing notes).

## Limits / not claimed

- Single model (`deepseek-v4.1-flash`), 3 trials/case; not a multi-model ensemble and not the external fresh-context Grade A rating.
- At this snapshot time, task-level outcome A/B had not yet been recorded; it was subsequently recorded (12 runs, 6/6 vs 6/6, **0.0 pp lift** ceiling, no skill reads in kit runs; hidden tests, raw per-run outputs and harness JSONL are preserved under `../artifacts/` — 194 files, manifest/sha256, secret scan clean; limits recorded — `../live/ab-2026-12-23.md`). The harness-level `skill://grilling` session was also subsequently recorded (`../live/harness-2026-12-23.md`); Codex temp-home live skill load and AntiGravity runtime remain parked/unverified as recorded in `../runtime-2026-12-23.md` and T06.
- Results reflect the temp-copy working tree at run time; no held-out tuning or post-hoc case changes were done.
