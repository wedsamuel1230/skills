# Archived Sessions (2026)

Archived from SESSION.md on 2026-12-23

---

## 2026-11-30 — v0.1.0
**Objective:** Initialize memory bank

**Actions:**
- Created memory-bank directory structure
- Initialized core files from templates

**Verified:** none (initialization only)

**Status:** ✅ Complete

---

## 2026-11-30 — Portable skills kit v0.1
**Objective:** Ship a portable skills repo with a seven-stage pipeline, memory bank, ratings, commands and zip.
**Version:** v0.1.0

**Actions:**
- Bundled 18 core and dependency skills with an installer for omp, Claude Code and project-local agents.
- Added the Recover -> Discover -> Define -> Plan -> Build -> Verify -> Learn pipeline.
- Added discovery, research, principles, risks, verification and `features.json` artifacts.
- Added `/pipeline` plus eight stage commands, three ADRs, `scripts/verify.sh` and CI.
- Ran a structured rating and an independent verifier pass; commissioned a plain-agent rating.

**Verified:** `./scripts/verify.sh` -> 47 passed, 0 failed; fresh `git archive` copy -> 47 passed, 0 failed; `bash -n install.sh` -> SYNTAX_OK; temp-HOME install -> 18 `SKILL.md` + 9 commands; `uv run memory-bank-management/scripts/validate_memory_bank.py .` -> valid; `unzip -t skills-2026-11-30.zip` -> no errors; commit `68d0edddf7b7ac4b7589fa518b27c9ef90c23e6c`.

**Decisions:**
- [DEC] Seven stage names replace the bespoke names; old names keep a mapping line.
- [DEC] Plan artifacts are on demand under `memory-bank/plans/`; the always-on set stays four files.
- [DEC] Evidence links a commit and a command result; `verify.sh` is the computational sensor.
- [DEC] The headline rating comes from a fresh plain agent, not the author.

**Lessons:**
- [LESSON] A format validator can pass a bank whose SESSION entry has no evidence; the reviewer catches it.
- [LESSON] A rating is only credible when the artifact chain is committed and reproducible.

**Artifact:** `../skills-2026-11-30.zip` (238 KB, 18 skills, 11 templates, 10 commands, page).

**Status:** ✅ Complete

---

## 2026-11-30 — A-grade hardening
**Objective:** Close the gaps the plain agents named: payload install, converge gate, trigger evals, optional context.

**Actions:**
- Added `install.sh --payload` for `PIPELINE.md`, 11 templates, `AGENTS.kit.md`, 2 scripts, evals, a bank skeleton and 10 commands.
- Made `/converge` write `convergence.md`; Verify requires `Status: converged`.
- Added `evals/cases.json` and `scripts/eval-skills.sh` as a static trigger matrix.
- Added `systemPatterns.md` and `techContext.md` as optional context.
- Added F9 convergence and F10 eval gates; `verify.sh` now runs 52 checks.

**Verified:** `./scripts/verify.sh` -> 57 passed, 0 failed; consumer payload -> bank + eval + feature gate; `./scripts/eval-skills.sh` -> 10/10 cases; behavioural judge -> 10/10 routes; hardening commit `9fe6f14256b5cdd2e53b0742dd4ceed1031c525d`.

**Status:** ⏳ In Progress (fresh plain-agent rating pending)

---

## 2026-11-30 — Private remote
**Objective:** Publish the repo to a private GitHub remote and run CI.

**Actions:**
- Created `wedsamuel1230/skills` as a private repository.
- Pushed `main`; the `verify` workflow ran on GitHub Actions.

**Verified:** `gh repo view` -> PRIVATE; run `46361200047` -> success in 10s; remote `https://github.com/wedsamuel1230/skills`.

**Status:** ✅ Complete

---

## 2026-12-05 — Adoption of the verify skill and the enforcement rule
**Objective:** Act on the pstack research: R1 (executable per-repo verify skill), R2 (mistake class -> gate), R3 (review by artifact)

**Actions:**
- Added `.omp/skills/verify-skills-kit/SKILL.md`: Launch (temp-HOME install, 18 skills + 10 commands), Doctor (`./scripts/verify.sh`), Drive (`omp -p` in a throwaway HOME, credential `agent.db` symlinked), Evidence, Cleanup, Helpers. Kept out of `install.sh` so it never ships to consumers; `find -maxdepth 2` does not see it, so the 18-skill counts stay truthful
- Executed it: Launch 18/10, Doctor `65 passed, 0 failed`, Drive named `grilling` and `grill-with-docs`. The first Drive attempt failed at `/login`, which is why the recipe now symlinks `agent.db`
- Added `docs/adr/0009-enforcement-pairs.md` and indexed it: each observed mistake class paired with its gate, plus the rule that a new gate must be proven on the real past mistake. Swept all 18 commits for each class
- Rejected one gate: a `NOTICE` backtick-path check was written, tested against `d803df2^`, passed there, and was removed unshipped
- `AGENTS.md` Non-negotiables: review by artifact; a repeat review comment becomes a check in the same change

**Verified:** `./scripts/verify.sh` -> 65 passed, 0 failed; `git worktree` at `d803df2^` -> 37 passed, 1 failed (`memory bank validation`), which is the proof that class already has a gate; Drive probe -> `grilling`, `grill-with-docs`.

**Status:** ✅ Complete
**Next:** the two new files need a commit Wed approves; `scripts/verify.sh` itself is unchanged.

---

## 2026-12-22 — Mega-improvement Verify and closure (T10)
**Objective:** Close T10 for the 2026-12-22 mega-improvement: verify fresh-context review findings F1-F7, record convergence/verification evidence, flip `features.json` gates on passing checks, update bank state, and commit closure docs.

**Actions:**
- Reviewed `spec.md`, `tickets.md`, `verification.md`, `features.json`, `review.md` and core bank files at HEAD `808584204b8bc660d87f5ee1ff654fb31cc8dc02`.
- Marked T01-T09 done in `tickets.md` with checked acceptance boxes and command evidence; T10 in progress with Learn-stage items deferred.
- Rewrote `verification.md` with R1-R11 traceability, edge-case evidence, fresh-context review reference and checked acceptance checklist; wrote `convergence.md` with `Status: converged` and F1-F7 closed.
- Flipped `features.json` F1-F11 to `passes: true` only after each gate check passed.
- Updated `activeContext.md`, wrote `memory-bank/logs/2026-12-22.md`, normalized EOL and removed caches, then committed closure docs + feature flips + `review.md` follow-up as `docs: converge and close 2026-12-22 verification` (no push).

**Verified:** `python scripts/verify.py --check installer` -> 42 passed, 0 failed; `--check verification` -> 38 passed, 0 failed; `--check ci` -> 14 passed, 0 failed; `--check supply-chain` -> 18 passed, 0 failed; `--check bundle` -> 21 passed, 0 failed; `--check context` -> 10 passed, 0 failed; `--check mechanisms` -> 25 passed, 0 failed; `--check docs` -> 58 passed, 0 failed; `--check closure` -> 10 passed, 0 failed; full `python scripts/verify.py` -> 249 passed, 0 failed (exit 0); `python scripts/verify_feature.py 2026-12-22-mega-improvement` -> 11 passed, 0 failed, 0 pending; `python scripts/eval_skills.py --static` -> 66/66; `--outcome` -> 7 passed, 0 failed, 0 pending; `python scripts/sync-skills.py --check` -> OK (17 skills, 2 sources, 17 overrides, 0 pending pins); `python scripts/validate_memory_bank.py .` -> 41 passed, 0 failed; `bash -n` on all six shell scripts -> OK; `python -m py_compile` on all seven Python scripts -> OK; `bash install.sh --target omp --dry-run` -> exit 0; `bash scripts/verify.sh --check docs` -> 58/0; `bash scripts/eval-skills.sh --static` -> 66/66; `pwsh -NoProfile -File install.ps1 --target omp --dry-run` -> exit 0; temp-home and payload spaced-path smoke -> exit 0; fresh-context review at `8085842` -> F1-F7 closed, "ready for T10 closure".

**Decisions:**
- [DEC] Flip `features.json` only after each category/eval gate passed; F11 flipped after closure artifacts existed.
- [DEC] Defer fresh plain-agent rating and rebuilt release zip + `unzip -t` to the Learn stage; no new score or zip claimed here.
- [DEC] Keep remote CI matrix run and remote push parked pending Wed's confirmation.

**Lessons:**
- [LESSON] Closure gates require exact command/result evidence in SESSION/logs and no `pending` wording in `verification.md`; express deferred items as parked/deferred.

**Status:** ✅ Closure committed; fresh rating and rebuilt zip deferred to Learn stage.

---

## 2026-12-23 — Learn and release (2026-12-22 mega-improvement T10)
**Objective:** Complete the Learn stage: apply the fresh plain-agent rating 85/100 (B) at `25a8f632ac3a956fc700ca063d3651b5c371be40`, close T10, rebuild the release zip with integrity evidence, and update the memory bank.

**Actions:**
- Recorded the fresh plain-agent re-rating **85/100 (B)** from `memory-bank/plans/2026-12-22-mega-improvement/rating-2026-12-22.md` and applied it to `RATING.md`, `RATING-EVIDENCE.md`, `README.md` and `pages/skills-pipeline.html` (docs worker updates committed in the final Learn commit).
- Closed T10 in `tickets.md`; updated `verification.md` R11 (Learn complete), `convergence.md` Learn result, `projectbrief.md`, `master-plan.md`, `activeContext.md` and `RATING-EVIDENCE.md` zip line.
- Built release zip `D:/Github/skills-2026-12-22.zip` from the repo root excluding `.git`, caches and stray zips; verified integrity with `unzip -t` and Python `zipfile.testzip`; recorded sha256.
- Normalized EOL per `.gitattributes`, removed caches/strays, ran final checks, and committed Learn/release docs as `docs: learn and release 2026-12-22 mega-improvement` (no push).

