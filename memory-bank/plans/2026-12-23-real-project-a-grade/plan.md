# Plan: Ledgerly real-project validation and honest evidence

**Feature:** 2026-12-23-real-project-a-grade
**Date:** 2026-12-23
**Owner:** Main / Wed (decision owner); execution workers per ticket
**Status:** current recorded **83.0/100 (B)** at AB `ca02cf9209097beda0d08ddb42d4dd7b6764f48a` (rater-11, 2026-12-23; raw `evidence/rater/raw-report-2026-12-23-final-verdict-6.md`, 24,419 B sha256 `209049c5...`; criteria/gaps/historical `RATING.md`, `RATING-EVIDENCE.md`, `docs/rating-history.md`; no P0; no Grade A claim). AB is the rated tree; next external rating follows final frozen commit.

Baseline/final vehicle: Ledgerly `D:/Github/skills-e2e-project-2026-12-23` at `49c3cc0e887b6f1645d3e624f6ae221c31c6cede` (60 tests, 10/10 gates, 48/48, 7/0/0, bank 31/0, 28/28 normalized-content parity; 24/28 raw-byte; 4 EOL-only). Review chain/appends: `evidence/kit-review-fresh.md`; convergence.md `Status: converged`; no Ledgerly edits/push.

## Scope and constraints

- Work only in `D:/Github/skills`; Ledgerly read-only; no push without Wed confirmation; no paid calls without separate approval and pinned model.
- Raw reports, reviewer appends, raw JSONL/gzip/results and preserved artifact dirs remain unedited; historical ratings remain historical.
- Archive: exact metadata lives only in external sidecar `D:/Github/skills-2026-12-23.zip.sha256`; current docs stay generic. Older archives historical/superseded in `docs/rating-history.md`.

## Evidence and current state

- **Deterministic gates:** `features.json` F1–F11 map R1–R19 to command-backed `verify.py` categories/`real-project` gates and `eval_skills.py`; run `PYTHONDONTWRITEBYTECODE=1 python scripts/verify_feature.py 2026-12-23-real-project-a-grade` and `scripts/verify.py` for current counts; no current counts pinned here. Latest docs-trim metrics/checks `evidence/docs-trim-2026-12-23.md`; latest SESSION `Verified` entry canonical.
- **Provenance:** 17/17 commits/folder trees verified online (16 `mattpocock/skills` + private `wedsamuel1230/hook` via existing authenticated `gh`, no credentials recorded); 16/17 upstream-identical bodies; `memory-bank-management` intentional local fork (Option B in `NOTICE.md`/`MANIFEST.md`/`README.md`; `evidence/{provenance,hook-upstream-diff}-2026-12-23.md`).
- **Live/eval evidence:** authoritative real-menu DeepSeek 8 skills/32/32 cases/96/96 trials; GLM-5.4 32/32 cases, **95/96 trials**, 0 errors, one false-positive negative (`evals/results-live-2026-12-23-realmodel-glm-5.4.md`); copilot provider-limited 27/32 cases/69/96 trials; 9 manual-only skills excluded (`disable-model-invocation: true`); still synthetic 8-skill menu/single prompt; task A/B 12 runs 0.0 pp lift/0 skill reads; harness `evidence/live/harness-2026-12-23.md`.
- **Skill-following evidence (no rating change):** #1 `evidence/live/skill-following-ab-2026-12-23.md` null 0/3 vs 0/3 (0.0 lift; rubric not changed; single model/n=3/structural regex); #2 `evidence/live/skill-following-ab-2-2026-12-23.md` primary 0/3 vs 3/3, full 0/3 vs 2/3, **caveat** sensitivity ~+33 pp; no general/task-outcome lift claim.
- **implement-spec exercise:** `evidence/implement-spec-2026-12-23.md` PASS on temp Ledgerly clone, **not production** (44 tests, 46-46 contract, `check.py` OK; tracker/PR/code-review skipped); 38 files/678,598 B artifacts under `evidence/implement-spec/`.
- **Runtime proofs:** Bash 3.2.57/Docker Linux and PowerShell/pwsh/Git Bash/WSL recorded; macOS/remote CI/live Codex/AntiGravity/manual UI parked.
- **Rating/docs fixes:** rater-11 F1–F4/F6/F7 current-tree fixes recorded (rating boundary AB, convergence required, techContext/docs-trim/e2e refreshed); current archive evidence names AD source with AB/Z/W historical; F5/F8–F10 limits tracked. Raw reports/review appends/Ledgerly untouched.

## Acceptance

All requirements map to `tickets.md`/`verification.md`; checks rerunnable via `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py`. Parked items excluded from verified claims. No fabricated results, no remote push, no Ledgerly edits.

## Historical notes

Round-2..10 evidence/raw reports remain under `evidence/` and `evidence/rater/`; old archives historical/superseded only. See `memory-bank/activeContext.md`, `memory-bank/SESSION-INDEX.md`, `RATING.md`, `RATING-EVIDENCE.md`, `docs/{rating-history,evidence-history}.md`, `evidence/kit-fixes-2026-12-23.md`.