**Verified:** `python scripts/verify.py` -> 255 passed, 0 failed (exit 0); `python scripts/verify.py --check closure` -> 11 passed, 0 failed; `python scripts/verify_feature.py 2026-12-22-mega-improvement` -> 11 passed, 0 failed, 0 undecided; `python scripts/eval_skills.py --static` -> 66/66 checks passed, 0 failed; `python scripts/eval_skills.py --outcome` -> 7 passed, 0 failed, 0 pending; `python scripts/sync-skills.py --check` -> OK (17 bundled skills, 2 sources, 17 description overrides, 0 pending pins); `python scripts/validate_memory_bank.py .` -> 42 passed, 0 failed; `bash -n` on wrappers -> OK; `python -m py_compile` -> OK; `unzip -t D:/Github/skills-2026-12-22.zip` -> No errors detected; `zipfile.testzip()` -> None; zip sha256 recorded below.

**Decisions:**
- [DEC] Accept the fresh plain-agent rating 85/100 (B) as the headline; historical 76 remains as comparison.
- [DEC] Record the zip sha256 in SESSION/verification after the archive build; an archive cannot contain its own checksum.
- [DEC] Keep remote CI/push, live paid 3-trial eval/outcome A/B and live Codex/AntiGravity checks parked; no remote CI/live/push claim.

**Lessons:**
- [LESSON] A release archive cannot embed its own hash; write all closure evidence first, build/test the archive, then record the checksum in the bank and report.

**Artifact:** `D:/Github/skills-2026-12-22.zip` — 429181 bytes, 273 entries / 212 files, 18 `SKILL.md` (17 bundled + optional `writing-plans`), no `.git`/caches/zips; integrity `unzip -t` -> No errors detected / `zipfile.testzip()` -> None; sha256 `5f2650b32e163c023ef97fb77478c67359901fcbcf95f292af26dd96c23bea3b`.

**Status:** ✅ Complete (commit `25a8f632ac3a956fc700ca063d3651b5c371be40` plus final Learn commit `docs: learn and release 2026-12-22 mega-improvement`; parked items unchanged).

---

## 2026-12-23 — Ledgerly real-project validation integration and kit closure evidence

**Objective:** Integrate the real-project validation evidence, kit fixes, runtime matrix and live-eval status into the kit repo for `2026-12-23-real-project-a-grade`, assemble a self-contained Ledgerly evidence pack, update plan/tickets/verification/risks/activeContext, verify the kit tree, and commit locally (no push, no Grade A/rating claim, no release zip rebuild).

**Actions:**
- Assembled `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/e2e/`: copied key Ledgerly plan artifacts (`discovery.md`, `spec.md`, `tickets.md`, `plan.md`, `principles.md`, `risks.md`, `tdd.md`, `verification.md`, `convergence.md`, `review.md`, `review-fresh.md`, `handoff.md`, `retro.md`, `features.json`, `verify_gates.py`, research notes, 7 evidence files, ADRs, FEATURE_REQUEST, generated `verify-ledgerly/SKILL.md`) and wrote `ledgerly-summary.md` with path, final SHA `43c208c8f0e1a600855480df851127c756bf5d07`, baseline `4174309`, section list, acceptance counts (60 tests, 10 gates, 48/48 static, 7/7 outcome, 31 bank), F1-F7/N1 resolution at `17f6308`/`49435a0`, and kit runtime/kit-fix/live evidence index.
- Updated `tickets.md`: T01-T05 and T07 checked/done with commit SHAs and evidence; T06 records fake-`omp` mechanics, Codex/AntiGravity checks, live smoke/full-run status, A/B and harness-session parked; T08 records next steps (fresh kit review, external rating, rebuilt release zip deferred; remote CI/push parked).
- Rewrote `verification.md` R1-R17 with recorded checks/results/evidence, Ledgerly CSV acceptance and edge-case tables, fresh-review summary, kit runtime/fixes evidence, deferred T08 sections and no pending/to-record rows; updated `risks.md` statuses/residuals, `plan.md` status + execution status §15, and `memory-bank/activeContext.md`.
- Included kit-fixer changes (`install.py`, `scripts/verify.py`, `scripts/eval_skills.py`, `README.md`, `README.payload.md`, `evals/README.md`, `HANDOVER.md`, `RATING.md` parked wording, activeContext) and `evidence/kit-fixes-2026-12-23.md`, `evidence/runtime-2026-12-23.md`, `evidence/live-probe-2026-12-23.md` in the integration.
- Re-ran independent read-only Ledgerly verification at final tree `43c208c`: `PYTHONDONTWRITEBYTECODE=1 python scripts/check.py` -> 60 tests OK; `unittest discover` -> 60 OK (12/6/17/14/11); `verify_feature.py` -> 10 PASS; payload `eval_skills.py --static` -> 48/48; `--outcome` -> 7/0/0; `validate_memory_bank.py .` -> 31/0; `git status` clean.
- Full bounded live trigger eval completed by `live-probe` in a temp copy (including current `scripts/`/`overrides/`): `python scripts/eval_skills.py --live --model opencode-go/deepseek-v4.1-flash --trials 3`, `omp/19.8.9`, 2026-12-23T03:29:43+08:00→03:41:10+08:00 (686.89s), **exit 0**; stdout `live: 68/68 cases at >=0.5 pass rate (3 trials/case)`; every case **3/3** (**204/204 trials**), all **17 skills avg 1.00**, no errors/timeouts; results `evals/results-live-2026-12-23.md` (sha256 `6db28b4a6bf4d31deaf4c98e9639dda155fec334280cb13c68a4a30be5e13bdb`), copied to `evidence/live/results-live-2026-12-23.md` with `evidence/live/summary.md`; no held-out tuning. Task-level A/B, harness-level Ledgerly session, Codex temp-home live load and AntiGravity runtime remain parked (no lift claim).

**Verified:** `python scripts/verify.py` -> 287 passed, 0 failed (exit 0); `python scripts/verify_feature.py 2026-12-22-mega-improvement` -> 11 passed, 0 failed (exit 0); `python scripts/eval_skills.py --static` -> 66/66 checks passed, 0 failed (exit 0); `python scripts/eval_skills.py --outcome` -> 7 passed, 0 failed, 0 pending (exit 0); `python scripts/sync-skills.py --check` -> OK: 17 bundled skills, 2 sources, 17 description overrides, 0 pending pin(s) (exit 0); `python scripts/validate_memory_bank.py .` -> 79 passed, 0 failed (exit 0); `bash -n install.sh scripts/find_python.sh scripts/verify.sh scripts/verify-feature.sh scripts/eval-skills.sh evals/eval-behaviour.sh` -> OK; `python -m py_compile install.py scripts/verify.py scripts/eval_skills.py scripts/verify_feature.py scripts/validate_memory_bank.py scripts/sync-skills.py scripts/new_verification_skill.py` -> OK; Ledgerly `check.py` -> 60 tests OK, 10 gates PASS, static 48/48, outcome 7/7, bank 31/0; live trigger eval `python scripts/eval_skills.py --live --model opencode-go/deepseek-v4.1-flash --trials 3` -> exit 0, 68/68 cases, 204/204 trials, 17 skills avg 1.00 (sha256 `6db28b4a6bf4d31deaf4c98e9639dda155fec334280cb13c68a4a30be5e13bdb`).

**Decisions:**
- [DEC] Record T06 live trigger eval result from actual output (exit 0, 68/68 cases, 204/204 trials, 17 skills avg 1.00); do not tune held-out cases or claim A/B lift (A/B parked).
- [DEC] Defer fresh kit review, external fresh-context rating, score/Grade A update and release zip rebuild to T08; keep prior 85/100 (B) as the last recorded rating.
- [DEC] Keep remote CI/push parked pending Wed's confirmation; no push performed; existing `D:/Github/skills-2026-12-22.zip` untouched.
- [DEC] Keep human manual Ledgerly UI checks explicitly parked (`Manual: not performed (parked; no human operator)`); scripted Chrome evidence is separately labelled.

**Lessons:**
- [LESSON] Integrate validation evidence as a dated, indexed pack with exact SHAs/counts re-verified from the final tree rather than copied claims.
- [LESSON] Keep closure docs validator-friendly: no `pending`/`to record` rows; express deferred items as explicit parked/deferred prose with evidence.
- [LESSON] `--target project --payload` must not mix command wrappers into `.agents/skills`; generated `verify-*` skills need payload-layout exclusion from bundled-skill counts.

**Status:** ✅ Integration committed locally as `feat: validate kit on real Ledgerly project and close E2E evidence` (commit SHA recorded in git log; no push); T01-T05/T07 complete, T06 evidence recorded with A/B parked, T08 fresh kit review + external rating + release zip deferred, remote CI parked.

---

## 2026-12-23 — Fresh kit review remediation (F-01..F-07)

**Objective:** Address the fresh-context kit review of integration commit `e23a5f1a633fc2e6ae31fc731932cd0fd3765143` (`evidence/kit-review-fresh.md`, verdict `blocked`, F-01..F-07), commit the fixes and the unedited review report, and record the remediation in the plan/bank without claiming re-review, external rating or a rebuilt release zip.

**Review:** `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/kit-review-fresh.md` — fresh-context Verify reviewer, exact SHA `e23a5f1a633fc2e6ae31fc731932cd0fd3765143`, preserved unedited (re-review is to be appended later by the reviewer, not by this worker). Findings: F-01 High (stale live-eval parked/unrun claims in docs), F-02 High (T07 claimed tests/probes/fixtures not present; verification cited them), F-03 Medium (MANIFEST/lock/evals inventory parity incomplete), F-04 Medium (stale-claim check too narrow for live-eval claims), F-05 Low (old-tree installer red count corrected to 44/7 with final script; 44/3 was intermediate), F-06 Low (verification SHA wording), F-07 Low (live runner treated missing/unparseable choice as pass for negative cases; errors not surfaced).

**Fixes (committed as FIX_SHA `f57e8d5fee77099c9ccc52448760c86a2c819718`, `fix: address fresh kit review findings`; no push, no Ledgerly edits):**
- **F-01:** Corrected live-eval status across `README.md`, `HANDOVER.md`, `RATING.md` (historical 85/B and rated commit unchanged), `RATING-EVIDENCE.md`, `evals/README.md`, `memory-bank/projectbrief.md`, `memory-bank/master-plan.md`, `memory-bank/techContext.md`, `plan.md`; recorded the completed 2026-12-23 bounded live trigger eval and listed only task-level A/B, live Codex/AntiGravity, remote CI/push and further paid approvals as parked. `evals/README.md` lists `results-live-2026-12-23.md` and limits.
- **F-02:** Added automated fixtures in `scripts/verify.py --check verification` for static-eval mutations (missing coverage, over-budget description, duplicate id, bad split, parity drift), missing outcome dependency exit 2, fake-`omp` live runner (choices/errors/thresholds/absent exit 3), fake runtime probes (old Python, Store path, timeout, uv fallback, no runtime), validator `plan_header`/`--fix`; `--check supply-chain` adds sync tamper fixtures; `tickets.md` T07 and `verification.md` edge rows now cite delivered checks.
- **F-03:** `scripts/verify.py` enforces MANIFEST first-backtick skill-name set equality with `SKILL_NAMES`, `sources.lock.json` skill-name equality, and evals `cases.json` trigger-skill set equality; mutation fixtures rename MANIFEST/lock entries and fail closed.
- **F-04:** Generalized `live_claim_problems()` scans README/HANDOVER/RATING/RATING-EVIDENCE/evals README/bank/plan docs for stale live/paid-eval parked/not-performed/needs-approval claims when `results-live-2026-12-23.md` exists; negative fixture and old-docs red reproduction recorded; `live_results_problems()` validates the results artifact (date/model/trials/cases/68 rows/3-3/no `?`).
- **F-05:** `evidence/kit-fixes-2026-12-23.md` labels 44/3 as an intermediate run and records final old-tree `1b9afa1` + final `verify.py` as installer **44 passed, 7 failed** (3 original + 4 verify-* checks); docs old-tree remains 59/4.
- **F-06:** `verification.md` records reviewed SHA `e23a5f1...` and fix SHA `f57e8d5...`, with a commit-cannot-contain-its-own-SHA note; this SESSION entry records both SHAs.
- **F-07:** `scripts/eval_skills.py` fails any trial with non-zero `omp` exit or missing/unparseable choice (`?`) for positive and negative cases, records `- Errors recorded: N` and `- Errored trials: N/M` in the results file, and prints error counts; recorded `evals/results-live-2026-12-23.md` was not modified (no errors/`?`).

**Verified:** `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py` -> **311 passed, 0 failed** (exit 0; categories installer 51, verification 50, ci 14, supply-chain 23, bundle 24, context 14, mechanisms 41, docs 67, closure 14; evals + F1-F11 gates); `PYTHONDONTWRITEBYTECODE=1 python scripts/verify_feature.py 2026-12-22-mega-improvement` -> **11 PASS** (F1-F11, exit 0); `PYTHONDONTWRITEBYTECODE=1 python scripts/eval_skills.py --static` -> **66/66 checks passed, 0 failed** (exit 0); `PYTHONDONTWRITEBYTECODE=1 python scripts/eval_skills.py --outcome` -> **7 passed, 0 failed, 0 pending** (exit 0); `PYTHONDONTWRITEBYTECODE=1 python scripts/sync-skills.py --check` -> `OK: 17 bundled skills, 2 sources, 17 description overrides, 0 pending pin(s); lockfile bodies and descriptions match` (exit 0); `PYTHONDONTWRITEBYTECODE=1 python scripts/validate_memory_bank.py .` -> **80 passed, 0 failed** (exit 0); `bash -n install.sh scripts/find_python.sh scripts/verify.sh scripts/verify-feature.sh scripts/eval-skills.sh evals/eval-behaviour.sh` -> OK; `python -m py_compile install.py scripts/verify.py scripts/eval_skills.py scripts/verify_feature.py scripts/validate_memory_bank.py scripts/sync-skills.py scripts/new_verification_skill.py` -> OK; caches removed; Ledgerly untouched at `43c208c8f0e1a600855480df851127c756bf5d07`.

**Decisions:**
- [DEC] Preserve `evidence/kit-review-fresh.md` unedited; the fresh reviewer, not this worker, appends any re-review verdict.
- [DEC] Commit fixes separately from the integration (`FIX_SHA f57e8d5...`) and then record the remediation in a docs follow-up commit, so the reviewed SHA, fix SHA and evidence are traceable.
- [DEC] Keep external fresh rating, score/Grade A update, rebuilt release zip, task-level A/B, live Codex/AntiGravity, real Bash 3.2/Docker/macOS and remote CI/push parked/deferred; no push.

**Lessons:**
- [LESSON] After adding a live results artifact, update every current-state doc that still calls the run parked; add a machine check that fails on stale claims.
- [LESSON] Ticket checkboxes must match delivered automated tests/fixtures; verify `verification.md` citations resolve to real checks.
- [LESSON] A live runner must treat missing/unparseable model choices and non-zero exits as trial failures for positive and negative cases and surface error counts.

**Status:** ✅ Remediation committed locally as `f57e8d5fee77099c9ccc52448760c86a2c819718` (`fix: address fresh kit review findings`; FIX_SHA) plus docs commit `f686e4bfa3cc0d7d267498b47e35cfd672b2e37d`; the fresh reviewer later appended a re-review at `f686e4b` (verdict blocked on N-01..N-03; see next entry). External rating deferred; release zip/rating unchanged; no push.

---

## 2026-12-23 — Re-review N-01..N-03 remediation

**Objective:** Remediate the fresh kit re-review at `f686e4bfa3cc0d7d267498b47e35cfd672b2e37d` appended to `evidence/kit-review-fresh.md` (verdict still blocked on N-01..N-03) without editing the review file, committing, pushing, or touching Ledgerly.

**Actions:**
- Read the appended re-review; left `evidence/kit-review-fresh.md` untouched.
- **N-01:** Updated `README.payload.md` and `pages/skills-pipeline.html` (both rendered body and hidden `am-source` textarea) to record the completed bounded 2026-12-23 live trigger eval (68/68 cases, 204/204 trials, 17 skills avg 1.00, pinned `opencode-go/deepseek-v4.1-flash`/`omp/19.8.9`, single-model/synthetic-menu limit, no task-level A/B) and leave only task-level A/B, live Codex/AntiGravity, remote CI/push, further paid approvals and external rating/zip as parked/deferred; historical 85/B unchanged.
- **N-02:** Extended `scripts/verify.py` live-claim detection to scan `README.payload.md` and `pages/skills-pipeline.html` (including hidden textarea), catch semicolon and live-run park/not-performed phrasings and Chinese page sentences, split payload/page into its own check, and added negative probes. Old `f686e4b` docs fail 67 passed / 1 failed; current docs pass 68/0.
- **N-03:** Corrected stale post-commit/review-target wording in `tickets.md`, `verification.md`, `risks.md`, `plan.md`, `memory-bank/activeContext.md`, `memory-bank/SESSION.md` and `evidence/kit-fixes-2026-12-23.md`; status now reflects f57e8d5/f686e4b commits, re-review at f686e4b blocked on N-01..N-03, and remediation committed at FIX_SHA2 `6a8064acf8cd785625d042db8362c7fbc7a8c2f2` (`fix: clear remaining live-eval doc claims`) plus the docs follow-up.
- Ran final gates with `PYTHONDONTWRITEBYTECODE=1`; cleaned caches.

**Verified:** `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py` -> 312 passed, 0 failed (exit 0); `PYTHONDONTWRITEBYTECODE=1 python scripts/verify_feature.py 2026-12-22-mega-improvement` -> 11 PASS (F1-F11, exit 0); `PYTHONDONTWRITEBYTECODE=1 python scripts/eval_skills.py --static` -> 66/66 checks passed, 0 failed; `--outcome` -> 7 passed, 0 failed, 0 pending; `PYTHONDONTWRITEBYTECODE=1 python scripts/sync-skills.py --check` -> OK: 17 bundled skills, 2 sources, 17 description overrides, 0 pending pin(s); `PYTHONDONTWRITEBYTECODE=1 python scripts/validate_memory_bank.py .` -> 80 passed, 0 failed; `bash -n` wrappers -> OK; `python -m py_compile install.py scripts/verify.py scripts/eval_skills.py` -> OK; old `f686e4b` docs with final verify.py -> 67 passed, 1 failed (expected stale payload/page check).

**Status:** ✅ N-01..N-03 remediation committed locally as FIX_SHA2 `6a8064acf8cd785625d042db8362c7fbc7a8c2f2` (`fix: clear remaining live-eval doc claims`) plus docs follow-up `docs: record kit review N-01 remediation`; reviewer's appended re-review in `evidence/kit-review-fresh.md` preserved verbatim; fresh re-review of `6a8064a` and external rating next; release zip/rating unchanged; no push; remote CI/push, task-level A/B and live Codex/AntiGravity parked.
**Closure record (integrator):** FIX_SHA2 `6a8064acf8cd785625d042db8362c7fbc7a8c2f2` committed the N-01..N-03 fixes (`README.payload.md`, `pages/skills-pipeline.html`, `scripts/verify.py`, plan/bank/evidence docs) and the reviewer's appended re-review in `evidence/kit-review-fresh.md` unchanged; this docs entry records the SHAs and next review target. The docs follow-up commit SHA is recorded in `git log` (a commit cannot contain its own SHA).

---

## 2026-12-23 — Docs closure for N-01..N-03 remediation (FIX_SHA2 record)

**Objective:** Record FIX_SHA2 `6a8064acf8cd785625d042db8362c7fbc7a8c2f2` and the current review/external-rating state in the bank and plan docs after committing the N-01..N-03 fixes and the reviewer's appended re-review verbatim.

**Actions:**
- Updated `verification.md`, `tickets.md`, `risks.md`, `plan.md`, `activeContext.md`, `evidence/kit-fixes-2026-12-23.md` and `SESSION.md` to replace the earlier in-progress wording with the committed FIX_SHA2 and pending fresh re-review of `6a8064a`.
- Appended this SESSION entry and the daily log entry; no changes to `evidence/kit-review-fresh.md`, `README`/rating content, Ledgerly, release zip or remote state.

**Verified:** `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py` -> 312 passed, 0 failed (exit 0); `PYTHONDONTWRITEBYTECODE=1 python scripts/verify_feature.py 2026-12-22-mega-improvement` -> 11 PASS (exit 0); `PYTHONDONTWRITEBYTECODE=1 python scripts/eval_skills.py --static` -> 66/66 checks passed, 0 failed; `--outcome` -> 7 passed, 0 failed, 0 pending; `PYTHONDONTWRITEBYTECODE=1 python scripts/sync-skills.py --check` -> OK: 17 bundled skills, 2 sources, 17 description overrides, 0 pending pin(s); `PYTHONDONTWRITEBYTECODE=1 python scripts/validate_memory_bank.py .` -> 80 passed, 0 failed; `bash -n` wrappers -> OK; `python -m py_compile` changed scripts -> OK; caches removed.

**Status:** ✅ FIX_SHA2 `6a8064acf8cd785625d042db8362c7fbc7a8c2f2` recorded; docs follow-up committed locally (no push); fresh re-review of `6a8064a` then external fresh rating/release zip are next; no Grade A/score claim.

---

## 2026-12-23 — Final kit re-review and freeze for external rating

**Objective:** Record the reviewer's appended final re-review at `cd008aa9b3b0027fefd870d317e8a3f88b96a045` (`ready for external rating`) verbatim and freeze the clean kit tree for the external rater without rebuilding the release zip or changing the rating score.

**Actions:**
- Read the appended final re-review in `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/kit-review-fresh.md`: exact HEAD `cd008aa9b3b0027fefd870d317e8a3f88b96a045`, N-01/N-02/N-03 resolved, F-01..F-07 remain resolved, verdict **`ready for external rating`**. Left the reviewer's appended section verbatim.
- Updated `verification.md` (header, R15/R16, fresh-context review section, external-rating line 90, checklist), `activeContext.md`, `tickets.md` T08, `risks.md`, `plan.md`, this SESSION entry and `logs/2026-12-23.md` to record the final re-review verdict and freeze state; noted the frozen commit SHA is recorded in the external rater prompt/report (a commit cannot contain its own SHA).
- Committed the appended re-review and all freeze-documentation changes in one commit `docs: record final kit re-review and freeze for external rating` (local only; no push, no Ledgerly edits, no zip/rating rebuild).

**Verified:** `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py` -> **312 passed, 0 failed** (exit 0); `PYTHONDONTWRITEBYTECODE=1 python scripts/verify_feature.py 2026-12-22-mega-improvement` -> **11 PASS** (F1-F11, exit 0); `PYTHONDONTWRITEBYTECODE=1 python scripts/eval_skills.py --static` -> **66/66 checks passed, 0 failed** (exit 0); `PYTHONDONTWRITEBYTECODE=1 python scripts/eval_skills.py --outcome` -> **7 passed, 0 failed, 0 pending** (exit 0); `PYTHONDONTWRITEBYTECODE=1 python scripts/sync-skills.py --check` -> OK: 17 bundled skills, 2 sources, 17 description overrides, 0 pending pin(s) (exit 0); `PYTHONDONTWRITEBYTECODE=1 python scripts/validate_memory_bank.py .` -> **80 passed, 0 failed** (exit 0); `bash -n` wrappers -> OK; `python -m py_compile` changed scripts -> OK; caches removed; `git status --short` clean after the freeze commit.

**Decisions:**
- [DEC] Freeze the clean commit containing this record and the reviewer's appended final re-review; do not create further commits until the external rating report is received.
- [DEC] Do not rebuild the release zip, change the rating score, or claim Grade A before the external rater's raw report (prior 85/100 B at `25a8f63` remains historical).
- [DEC] Preserve the reviewer's appended section verbatim; the freeze commit records its SHA only in the external rater prompt/report.

**Status:** ✅ Kit frozen for external rating at the `docs: record final kit re-review and freeze for external rating` commit (SHA reported to the external rater and recorded in the rater prompt/report); working tree clean; final checks green; next action is the external fresh-context rating, then release zip/rating update only if thresholds are met; no Grade A/score claim, no push.

---

## 2026-12-23 — External rating 84.0/B and round-2 remediation

**Objective:** Record the external fresh-context rating on frozen `f95dfe4` (84.0/100 B, raw report) and integrate round-2 evidence (Bash 3.2.57 Linux runtime, harness-level skill session, task-level A/B null lift, gpt-4o-mini subset, kit polish) plus doc/rating updates; no Grade A claim, no push, no Ledgerly edits.

**Actions:**
- Recorded external fresh-context rating **84.0/100 (B)** on frozen `f95dfe460aecc50ee044761c4c6eebf243f2139c` from `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/rater/raw-report-2026-12-23.md` (no P0; criteria 14/12.5/17/13/8/8.5/8/3; decisive gaps Install 12.5/Eval 3); kept prior 85/B at `25a8f63` historical; updated `RATING.md` (decimal-aware arithmetic check in `verify.py`) and `RATING-EVIDENCE.md`.
- Integrated round-2 evidence: `evidence/bash32-2026-12-23.md` (real GNU Bash 3.2.57 built in WSL `/tmp`; syntax 6/6, install omp/all exit 0, installer 53/0, verification 50/0, static 66/66, feature help); `evidence/live/harness-2026-12-23.md` (observed `skill://grilling` loaded/followed in temp Ledgerly session; Session A no-skill honest note; 8 model-invocable/9 disabled skills); `evidence/live/ab-2026-12-23.md` (12 runs, control 6/6 vs kit 6/6, 0.0 pp lift ceiling, no skill reads in kit task runs); `evidence/live/results-live-copilot-gpt-4o-mini-2026-12-23.md` (24 calls, 11/12 cases ≥0.5, 18/24 correct, 2 parsed wrong, 4 unparseable, one 0/2); `evidence/kit-polish-2026-12-23.md` (activeContext 7,079→2,594 B, HANDOVER ~9.2 KB→8,142 B, SESSION 11 entries unchanged, mixed-claim heuristic, installer cwd notes, verify 314/0).
- Updated `README.md`, `HANDOVER.md`, `evals/README.md`, `activeContext.md`, `plan.md`, `tickets.md`, `verification.md`, `risks.md` for 84.0/B, Bash 3.2 resolved, harness/A-B/second-model evidence, polish, and remaining parked items (macOS, Docker, remote CI/push, Codex/AntiGravity, human manual UI, further paid evaluations/new external re-rating).
- Added mixed-claim live-claim detection probes and installer cwd stderr notes in `install.py`/`scripts/verify.py` (kit-polish); preserved raw rater report and review appends unedited.

**Verified:** `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py` -> **314 passed, 0 failed** (exit 0); `PYTHONDONTWRITEBYTECODE=1 python scripts/verify_feature.py 2026-12-22-mega-improvement` -> **11 PASS** (exit 0); `PYTHONDONTWRITEBYTECODE=1 python scripts/eval_skills.py --static` -> **66/66 checks passed, 0 failed**; `--outcome` -> **7 passed, 0 failed, 0 pending**; `PYTHONDONTWRITEBYTECODE=1 python scripts/sync-skills.py --check` -> OK: 17 bundled skills, 2 sources, 17 description overrides, 0 pending pin(s); `PYTHONDONTWRITEBYTECODE=1 python scripts/validate_memory_bank.py .` -> **86 passed, 0 failed** (before zip evidence); `bash -n` wrappers -> OK; `python -m py_compile` changed scripts -> OK; caches removed.

**Decisions:**
- [DEC] Current recorded rating is the external 84.0/B on `f95dfe4`; 85/B at `25a8f63` remains historical; round-2 evidence awaits a new external re-rating and no Grade A/new score is claimed.
- [DEC] Bash 3.2 Linux is resolved; macOS, Docker, remote CI/push, live Codex/AntiGravity, human manual Ledgerly UI checks and new external re-rating remain parked/deferred.
- [DEC] Raw external rater report and review appends are preserved unedited; no push/Ledgerly edits.

**Status:** ✅ Round-2 remediation committed locally as commit A `7c1dfc5163d2a3e7f084c81c37a9f4b33990db5b`; release zip built from commit A and zip evidence committed as docs commit B.

---

## 2026-12-23 — Release zip 2026-12-23 and docs closure (commit B)

**Objective:** Build the new release zip from commit A's clean tree, verify integrity/hash, record zip evidence and commit the docs closure as commit B without rebuilding the zip or pushing.

**Actions:**
- Built `D:/Github/skills-2026-12-23.zip` from commit A `7c1dfc5163d2a3e7f084c81c37a9f4b33990db5b` tracked clean tree (`git ls-files`, 258 tracked files): 258 entries/files, 673,173 bytes, 19 `SKILL.md` (17 bundled + optional `writing-plans` + copied `evidence/e2e/ledgerly-skill/SKILL.md`); excludes `.git`, `__pycache__`/`*.pyc`, any zip/temp/secrets; includes raw rater report, bash32, kit-polish, live harness/A-B/gpt-4o-mini subset, e2e pack and updated docs.
- Verified `unzip -t D:/Github/skills-2026-12-23.zip` → `No errors detected in compressed data` (exit 0); Python `zipfile.testzip()` → `None`; sha256 `ed87be8e9abbf10e04613012809bcc7aa3fd5a6b4ee74e26967d8d265e497fb0`.
- Wrote `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/zip-2026-12-23.md`; updated `verification.md` R15/zip section/row/checklist, `activeContext.md`, `plan.md`, `tickets.md`, `risks.md`, this SESSION entry and `logs/2026-12-23.md`; committed docs + zip evidence as commit B `docs: record rebuilt 2026-12-23 release zip`.
- Old `D:/Github/skills-2026-12-22.zip` untouched; no zip rebuild after commit B; no push; no Ledgerly edits.

**Verified:** `unzip -t D:/Github/skills-2026-12-23.zip` -> No errors detected in compressed data (exit 0); `zipfile.testzip()` -> None; entries/files 258/258; size 673173 bytes; SKILL.md 19; sha256 `ed87be8e9abbf10e04613012809bcc7aa3fd5a6b4ee74e26967d8d265e497fb0`; `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py` -> 314 passed, 0 failed (exit 0); `verify_feature.py 2026-12-22-mega-improvement` -> 11 PASS (exit 0); `eval_skills.py --static` -> 66/66; `--outcome` -> 7 passed, 0 failed, 0 pending; `sync-skills.py --check` -> OK; `validate_memory_bank.py .` -> 87 passed, 0 failed; `bash -n` wrappers -> OK; `python -m py_compile` changed scripts -> OK; caches removed; clean status.

**Decisions:**
- [DEC] Zip built from commit A (not B) so the archive contains the remediation/evidence tree; zip evidence and docs close in commit B; do not rebuild zip after B.
- [DEC] External 84.0/B remains current recorded rating; round-2 evidence/new zip await a fresh kit re-review at commit B and new external fresh-context rating; no Grade A/new score claim; no push.

**R2 follow-up (2026-12-23, committed as commit C `6ab34305dd757a7e756bb459edea29af6333bd5a`):** corrected gpt-4o-mini count to 18/24 correct (2 parsed wrong, 4 unparseable, one 0/2); copied results to `evals/results-live-copilot-gpt-4o-mini-2026-12-23.md` (sha256 matches); recorded rater prompt/metadata (`evidence/rater/prompt-2026-12-23.md`, `metadata-2026-12-23.md`); fixed stale current-state rating/zip wording; added eval-reference existence check in `scripts/verify.py`; reviewer's R2 re-review append preserved in `kit-review-fresh.md`; committed-tree LF zip rebuilt from commit C and recorded in commit D.

**Status:** ✅ Commit B `docs: record rebuilt 2026-12-23 release zip` was the docs HEAD before R2; R2-01..R2-06 fixes/metadata committed as commit C `6ab34305dd757a7e756bb459edea29af6333bd5a`; committed-tree LF zip rebuilt from commit C and docs closure commit D is final HEAD (see next entry); fresh kit re-review at D and new external fresh-context rating remain deferred; no push.

---

## 2026-12-23 — R2 review remediation (commit C) and committed-tree LF zip (commit D)

**Objective:** Integrate the R2 review fixes/metadata (commit C), rebuild `D:/Github/skills-2026-12-23.zip` byte-identically from commit C's exported tree, record parity and checksum, and close docs in commit D without push or Grade A/new score claim.

**Review:** `evidence/kit-review-fresh.md` appended "Final re-review after round 2" at commit B (`6c9571ae...`), verdict blocked on R2-01..R2-04 (plus R2-05/R2-06): second-model arithmetic overstated (18/24 correct, 2 parsed wrong, 4 unparseable, one 0/2, not 20/24); missing `evals/` copilot results file; stale zip/rating status wording; missing rater metadata/prompt; zip EOL mismatch vs commit blobs; stale polish metrics. Reviewer chunk preserved verbatim.

**Actions:**
- Commit C `6ab34305dd757a7e756bb459edea29af6333bd5a` (`fix: address round-2 review metadata and counts`): corrected second-model count everywhere current; copied results to `evals/results-live-copilot-gpt-4o-mini-2026-12-23.md` (sha256 `90d1cb99...` matches evidence copy); added `evidence/rater/prompt-2026-12-23.md` and `evidence/rater/metadata-2026-12-23.md` (rater identity/model/harness/session/date/prompt/raw sha `af6cedfb...`); fixed stale rating/zip wording and current polish metrics; added `README`/`evals/README` results-file existence check in `scripts/verify.py`.
- Rebuilt `D:/Github/skills-2026-12-23.zip` from commit C committed tree using `git archive --format=tar C | tar -x -C <tempdir>` then zipping the exported tree (262 files): **689,077 bytes, 262 entries/files, 19 SKILL.md**, sha256 `95037753c6fa53fa978b9d6c84f3717c3a96183161ec43edc2dc58ee92ab0590`; `unzip -t` no errors; `zipfile.testzip()` None; **0 parity diffs** vs exported tree (no CRLF text files); includes rater prompt/metadata/raw report, bash32/live/polish/e2e and evals copilot results; excludes .git/caches/zips; supersedes working-tree build at commit A; old 2026-12-22 zip untouched.
- Updated `evidence/zip-2026-12-23.md`, `verification.md` R15/zip row/section/checklist, `activeContext.md`, `plan.md`, `tickets.md`, `risks.md`, `RATING.md`, `RATING-EVIDENCE.md`, `HANDOVER.md`, SESSION/log; committed docs as commit D `docs: record committed-tree LF release zip`.

**Verified:** `unzip -t D:/Github/skills-2026-12-23.zip` -> No errors detected in compressed data (exit 0); `zipfile.testzip()` -> None; 262 entries/files; 689077 bytes; SKILL.md 19; parity diffs 0; sha256 `95037753c6fa53fa978b9d6c84f3717c3a96183161ec43edc2dc58ee92ab0590`; `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py` -> 315 passed, 0 failed (exit 0); `verify_feature.py 2026-12-22-mega-improvement` -> 11 PASS (exit 0); `eval_skills.py --static` -> 66/66; `--outcome` -> 7 passed, 0 failed, 0 pending; `sync-skills.py --check` -> OK; `validate_memory_bank.py .` -> 89 passed, 0 failed; `bash -n` wrappers -> OK; `python -m py_compile` changed scripts -> OK; caches removed; clean status.

**Decisions:**
- [DEC] Zip built from commit C committed tree via `git archive` export with 0 parity diffs; docs closure/checksum recorded in commit D; do not rebuild zip after D.
- [DEC] Current recorded rating remains external 84.0/B at `f95dfe4`; R2 fixes and new zip await fresh kit re-review at commit D then a new external fresh-context rating; no Grade A/new score claim; no push/Ledgerly edits.

**Status:** ✅ Commit C `6ab34305dd757a7e756bb459edea29af6333bd5a`; commit D `docs: record committed-tree LF release zip` is final HEAD (SHA in final report/git log); zip `D:/Github/skills-2026-12-23.zip` sha256 `95037753c6fa53fa978b9d6c84f3717c3a96183161ec43edc2dc58ee92ab0590`; next step fresh kit re-review at D then new external rating; no push.

---

## 2026-12-23 - Round-2 final fixes and two-commit release freeze (commit E)

**Review:** appended final re-review at HEAD `8db2cd5` in `evidence/kit-review-fresh.md`, verdict blocked on R2-07/R2-06 (plus R2-08 Low): the commit-C zip contained docs claiming old commit-A zip numbers/pending status; polish/current metrics were stale; activeContext referenced commit B; zip architecture needed a frozen-source/post-build checksum split. Reviewer append preserved verbatim.

**Actions:**
- R2-06: after doc edits, measured actual current line/byte counts and updated `evidence/kit-polish-2026-12-23.md` plus quoted current metrics in `RATING.md`, `RATING-EVIDENCE.md`, `verification.md` (historical polish-pass values separated from current-at-frozen-commit values; SESSION <20 threshold, no archive).
- R2-08: rewrote `memory-bank/activeContext.md` next step to fresh kit re-review of the final R2 HEAD then new external fresh-context rating; kept current recorded rating external 84.0/B at `f95dfe4` (prior 85/B historical; no Grade A claim).
- R2-07: rewrote `evidence/zip-2026-12-23.md` for the two-commit freeze (frozen source commit E contains final R2 docs; archive built from E committed tree via `git archive` export; size/sha256/integrity/parity recorded in `D:/Github/skills-2026-12-23.zip.sha256` external sidecar in round-3 architecture, stale in-repo checksum file retired; archive cannot contain own checksum). Updated `verification.md` R15/zip section/row/checklist, `RATING.md`, `RATING-EVIDENCE.md`, `HANDOVER.md`, `activeContext.md`, plan/tickets/risks, `kit-polish`/`kit-fixes`; no current doc claims old commit-A numbers or pending zip.
- Commit E is the frozen source; zip built from E committed tree after E; checksum record in commit F; no zip rebuild after F; no push; raw report/review append preserved.

**Verified:** `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py` -> 315 passed, 0 failed (exit 0); `verify_feature.py 2026-12-22-mega-improvement` -> 11 PASS (exit 0); `eval_skills.py --static` -> 66/66; `--outcome` -> 7 passed, 0 failed, 0 pending; `sync-skills.py --check` -> OK; `validate_memory_bank.py .` -> 89 passed, 0 failed; `bash -n` wrappers -> OK; `python -m py_compile` changed scripts -> OK; caches removed; clean status.

**Decisions:**
- [DEC] Two-commit freeze: frozen source commit E; archive built from E committed tree via `git archive` export; checksum/integrity/parity in immediate post-build commit F; archive cannot contain own checksum; no rebuild after F.
- [DEC] Current recorded rating remains external 84.0/B at `f95dfe4`; fresh kit re-review at final HEAD F then new external fresh-context rating; no Grade A/new score claim; no push.

**Status:** ✅ Commit E (this commit; SHA in report/git log) is frozen source; next step build zip from E, record checksum in commit F, fresh re-review at F then new external rating; no push.

---

## 2026-12-23 - Final release zip checksum record (commit F)

**Actions:**
- Built `D:/Github/skills-2026-12-23.zip` from frozen source commit E `c97f5e50df60ccfb6b782e940ed492eb03c6a584` via `git archive --format=tar` export (262 files, no `.git`/caches/zips): 693,546 bytes; 262 entries/files; 19 `SKILL.md`; sha256 `311242d4a85ad04a6e7b272fa3c154d6fa21533a82c2a84d593d5da58fc97ab5`; `unzip -t` no errors; `zipfile.testzip()` None; 0 parity diffs vs E export; only `install.ps1` CRLF per `.gitattributes`; old 2026-12-22 zip untouched.
- Wrote the then-current in-repo checksum record (retired in round-3 integration; external sidecar `D:/Github/skills-2026-12-23.zip.sha256` authoritative); updated `verification.md` R15/zip row/section/checklist and `activeContext.md` to record source commit E and final archive metadata; updated quoted current metrics in `kit-polish-2026-12-23.md`, `RATING.md`, `RATING-EVIDENCE.md`, `verification.md` to final HEAD F values (historical polish-pass values remain separately labeled); committed as commit F (`docs: record final release zip checksum`).
- Zip not rebuilt after commit F; final HEAD F is frozen; no push; raw report/review append preserved.

**Verified:** `unzip -t D:/Github/skills-2026-12-23.zip` -> No errors detected in compressed data (exit 0); `zipfile.testzip()` -> None; 262 entries/files; 693546 bytes; SKILL.md 19; parity diffs 0; sha256 `311242d4a85ad04a6e7b272fa3c154d6fa21533a82c2a84d593d5da58fc97ab5`; `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py` -> 315 passed, 0 failed (exit 0); `verify_feature.py 2026-12-22-mega-improvement` -> 11 PASS (exit 0); `eval_skills.py --static` -> 66/66; `--outcome` -> 7 passed, 0 failed, 0 pending; `sync-skills.py --check` -> OK; `validate_memory_bank.py .` -> 90 passed, 0 failed; `bash -n` wrappers -> OK; `python -m py_compile` -> OK; caches removed; clean status.

**Decisions:**
- [DEC] Two-commit freeze complete: frozen source E `c97f5e50...`, archive built from E, metadata/checksum recorded in commit F outside the archive; no rebuild after F.
- [DEC] Current recorded rating remains external 84.0/B at `f95dfe4`; fresh kit re-review at final HEAD F then new external fresh-context rating; no Grade A/new score claim; no push.

**Status:** ✅ Commit E `c97f5e50df60ccfb6b782e940ed492eb03c6a584`; commit F `docs: record final release zip checksum` is final HEAD (SHA in report/git log); zip `D:/Github/skills-2026-12-23.zip` sha256 `311242d4a85ad04a6e7b272fa3c154d6fa21533a82c2a84d593d5da58fc97ab5`; next step fresh kit re-review at F then new external rating; no push.

---

## 2026-12-23 — External re-rating 86.5/B and round-3 remediation (commit H)

**Objective:** Record the independent external fresh-context re-rating on frozen `4253dd70d087441b4318253f845d10e26ec9e3c2`, preserve the A/B audit artifacts, and integrate its findings/fixes in the kit as commit H without pushing, editing Ledgerly, or altering raw reports/review appends.

**Actions:**
- Recorded current external re-rating **86.5/100 (B)** on frozen `4253dd7` from `evidence/rater/raw-report-2026-12-23-rerating.md` (sha256 `ec9f0974...`; criteria 14/13.5/17/13.5/8.5/8.5/8/3.5; no P0); kept external 84.0/B at `f95dfe4` and plain-agent 85/B at `25a8f63` historical; added rater prompt/metadata `evidence/rater/{prompt,metadata}-2026-12-23-rerating.md` captured from `history://external-rater-2`.
- Updated `RATING.md`, `RATING-EVIDENCE.md`, `README.md`, `README.payload.md`, `pages/skills-pipeline.html`, `HANDOVER.md`, `memory-bank/{projectbrief,master-plan,activeContext}.md` and marked old evidence snapshots (`evidence/live/summary.md`, `evidence/runtime-2026-12-23.md`, `evidence/e2e/ledgerly-summary.md`) as historical with current-evidence links.
- Fixed stale current-state claims for A/B, external rating, release zip and Bash 3.2; documented A/B summary-only auditability/limits and final-commit zip + external sidecar architecture in `evidence/zip-2026-12-23.md`, `verification.md`, `plan.md`, `tickets.md`, `risks.md`; added current-state stale-claim detector, historical snapshot marker check and negative/allowed probes in `scripts/verify.py`.
- Preserved A/B audit artifacts under `evidence/live/artifacts/` (194 files, 2.6 MiB: hidden tests, runner, diffs, per-run outputs/session gzip, harness renders; no secrets/caches) and updated A/B/harness docs with limits; retired the stale in-repo checksum file and pointed docs to external sidecar `D:/Github/skills-2026-12-23.zip.sha256`; updated activeContext/SESSION pointers. Round-3 fixes are integrated in commit H (this commit; SHA in report/git log); final release zip pending fresh final review at H and review append I, to be built from I committed tree with sidecar `D:/Github/skills-2026-12-23.zip.sha256`; no old E archive hash/size claimed current.

**Verified:** `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py` -> **319 passed, 0 failed** (exit 0); `verify_feature.py 2026-12-22-mega-improvement` -> **11 PASS** (exit 0); `eval_skills.py --static` -> **66/66**; `--outcome` -> **7 passed, 0 failed, 0 pending**; `sync-skills.py --check` -> OK; `validate_memory_bank.py .` -> **94 passed, 0 failed**; `bash -n` wrappers -> OK; `python -m py_compile` changed scripts -> OK; caches removed.

**Decisions:**
- [DEC] Current recorded rating is external **86.5/100 (B)** at `4253dd7`; prior 84.0/B (`f95dfe4`) and 85/B (`25a8f63`) historical; no Grade A claim; further external fresh-context rating pending.
- [DEC] Round-3 fixes and A/B audit artifacts integrated in commit H; final release zip must be built from the frozen final commit after fresh final review at H and review append I, with metadata in external sidecar `D:/Github/skills-2026-12-23.zip.sha256`; no in-repo checksum file relied on (stale file deleted). No push/Ledgerly edits.

**Status:** ✅ Round-3 fixes and A/B audit artifacts integrated as commit H (this commit; SHA in report/git log); next step fresh final kit re-review at H, append review as I, build final release zip from I committed tree with external sidecar `D:/Github/skills-2026-12-23.zip.sha256`, freeze at I, then further external fresh-context rating; no push.

---

## 2026-12-23 — Final review append and frozen-tree archive wording

**Objective:** Incorporate the appended final re-review R3-01..R3-03 wording fixes so the current tree truthfully reflects the committed final review append and final release archive architecture, without altering raw reports, review appends, live-ab artifacts, or Ledgerly.

**Actions:**
- Read the appended final re-review at H `571f569` in `evidence/kit-review-fresh.md`; left the appended review and raw reports unedited.
- R3-01: replaced residual A/B `summary-only` and “round-3 remediation being corrected/in progress” wording in `pages/skills-pipeline.html` (rendered + hidden source), `memory-bank/projectbrief.md`, `memory-bank/activeContext.md`, `RATING.md`, `RATING-EVIDENCE.md`, `README.md`, `README.payload.md`, `HANDOVER.md`, `plan.md`, `tickets.md`, `risks.md`, `verification.md`, `evidence/live/summary.md`, `evidence/e2e/ledgerly-summary.md` with current preserved-artifact status under `evidence/live/artifacts/` (194 files, `MANIFEST.md` with sha256, secret scan clean; limits recorded) and corrected stale docs in this tree.
- R3-02: removed self-refuting future/pending references (`pending I`, `review append I`, `fresh final review at H`, `final zip pending`, `sidecar absent`, etc.) from current docs/plan/evidence; current wording states the final review append is committed in this frozen tree, the final release archive is built from this frozen commit tree, SHA-256/size/entries/integrity/parity are in external sidecar `D:/Github/skills-2026-12-23.zip.sha256` outside the archive, and the next step is a new external fresh-context rating.
- R3-03: extended `scripts/verify.py` stale-claim detection for `summary-only`, round-3 remediation-in-progress/being-fixed, and pending final-review/commit-I/final-zip wording; tightened historical scope; expanded current-state scan to plan/tickets/risks/verification and current evidence docs; added 10 R3 negative probes and 5 allowed current/historical probes.
- Updated `evidence/zip-2026-12-23.md`, `evidence/rater/metadata-2026-12-23-rerating.md`, `evidence/kit-polish-2026-12-23.md`, verification rows/sections, this SESSION entry and `memory-bank/logs/2026-12-23.md`; no stale in-repo checksum file relied on.

**Verified:** `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py` -> **321 passed, 0 failed** (exit 0); `verify_feature.py 2026-12-22-mega-improvement` -> **11 PASS** (exit 0); `eval_skills.py --static` -> **66/66**; `--outcome` -> **7 passed, 0 failed, 0 pending**; `sync-skills.py --check` -> OK; `validate_memory_bank.py .` -> **94 passed, 0 failed**; `bash -n` wrappers -> OK; `python -m py_compile` changed scripts -> OK; caches removed.

**Decisions:**
- [DEC] Current recorded rating remains external **86.5/100 (B)** at `4253dd7`; prior 84.0/B (`f95dfe4`) and 85/B (`25a8f63`) historical; no Grade A/new score claim.
- [DEC] Final review append is committed in this frozen tree; final release archive is built from this frozen commit tree with external sidecar `D:/Github/skills-2026-12-23.zip.sha256`; next step is a new external fresh-context rating. No in-repo checksum file relied on.

**Status:** ✅ Final review append and R3-01..R3-03 wording fixes are in this frozen tree; final release archive built from this frozen commit tree with external sidecar metadata; next step is a new external fresh-context rating; no push or Ledgerly edits.

---

## 2026-12-23 — External final rating 88.0/B, raw-answer-backed rerun, Docker proof and round-4 finalization

**Objective:** Apply the independent external fresh-context final rating (88.0/100 B on frozen `eb5e88c`) and integrate the concurrent official raw-answer-backed live trigger rerun and Docker Linux proof into current docs/evidence without commit/push, Ledgerly edits, or altering raw reports/review append/result artifacts.

**Actions:**
- Recorded current external fresh-context final rating **88.0/100 (B)** at `eb5e88cd62ab65ee832e70de16daff6645282687` from `evidence/rater/raw-report-2026-12-23-final.md` (sha256 `9d79b7e4...`; prompt/metadata final alongside; criteria 14/14/17/13.5/8.5/9/8.5/3.5; no P0); prior 86.5/B at `4253dd7`, 84.0/B at `f95dfe4` and 85/B at `25a8f63` historical; no Grade A claim.
- Updated current rating/pointers across README/HANDOVER/RATING/RATING-EVIDENCE/page/plan/tickets/risks/verification/activeContext/bank to 88.0/B; corrected harness counts to 286/294 parsed `<skills>` entries out of 362/370 total rendered bullet lines; extended stale-claim checks/probes (historical/future-wrapped, planned-follow-up, mixed live-completion and Docker-parked contradictions).
- Integrated official raw-answer-backed rerun: 68/68 cases ≥0.5, **203/204 trials**; `implement-pos-en-train` 2/3 (third chose `none`), implement avg 0.92, other 16 skills 1.00; 204 raw JSONL records, 0 parse errors, 0 secrets; gzip sha256 `13c355b9...`, results sha256 `5acce073...`; original 204/204 aggregate-only artifact preserved untouched and no cherry-pick.
- Integrated Docker Linux proof (`evidence/docker-2026-12-23.md`: Docker Desktop 28.4.0, Debian 13, bash 5.2.37, Python 3.11.14; bash -n 6/6, installer 53/0, verification 50/0, static 66/66, feature help; container full verify's 2 failures were the then-missing rerun file, now present).
- Documented 88-rater archive (`7b681d...`, 3,251,954 bytes, 459 entries/files, 19 `SKILL.md`, 0 parity vs `eb5e88c` export) historical/superseded; final release archive rebuilt from this frozen final commit after round-4 fixes with external sidecar `D:/Github/skills-2026-12-23.zip.sha256`. Raw reports/review append untouched; no commit/push/Ledgerly edits.

**Verified:** `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py` -> **322 passed, 0 failed** (exit 0); `verify.py --check docs` -> **76 passed, 0 failed**; `verify_feature.py 2026-12-22-mega-improvement` -> **11 PASS**; `eval_skills.py --static` -> **66/66**; `--outcome` -> **7 passed, 0 failed, 0 pending**; `sync-skills.py --check` -> OK; `validate_memory_bank.py .` -> **100 passed, 0 failed**; `python -m py_compile scripts/verify.py scripts/eval_skills.py` -> OK; `bash -n` wrappers -> OK; caches removed.

**Decisions:**
- [DEC] Current recorded rating is external **88.0/100 (B)** at `eb5e88c`; prior 86.5/B (`4253dd7`), 84.0/B (`f95dfe4`) and 85/B (`25a8f63`) historical; no Grade A/new score claim until a fresh-context rating of the corrected final tree.
- [DEC] Both live runs reported honestly: original 204/204 aggregate-only preserved historical; official raw-answer-backed rerun 203/204 with implement 2/3 and 204 raw JSONL records; no cherry-pick. Docker Linux proved; macOS, remote CI, live Codex/AntiGravity and human manual checks remain parked.

**Status:** ✅ Round-4 finalization applied in this tree (uncommitted); final archive rebuild/sidecar architecture documented; next step new external fresh-context rating of corrected final tree; no commit, no push.

---

## 2026-12-23 — Round-4 integration (J), R4-03 fix and final freeze K

**Actions:**
- Committed round-4 evidence/docs as commit J (raw-answer-backed rerun: 204 JSONL records, 68 cases, 203/204 passed, 0 parse errors; Docker Linux proof; external final 88.0/B report at `eb5e88c`; prior raw reports untouched).
- R4-03: added `LIVE_CONTRADICTION_RE` to `scripts/verify.py` live/current checks with recorded-but-never negative probes and allowed truthful probes; documented red/green in `evidence/kit-fixes-2026-12-23.md`.
- R4-02: refreshed `evidence/e2e/ledgerly-plans/plan.md` from new Ledgerly HEAD `49c3cc0e887b6f1645d3e624f6ae221c31c6cede` (`docs: correct stale plan re-review status`); verified 24/24 plan files, 3/3 docs subset and generated `verify-ledgerly/SKILL.md` byte-identical to the new Ledgerly HEAD; updated current-state Ledgerly references from `43c208c` to `49c3cc0` (historical closure references retained).
- Included the appended round-4 reviewer review in `evidence/kit-review-fresh.md` (preserved verbatim; raw reports untouched).
- Final archive architecture: archive built from this frozen commit K committed tree; exact SHA-256/size/entries/SKILL.md/integrity/parity recorded in external sidecar `D:/Github/skills-2026-12-23.zip.sha256` outside the archive; old `7b681d` archive is historical/superseded only. No push; no Ledgerly edits.

**Verified:** `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py` -> **322 passed, 0 failed** (exit 0); `verify.py --check docs` -> **76 passed, 0 failed**; `verify_feature.py 2026-12-22-mega-improvement` -> **11 PASS**; `eval_skills.py --static` -> **66/66**; `--outcome` -> **7 passed, 0 failed, 0 pending**; `sync-skills.py --check` -> OK; `validate_memory_bank.py .` -> **100 passed, 0 failed**; `bash -n` wrappers -> OK; `py_compile` -> OK; caches removed. Ledgerly read-only at `49c3cc0e` clean: `check.py` 60 tests OK, 10/10 feature gates PASS, payload static 48/48, outcome 7/0/0, bank 31/0.

**Decisions:**
- [DEC] Current recorded rating remains external **88.0/100 (B)** at `eb5e88c`; prior 86.5/B (`4253dd7`), 84.0/B (`f95dfe4`) and 85/B (`25a8f63`) historical; no Grade A/new rating claim for the corrected tree until a new external fresh-context rating.
- [DEC] Final archive built from this frozen commit K committed tree with external sidecar `D:/Github/skills-2026-12-23.zip.sha256`; no rebuild after K; no push.

**Status:** ✅ Frozen at commit K (this commit; SHA in git log/report); final archive built from K committed tree with sidecar outside repo; next step new external fresh-context rating on frozen K + archive/sidecar; no push.

---

## 2026-12-23 — External verdict 85.5/B, round-5 fixes and authoritative real-menu eval

**Objective:** Record the independent external fresh-context verdict 85.5/B at frozen K `ecff964`, integrate round-5 corrections and the authoritative real-menu live trigger run without changing the recorded rating. No commit/push; no Ledgerly edits; raw reports untouched.

**Actions:**
- Recorded current verdict **85.5/100 (B)** at K `ecff964` (`evidence/rater/{prompt,metadata,raw-report}-2026-12-23-verdict.md`, raw sha256 `dfe44702...`; prior 88.0/B at `eb5e88c`, 86.5/B at `4253dd7`, 84.0/B at `f95dfe4`, 85/B at `25a8f63` historical); no Grade A/new rating claim.
- Integrated authoritative real-menu eval: `evals/results-live-2026-12-23-realmodel.md` (sha256 `82c1ce32...`), `evidence/live/{real-menu-2026-12-23.md,results-live-2026-12-23-realmodel.md,raw-live-realmodel-2026-12-23.jsonl.gz}` (raw sha `f252bc7f...`): 8 model-invocable skills, **32/32 cases ≥0.5, 96/96 trials**, all 8 avg 1.00, 0 parse errors/secrets, 36 manual-only cases skipped for 9 `disable-model-invocation: true` command-driven skills. Earlier 68-case runs remain synthetic-menu historical (204/204 aggregate-only, 203/204 raw rerun).
- Updated README/README.payload/HANDOVER/RATING/RATING-EVIDENCE/evals README, activeContext/projectbrief/master-plan, plan/tickets/risks/verification, evidence summaries and zip architecture notes; fixed stale-claim detector false-positive on `85.5`; preserved raw reports and review append.
- Archived oldest SESSION entries to `memory-bank/archive/sessions-2026.md`, keeping latest 10; appended this round-5 entry; activeContext current pointers updated.

**Verified:** `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py` -> **322 passed, 0 failed** (exit 0; F1-F11); `verify.py --check docs` -> **76 passed, 0 failed**; `--check closure` -> **14 passed, 0 failed**; `eval_skills.py --static` -> **66/66**; `--outcome` -> **7 passed, 0 failed, 0 pending**; `sync-skills.py --check` -> OK (17 skills, 2 sources, 17 overrides, 0 pending pins); `validate_memory_bank.py .` -> **105 passed, 0 failed**; `verify_feature.py 2026-12-22-mega-improvement` -> **11 PASS**; `python -m py_compile scripts/verify.py scripts/eval_skills.py install.py` -> OK; `bash -n install.sh scripts/verify.sh scripts/eval-skills.sh scripts/verify-feature.sh scripts/find_python.sh` -> 5/5 OK.

**Decisions:**
- [DEC] Current recorded rating remains **85.5/B** at K `ecff964`; real-menu integration is evidence, not a self-assigned new rating.
- [DEC] Manual-only skills are command-driven; real-menu run is authoritative for auto-trigger on the 8 model-invocable skills.
- [DEC] No commit/push; no Ledgerly edits; parked items unchanged.

**Status:** ✅ Round-5 and real-menu integration applied in this uncommitted tree; checks green; next step final fresh-context review then new external rating; no commit/push.

---

## 2026-12-23 — Round-5 committed at L; explainer page, rating detector and SESSION correction

**Objective:** Correct the current-state wording at committed HEAD L `dabdd975b110b2810d5e2be429416d430ba1bce4`, update the stale explainer page, strengthen stale-rating detection, and record honest next steps without rewriting history. No commit/push; no Ledgerly edits; reviewer append untouched.

**Actions:**
- R5-01: updated `pages/skills-pipeline.html` rendered body and hidden `am-source` textarea to current **85.5/100 (B)** at frozen tree K `ecff964681c5be5cd6f034bd7337085ad0d9b912`; prior 88.0/86.5/84.0/85/B clearly historical; added authoritative real-menu evidence (8 model-invocable skills, 32/32 cases ≥0.5, 96/96 trials, 36 manual-only cases skipped for 9 command-driven `disable-model-invocation: true` skills; earlier 68-case runs synthetic-menu historical), Ledgerly current HEAD `49c3cc0`, final archive architecture commit M + external sidecar `D:/Github/skills-2026-12-23.zip.sha256`, and current parked list; removed old current 88.0/B and old zip numbers.
- R5-02: extended `STALE_CURRENT_RATING_RE` stale-current claims for old 84/85/86.5/88 values (including page text), added page/current RATING consistency check and negative/allowed probes.
- R5-03: appended this current-state correction to SESSION and log; round-5 fixes are committed in this frozen tree (commit M); the round-5 final review append is committed in this frozen tree; final release archive is built from this frozen final commit (M) tree with checksum/size/entries/integrity/parity in external sidecar `D:/Github/skills-2026-12-23.zip.sha256`; next step new external fresh-context rating; current rating remains 85.5/B at K.
- Updated current docs next-step references to the frozen final tree M and external sidecar; did not edit raw reports, reviewer append, or Ledgerly.

**Verified:** `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py` -> **325 passed, 0 failed** (exit 0; F1-F11); `verify.py --check docs` -> **79 passed, 0 failed**; `--check closure` -> **14 passed, 0 failed**; `eval_skills.py --static` -> **66/66**; `--outcome` -> **7 passed, 0 failed, 0 pending**; `sync-skills.py --check` -> OK (17 skills, 2 sources, 17 overrides, 0 pending pins); `validate_memory_bank.py .` -> **105 passed, 0 failed**; `verify_feature.py 2026-12-22-mega-improvement` -> **11 PASS**; `python -m py_compile scripts/verify.py scripts/eval_skills.py install.py` -> OK; `bash -n` on 5 shell wrappers -> OK.

**Decisions:**
- [DEC] Current recorded rating remains **85.5/B** at K `ecff964`; round-5 fixes and the final review append are committed in this frozen tree (commit M); final release archive is built from this frozen final commit (M) tree with external sidecar; new external rating next.
- [DEC] Manual-only skills are command-driven, not claimed auto-triggered.
- [DEC] SESSION has 11 entries (<20); no archive of the new correction needed. No commit/push; no Ledgerly edits.

**Status:** ✅ R5-01/02/03 fixes and the round-5 final review append are committed in this frozen final tree (commit M); final release archive is built from this frozen final commit (M) tree with external sidecar `D:/Github/skills-2026-12-23.zip.sha256`; next step new external fresh-context rating; no push.

---

## 2026-12-23 — External 87.0/B verdict at M; round-6 docs, provenance and second-model real-menu integration

**Objective:** Record the independent external fresh-context verdict **87.0/100 (B)** at frozen snapshot M `45fe1bc51ee4d6998d0243859bbc9c95a97c89a8`, integrate prompt/metadata, fix F-07/F-08/F-01 wording, and integrate post-verdict provenance and second-model real-menu evidence without editing raw files or committing/pushing. No Ledgerly edits; prior ratings historical; no Grade A claim.

**Actions:**
- Recorded current rating 87.0/B at M (`evidence/rater/raw-report-2026-12-23-final-verdict.md`, raw sha256 `59ef7cc8...`; prompt `prompt-2026-12-23-final-verdict.md`, metadata `metadata-2026-12-23-final-verdict.md`; criteria W13.5/I14/V17.5/S13.5/C8/Cont8.5/Docs8.5/Eval3.5); prior 85.5/B at K `ecff964`, 88.0/B at `eb5e88c`, 86.5/B at `4253dd7`, 84.0/B at `f95dfe4`, plain-agent 85/B at `25a8f63` retained historical. Updated `RATING.md`, `RATING-EVIDENCE.md`, README/HANDOVER/payload/evals README/page/bank/plan/tickets/risks/verification summaries.
- F-07 harness wording fixed: **286/294** parsed `<skills>` entries; **362/370** rendered `- ` bullet lines in the skill-listing section excluding 3 preamble rule bullets (total **365/373**), verified from `render-{control,kit}.txt.gz`; updated harness doc, artifacts MANIFEST and summaries. F-08 date wording fixed: upstream snapshot 2026-12-22 vs release/validation 2026-12-23 in README/HANDOVER/MANIFEST/NOTICE.
- Final architecture wording: stopped naming M as frozen final tree; final release archive is built from this final post-round-6 frozen commit tree with external sidecar `D:/Github/skills-2026-12-23.zip.sha256`; M archive `ee79d925...` (3,343,790 bytes, 475 entries/files, 19 SKILL.md) is historical/superseded; review chain is recorded in `evidence/kit-review-fresh.md`; next step new external fresh-context rating.
- Post-verdict provenance integrated: `evidence/provenance-2026-12-23.md` — `mattpocock/skills` pinned `6634aff3...` verified online HTTP 200, 16/16 upstream tree hashes and 16/16 SKILL.md body hashes match `sources.lock.json`, local 17/17 body hashes match; `wedsamuel1230/hook` `7c437cee...` private/inaccessible anonymously (API/raw 404, anonymous git auth required, token unset), 1/17 remains credentialed; partial independent provenance, no full claim.
- Second-model real-menu integrated: `evals/results-live-2026-12-23-realmodel-copilot.md` (sha256 `8fc4fd06...`), `evidence/live/real-menu-copilot-2026-12-23.md`, raw gzip `evidence/live/raw-live-realmodel-copilot-2026-12-23.jsonl.gz` (sha256 `30ca64b5...`): `github-copilot/gpt-4o-mini`, 32 cases ×3=96 trials, 27/32 cases ≥0.5, 69/96 trials passed; 27 provider HTTP 400 prompt-token-limit failures (12,288 cap; prompts 23,905–24,902), all 69 completed trials correct, 36 manual-only skipped, 0 secrets; provider-limited lower bound, real-menu mechanics demonstrated on two models, no clean capability claim.
- Updated stale-claim detector/tests: old 84/85/85.5/86.5/88 current ratings flagged, current 87.0 allowed, page consistency check updated for M/87.0 and final post-round-6 architecture; added round-6 raw/results/provenance artifact existence checks. Red/green: docs 79/1 then 80/0; full expected 326/0 after final gate.
- SESSION entries now 12 (<20), archive remains 11 older entries; no new archive needed. No commit/push; raw evidence files and reviewer append untouched.

**Verified:** `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py` -> **326 passed, 0 failed** (exit 0; F1-F11); `verify.py --check docs` -> **80 passed, 0 failed**; `--check closure` -> **14 passed, 0 failed**; `eval_skills.py --static` -> **66/66**; `--outcome` -> **7 passed, 0 failed, 0 pending**; `sync-skills.py --check` -> OK (17 skills, 2 sources, 17 overrides, 0 pending pins); `validate_memory_bank.py .` -> **111 passed, 0 failed**; `verify_feature.py 2026-12-22-mega-improvement` -> **11 PASS**; `python -m py_compile scripts/verify.py scripts/eval_skills.py install.py` -> OK; `bash -n` on 5 wrappers -> OK.

**Decisions:**
- [DEC] Current recorded rating remains **87.0/B** at M `45fe1bc`; prior ratings historical; no Grade A claim.
- [DEC] Provenance is partial independent (16/17 online; hook private/blocked); second-model real-menu is provider-limited lower bound (27/32 cases, 69/96 trials; 69/69 completed correct).
- [DEC] Review chain is recorded in `evidence/kit-review-fresh.md`; final release archive is built from this final post-round-6 frozen commit tree with external sidecar; next step new external fresh-context rating. No commit/push; no Ledgerly edits.

**Status:** ✅ Round-6 docs/evidence integration applied; review chain in `evidence/kit-review-fresh.md`; final release archive built from this final post-round-6 frozen commit tree with external sidecar; checks green; next step new external fresh-context rating; no push.

---
