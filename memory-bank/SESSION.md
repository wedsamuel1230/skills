# Session Log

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

## 2026-12-23 — Round-7 evidence integration: GLM-5.4 real-menu and implement-spec exercise

**Objective:** Integrate the two new round-7 post-rating artifacts (second strong-model real-menu `opencode-go/glm-5.4` and temp-clone `implement-spec` exercise) into kit docs, evidence, verification and bank while keeping P as the rated tree at 85.0/B and leaving raw artifacts/Ledgerly unedited; no push.

**Actions:**
- Integrated **GLM-5.4 full real-menu**: `evals/results-live-2026-12-23-realmodel-glm-5.4.md` (8934 B, sha256 `13d6405a2f72191a6485e0e480f59d40fb14bb74e05d1f36919a63327be9a78b`; evidence copy same), `evidence/live/real-menu-glm-5.4-2026-12-23.md`, raw gzip `evidence/live/raw-live-realmodel-glm-5.4-2026-12-23.jsonl.gz` (5628 B, sha256 `9ec913428e115244f8fcc87a77b4f27dfcf47f309e55b818847be7fd45f35ed5`; 96 records/32 cases×3): 32/32 cases ≥0.5, **95/96 trials**, 0 errors/parse/`?`/timeouts, 36 manual-only skipped; one false-positive negative `memory-bank-management-neg-en-train` trial 3 chose `memory-bank-management` (case 2/3; memory-bank-management avg 0.92, other 7 skills 1.00); two strong models now 32/32 cases (DeepSeek 96/96; GLM 95/96); still synthetic 8-skill menu/single prompt. Integrated references into README/HANDOVER/README.payload/evals README/RATING-EVIDENCE/plan/tickets/risks/verification/activeContext/docs/evidence-history.
- Integrated **implement-spec exercise** PASS (`evidence/implement-spec-2026-12-23.md`, raw unedited): temp Ledgerly baseline clone (`4174309`), branch `exercise/implement-spec`, T1→T2 vertical graph, two fresh `omp` sessions (`01a2a0ca...` T1 commit `7e7405e`/merge `10a3e1b`; `01a2a0cb...` T2 commit `492424c`/merge `00f5b77`), baseline 39 tests → T1 41 tests/15-15 contract → T2/final 44 tests/46-46 contract + `check.py` OK; closes exercise gap on temp clone only, not production Ledgerly; tracker/PR/code-review-agent steps skipped as recorded. Integrated into README/HANDOVER/evals README/RATING-EVIDENCE/plan/tickets/risks/verification (R11/R13/R14 + R18)/activeContext/docs/evidence-history/SESSION-INDEX.
- Extended `scripts/verify.py` checks for round-7 artifacts (existence, 8934/5628 byte sizes, recorded SHA-256, docs references/honesty, GLM-96/96 overclaim probe) and updated SESSION-INDEX to 13 current + 11 archived; current rating remains 85.0/B at P (rater-6), next external fresh-context rating follows this final frozen tree; no Grade A/new rating claim.
- Updated `evidence/docs-trim-2026-12-23.md` with round-7 integration/metrics/checks; raw files (GLM results/raw/report, implement-spec evidence, rater reports, review appends) untouched; no Ledgerly edits.

**Verified:** `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py` -> **342 passed, 0 failed** (exit 0; F1-F11); `verify.py --check docs` -> **96/0**; `--check closure` -> **14/0**; `--check context` -> **14/0**; `verify_feature.py 2026-12-22-mega-improvement` -> **F1-F11 PASS**; `eval_skills.py --static` -> **66/66**; `--outcome` -> **7/0/0**; `sync-skills.py --check` -> OK (17 skills, 2 sources, 17 overrides, 0 pending pins); `validate_memory_bank.py .` -> **118/0**; `bash -n` wrappers 5/5 OK; `python -m py_compile` install.py + 7 scripts OK; no caches. Raw gzip re-parsed: 96 records/32 cases, 0 errors, 95 passed, one `memory-bank-management-neg-en-train` trial 3 false-positive; raw gzip/results SHA-256 match recorded values.

**Decisions:**
- [DEC] Current recorded rating remains **85.0/B at P**; GLM-5.4 real-menu and implement-spec exercise are post-rating round-7 evidence, not a self-assigned new rating; no Grade A claim.
- [DEC] Two strong models now 32/32 real-menu cases (GLM 95/96, one false positive), but still synthetic menu/single prompt; limits recorded; no 96/96 claim for GLM.
- [DEC] implement-spec exercise is bounded temp-clone evidence (not production Ledgerly; tracker/PR/code-review-agent skipped); no overclaim.
- [DEC] No push; raw reports/evidence and Ledgerly untouched.

**Status:** ✅ Round-7 evidence integrated in this tree; SESSION 13 entries (<20; index updated, no archive needed); checks green; P remains rated tree at 85.0/B; next external fresh-context rating follows this final frozen tree; no push.

---

## 2026-12-23 — External 87.0/B at R; round-8 archive-doc and project-table fixes

**Objective:** Record independent external fresh-context verdict **87.0/100 (B)** at frozen commit R `cd6f05b2af4e756bba2c5ae382244d5e8f006d6f`, capture prompt/metadata, fix rater-7 F-01/F-02 (generic archive wording + stale-archive checks; README standalone project vs payload command paths), and update docs/checks without editing raw reports or Ledgerly; no commit/push.

**Actions:**
- Recorded current rating 87.0/B at R (`evidence/rater/raw-report-2026-12-23-final-verdict-2.md`, sha256 `38046bd8e51cf4da28d458165b109503505220a03e34765854bd0a8a8b95d59f`; prompt/metadata `prompt-2026-12-23-final-verdict-2.md`/`metadata-2026-12-23-final-verdict-2.md`; criteria W13.5/I14/V17.5/S13.5/C8.5/Cont8.5/Docs8.0/Eval3.5; high confidence ~0.85; no P0). Prior ratings (85.0/B at P, 87.0/B at M, 85.5/B at K, 88.0/B, 86.5/B, 84.0/B, plain-agent 85/B) labeled historical; R remains rated tree; next external fresh-context rating after final frozen tree; no Grade A claim.
- F-01 archive-doc fix: current docs (`RATING*`, README/HANDOVER/payload, page, activeContext, projectbrief/master-plan, plan/tickets/risks/verification, zip evidence) now use generic "final frozen commit tree + external sidecar `D:/Github/skills-2026-12-23.zip.sha256`" wording; concrete archive hash/size/entry-count claims removed from current docs (historical/raw reports remain); final archive exact metadata only in external sidecar.
- F-02 README fix: standalone `--target project` writes 17 skills + 10 wrappers in `.agents/skills/` and 10 raw commands in `.agents/commands/` (no `.opencode/commands/`); `--target project --payload` writes 17 bundled skills and 10 commands in `.opencode/commands/` + `.agents/commands/`. Corrected README table and HANDOVER notes; installer behavior verified in temp; docs/installer checks added.
- `scripts/verify.py`: current 87/B at R and old 85/P, 87/M current claims handled; archive stale-claim helper/probes (old P/R hashes/size/entries) added; README project-row helper/probes added; rater-7 raw/prompt/metadata existence + raw sha256 check added; page expectation updated; SESSION-INDEX expects 14 current + 11 archived.
- Updated docs-trim metrics to actual post-edit sizes; all current docs aligned; no extra archive. Raw reports/review appends/Ledgerly untouched.

**Verified:** `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py` -> passed, 0 failed (counts recorded in `evidence/kit-fixes-2026-12-23.md`); `verify.py --check docs`/`--check closure`/`--check context`/`--check mechanisms` -> passed; `eval_skills.py --static` -> 66/66; `--outcome` -> 7 passed, 0 failed, 0 pending; `sync-skills.py --check` -> OK; `validate_memory_bank.py .` -> passed; `bash -n` wrappers OK; `py_compile` OK.

**Decisions:**
- [DEC] Current recorded rating is **87.0/B at R `cd6f05b`**; prior ratings historical; no Grade A claim.
- [DEC] Rater-7 F-01/F-02 are fixed post-R in this tree and not self-scored; final archive metadata is external-sidecar-only; standalone project vs payload command paths verified.
- [DEC] No commit/push; raw reports/review appends/Ledgerly untouched; parked items unchanged.

**Status:** ✅ Round-8 post-R fixes and R rating record applied; checks green; next external fresh-context rating follows this final frozen tree; no push.

---

## 2026-12-23 — Round-8 skill-following A/B artifact integration

**Objective:** Integrate the new post-R `evidence/live/skill-following-ab-2026-12-23.md` + `evidence/live/skill-following/` artifact into docs/verification/activeContext/SESSION-INDEX/SESSION/log/README/HANDOVER/evals README/RATING-EVIDENCE/plan/tickets/risks/docs histories and add artifact/link/honesty checks; raw files untouched; no commit/push; no rating change.

**Actions:**
- Verified artifact: report sha256 `962bc29ccdf465cf41984d4faf1c980fe2643c6910a55cdb50e3b64b441c3897`; 89 files/1,449,381 bytes under `evidence/live/skill-following/`; prereg sha `6f228664...`, results sha `d129aaa4...`, grader `c5090f38...`, prompt `11871df7...`, runner `39d7b044...`; 6 raw session gz present. Summary: 2 arms×3 trials, Ledgerly `4174309`, `omp/19.8.9`/DeepSeek control 0-skill home vs kit payload/17 skills; all 6 exit 0, no edits; pre-registered rubric (not changed) overall **control 0/3 vs kit 0/3 (null, 0.0 lift)** because neither emitted literal `Round 1`; subchecks ≥4 numbered questions/recommendation blocks kit 3/3 vs control 0/3, waits/no Round2 0/3 both, no edits 3/3 both; kit read `skill://grilling` 3/3, control read omp-bundled `skill://grill-me` 3/3 (control not skill-free). Limits: single model, one task, n=3, structural regex rubric, control adjacent bundled skill; no general/capability lift claim; current rating remains 87.0/B at R.
- Updated `README.md`, `HANDOVER.md`, `evals/README.md`, `RATING-EVIDENCE.md`, `memory-bank/activeContext.md`, `memory-bank/SESSION-INDEX.md`, `memory-bank/SESSION.md`, `memory-bank/logs/2026-12-23.md`, plan/tickets/risks/verification, `docs/evidence-history.md`, `docs/rating-history.md`; docs keep report/artifact references, null-lift wording and limits; no rating change.
- Extended `scripts/verify.py`: hash checks for report/core files/6 raw session gz; 89 files/1,449,381 bytes/no-cache check; required-doc reference check; honest-summary token check (0/3, 0.0, null, `skill://grill-me`, `skill://grilling`, pre-registered/not changed, single model, n=3, structural regex); overclaim negative/allowed probe; SESSION-INDEX expects 15 current entries.
- Raw artifact files, rater reports, review appends and Ledgerly untouched; no commit/push.

**Verified:** `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py` -> **356 passed, 0 failed** (exit 0; F1-F11); `--check docs` **109/0**, `--check closure` **14/0**, `--check context` **14/0**, `--check mechanisms` **41/0**, `--check installer` **54/0**; `eval_skills.py --static` **66/66**; `--outcome` **7 passed, 0 failed, 0 pending**; `sync-skills.py --check` OK; `validate_memory_bank.py .` **130/0**; `bash -n` wrappers OK; `py_compile` OK; no caches.

**Decisions:**
- [DEC] Current recorded rating remains **87.0/B at R**; skill-following A/B is post-R evidence only, no rating change, no general/capability lift claim.
- [DEC] Rubric is pre-registered and unchanged; overall result is null 0/3 vs 0/3 despite kit arm structural subcheck gains; limits recorded.
- [DEC] No commit/push; raw files/rater reports/review appends/Ledgerly untouched.

**Status:** ✅ Round-8 skill-following A/B artifact integrated; docs/checks green; no cache; no commit/push.

---

## 2026-12-23 — Round-9 external rater-8 88.5/B at T and post-T fixes

**Objective:** Record rater-8 external verdict at frozen commit T `00655c01ae657267f1864c98f11d1e4e5fcc29c0` (88.5/B), preserve raw report/prompt/metadata, fix R8-02 stale `kit-fixes` current gate block and R8-03 loose harness bullet wording, update current docs/rating/evidence; no commit/push; raw reports/review appends/Ledgerly untouched; no paid calls.

**Actions:**
- Verified rater-8 raw report `evidence/rater/raw-report-2026-12-23-final-verdict-3.md` (20,059 B sha256 `5ec4d6aa897a1908354d36c46a4088494f075d08a37344cec43b9ad315ffbdf1`); session `external-rater-8` one turn/113 records; created prompt/metadata `final-verdict-3` from `history://external-rater-8`; criteria W14.0/I14.0/V17.5/S13.5/C8.5/Cont9.0/Docs8.5/Eval3.5; high confidence ~0.85; no P0; no Grade A claim.
- Updated current docs/rating/evidence to 88.5/B at T: README, README.payload, HANDOVER, RATING, RATING-EVIDENCE, evals/README, activeContext, projectbrief, master-plan, plan/tickets/risks/verification, docs histories, page (rendered + hidden source), SESSION-INDEX, logs; historical R 87/P 85/R-M etc labelled; archive generic sidecar.
- R8-02 fixed: removed stale current gate block from kit-fixes Round-8, replaced with pointer to current run/latest SESSION; added `stale_kit_fixes_gate_problems` check/probes. R8-03 fixed: precise full-render minus 3 preamble wording in harness/MANIFEST/summaries/runtime/evals README/page/docs; added `stale_harness_wording_problems` check/probes. MANIFEST rows updated -> new sha256 `8335ea2b606271ad7f440746e695153dd3089ac6375d38d1dbd370f7ac597afb` (194 files); current citations updated; old hashes historical in raw reports/review appends.
- Added rater-8 artifact/hash/size + doc token check (88.5, 5ec4d6aa), updated rating stale detector (old 87 R/M/P current flagged; 88.5/T allowed), page expectations, SESSION-INDEX 16 current + 11 archived, probes.
- Raw reports/review appends/Ledgerly untouched; no commit/push.

**Verified:** `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py` -> **363 passed, 0 failed** (exit 0; F1-F11); `--check docs` **116 passed, 0 failed**; `--check closure` **14/0**; `--check context` **14/0**; `--check mechanisms` **41/0**; `--check installer` **54/0**; `eval_skills.py --static` **66/66**; `--outcome` **7 passed, 0 failed, 0 pending**; `sync-skills.py --check` OK; `validate_memory_bank.py .` **148/0**; `bash -n` wrappers OK; `py_compile` OK; no caches.

**Decisions:**
- [DEC] Current recorded rating is **88.5/B at T `00655c0`**; prior R/P/M etc historical; no Grade A claim; post-T R8-02/R8-03 fixes not self-scored.
- [DEC] Current manifest hash `8335ea2b...`; old `bdb2714f...` historical in raw reports/review appends.
- [DEC] No commit/push; raw reports/review appends/Ledgerly untouched; parked items unchanged.

**Status:** ✅ Round-9 rater-8 verdict and R8-02/R8-03 fixes integrated; checks green; no cache/commit/push.

---

## 2026-12-23 — Round-10 artifact integration (provenance/hook diff, implement-spec artifacts, skill-following follow-up 2)

**Objective:** Integrate the three new post-T artifacts without changing the current rating (**88.5/B at T**; no new external rating): provenance/hook local-fork update, preserved implement-spec artifacts + updated report, and skill-following follow-up 2 primary+caveat report; kit repo only; raw reports/artifacts/Ledgerly untouched; no commit/push.

**Actions:**
- **Provenance/hook diff:** `evidence/provenance-2026-12-23.md` + `evidence/hook-upstream-diff-2026-12-23.md` — **17/17 commits/folder trees verified online** (16 `mattpocock/skills` + private `wedsamuel1230/hook` commit/root tree `18f8bb67...`/folder tree `f0977256...` via existing authenticated `gh`, no credentials recorded); **16/17 upstream-identical bodies**; `memory-bank-management` intentional local fork Option B: 6 shared content diffs (`SKILL.md`, `references/file-formats.md`, `references/lifecycle-hooks.md`, `scripts/archive_sessions.py`, `scripts/distill_lessons.py`, `templates/SESSION.md`), 17 CRLF/LF-only, local preserved `LICENSE`/`agents/openai.yaml`, upstream 4 committed `.pyc`, both absent `templates.obsidian/`; local fixes missing scripts/behavior; `body_sha256` local snapshot; `sync-skills.py --check` offline/local-only. Updated NOTICE/MANIFEST/README/README.payload/RATING/RATING-EVIDENCE/verification/tickets/risks/activeContext/docs histories/HANDOVER/etc; link hook diff.
- **Implement-spec artifacts:** `evidence/implement-spec/` 38 files/678,598 B incl `MANIFEST.md` sha256 `9c2bee77...` + 37 preserved artifacts (raw session JSONLs/change logs, prompts, prereg/briefs, contract test, patches, git logs, gate outputs); report `evidence/implement-spec-2026-12-23.md` sha256 `cc3e790d...`; temp-clone exercise PASS 44 tests/46-46 contract/`check.py` OK, not production; tracker/PR/code-review skipped. Integrated references/checks into docs/evidence/verification.
- **Skill-following follow-up 2:** `evidence/live/skill-following-ab-2-2026-12-23.md` sha256 `91bc0fc0...`; `evidence/live/skill-following-2/` 89 files/1,122,448 B (prereg `e7e782e3...`, prompt `5a0830d6...`, grader `457da7e9...`, runner `1a26cb95...`, results `d8459206...`; 6 raw session gz). Pre-registered primary (a+b+c+d) **control 0/3 vs kit 3/3 (+100 pp)**; full (a–e) **control 0/3 vs kit 2/3 (+66.7 pp)**; all 6 exit 0/no edits/one round; kit `skill://grilling` 3/3, control bundled `skill://grill-me` 3/3; **caveat** control-t1/t3 wrote 10/9 bold-numbered questions not matched by pre-registered marker regex; post-hoc descriptive sensitivity ~2/3 control primary (~+33 pp), not primary grade; single model/task/n=3/structural regex/adjacent control skill; no general/task-outcome lift claim. First A/B remains historical/null under old rubric.
- **Checks:** `scripts/verify.py` adds provenance docs checks (17/17, 16/17, local fork, `body_sha256`, hook diff), provenance/hook-diff size+sha256, implement-spec directory 38/678,598 B + MANIFEST 37 rows/668,375 B + report hash/size, skill-following-2 dir 89/1,122,448 B + core/session hashes + JSON aggregates + primary/caveat/report docs checks + overclaim helper/probe; updated SESSION-INDEX check to 17 current; docs-trim metrics refreshed.
- Raw reports/artifacts/Ledgerly untouched; no commit/push.

**Verified:** `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py` -> **378 passed, 0 failed** (exit 0; F1-F11 PASS); `--check docs` **131/0**; `--check closure` **14/0**; `--check context` **14/0**; `--check mechanisms` **41/0**; `--check installer` **54/0**; `eval_skills.py --static` **66/66**; `--outcome` **7 passed, 0 failed, 0 pending**; `sync-skills.py --check` OK; `validate_memory_bank.py .` **149/0**; `bash -n` wrappers OK; `py_compile` OK; no caches.

**Decisions:**
- [DEC] Current recorded rating remains **88.5/B at T `00655c0`**; post-T artifact integration is not self-scored and adds no external rating; next external fresh-context rating follows this final frozen tree; no Grade A claim.
- [DEC] Provenance is 17/17 commits/trees verified with 16/17 upstream-identical bodies; hook is an intentional local fork documented Option B (NOTICE/MANIFEST/README + hook diff); `body_sha256` local snapshot; sync check offline/local-only.
- [DEC] Implement-spec artifacts are preserved and auditable but remain a bounded temp-clone exercise, not production Ledgerly; skill-following follow-up 2 records primary pre-registered result plus marker-formatting caveat/post-hoc sensitivity and makes no general/task-outcome lift claim.
- [DEC] Raw reports/artifacts/review appends/Ledgerly untouched; no commit/push; parked items unchanged.

**Status:** ✅ Round-10 artifacts integrated; docs/checks green; no cache/commit/push.

---

## 2026-12-23 — Post-W rater-9 record, F-01/F-02 fixes and docs/context economy trim

**Objective:** Record current rater-9 **86.0/B at W `8b0644e4c36b2bbd1e4df3b60e2322a7278adbc4`** (raw `evidence/rater/raw-report-2026-12-23-final-verdict-4.md`, 25,711 B sha256 `d1f5da11...`) replacing stale current 88.5/T and old R/M/P pointers; fix F-01 stale sensor/context counts and F-02 upstream `uv run`/`templates.obsidian/` divergence documentation; reduce default recovery/doc bloat while preserving evidence/history; no commit/push.

**Actions:**
- Recorded current 86.0/B at W across README/HANDOVER/RATING/RATING-EVIDENCE/evals README/activeContext/projectbrief/master-plan/plan/tickets/risks/verification/docs histories/page/SESSION-INDEX; historical T/R/P/M/K etc moved to `docs/{rating-history,evidence-history}.md`; archive metadata stays generic with external sidecar; rater-9 raw/prompt/metadata preserved.
- Context trim: rewrote activeContext to 1,921 B/23 lines with validator headings; compact SESSION-INDEX (18 current + 11 archived; latest rater pointer rater-9 `final-verdict-4`); updated fast-path recovery in RULES/PIPELINE/playbooks/HANDOVER/README/memory-bank README; trimmed README/RATING/RATING-EVIDENCE/HANDOVER while keeping links/evidence.
- F-02: NOTICE/README document `memory-bank-management` upstream `uv run scripts/...` and missing `templates.obsidian/` divergence; 16 Matt bodies copied verbatim, kit never auto-runs skill scripts, own scripts stdlib-only; provenance 17/17 commits/folder trees verified online, 16/17 upstream-identical bodies, hook intentional local fork.
- F-01: replaced stale current sensor counts with pointers to latest SESSION Verified/command output; verify.py checks updated for rater-9 86/W/hash, stale rating/pointer detection (86 allowed; old 88.5/T and earlier current claims flagged), session index 18/11, installer guard docs, provenance/e2e, page tokens; probes updated.
- Fixed docs check regressions: activeContext required headings, RATING Rated commit line, RATING-EVIDENCE documentation date 2026-12-22, README.payload wrapper script rows, evidence-history full W hash, SESSION-INDEX filenames/44-46 counts, projectbrief parked wording.
- Metrics note updated `evidence/docs-trim-2026-12-23.md`; raw reports/review appends/Ledgerly untouched; no commit/push.

**Verified:** `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py` -> **384 passed, 0 failed** (exit 0; F1-F11 PASS); `--check docs` **135/0**; `--check installer` **56/0**; `--check verification` **50/0**; feature gates 11/11 PASS; `eval_skills.py --static` **66/66**; `--outcome` **7 passed, 0 failed, 0 pending**; `sync-skills.py --check` OK; `validate_memory_bank.py .` **152/0**; wrapper `bash -n` OK; `py_compile` OK; no caches.

**Decisions:**
- [DEC] Current recorded rating is **86.0/B at W `8b0644e4...`** (rater-9); prior 88.5/B at T and earlier ratings historical; no A/S claim; next external rating follows final frozen commit.
- [DEC] F-01 current counts are not hard-coded; point to latest SESSION Verified/command output. F-02 divergence documented honestly; no upstream body edits.
- [DEC] No commit/push; raw reports/review appends/Ledgerly untouched; parked items unchanged.

**Status:** ✅ Post-W rater-9 record and docs/context trim integrated; checks green; no cache/commit/push.

---

## 2026-12-23 — R12-02/R12-03 current-doc wording, archive metadata and installer guard docs

**Objective:** Remove current-state untracked/uncommitted wording for the rater-9 raw report and post-W fixes, remove concrete W archive counts/hashes from current docs, document the actual-OS-home installer guard accurately, update checks/probes and metrics; kit only; no Ledgerly edits; raw reports/review appends untouched; no commit/push.

**Actions:**
- R12-02 neutralized current-doc wording in `RATING-EVIDENCE.md`, `docs/evidence-history.md`, `verification.md`, `plan.md`, `evidence/zip-2026-12-23.md`, `risks.md`, `RATING.md` and related current docs: raw report described as preserved in tree/evidence; post-W fixes described as in this tree after W / final post-W fixes in current frozen tree (no working-tree-status claims).
- R12-03 removed concrete W archive counts/hashes from current docs (`docs/evidence-history.md`, `verification.md`, and other current docs); generic wording now points to external sidecar `D:/Github/skills-2026-12-23.zip.sha256` for exact size/SHA-256/entries/integrity/parity, with old archive numbers historical only.
- Installer guard docs: `README.md` and `HANDOVER.md` now state explicit `--dest`/`--commands`/`--payload` refuse filesystem roots and both configured and actual OS home directories (`HOME`/`USERPROFILE`/`Path.home`) before writing; legitimate subdirectories under home allowed. Propagated accurate wording to RATING/RATING-EVIDENCE/docs history/plan/tickets/risks/verification/projectbrief/master-plan/activeContext.
- `scripts/verify.py`: archive detector extended for W concrete metadata with probes; stale worktree wording helper/check/probes; installer guard-doc helper requires roots + configured/actual OS homes + HOME/USERPROFILE/Path.home + before-writing + legitimate-home-subdir wording with probes; current-count regex/probes updated for new counts (verify/docs/installer/bank); rater-9 checks retained (86.0/B at W, raw sha `d1f5da11...`); SESSION-INDEX expects 19 current + 11 archived.
- Refreshed `evidence/docs-trim-2026-12-23.md` metrics; added SESSION entry 19/index row/log; current rating stays **86.0/B at W** (historical 88.5/B at T etc unchanged); no new rating.

**Verified:** `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py` -> **396 passed, 0 failed** (exit 0; F1-F11 PASS); `--check docs` **138/0**; `--check closure` **14/0**; `--check context` **14/0**; `--check mechanisms` **41/0**; `--check installer` **65/0**; `--check verification` **50/0**; `eval_skills.py --static` **66/66**; `--outcome` **7 passed, 0 failed, 0 pending**; `sync-skills.py --check` OK; `validate_memory_bank.py .` **152/0**; `bash -n` wrappers OK; `py_compile` OK; no caches.

**Decisions:**
- [DEC] Current recorded rating remains **86.0/B at W `8b0644e4...`** (rater-9); 88.5/B at T and earlier ratings historical; no A/S claim; next external rating follows the final frozen commit.
- [DEC] Current docs avoid untracked/uncommitted current-state wording and concrete current-archive metadata; exact archive metadata lives only in external sidecar.
- [DEC] Installer first-write guard refuses filesystem roots and configured/actual OS home dirs before writing; legitimate home subdirectories allowed; docs/checks updated.
- [DEC] Raw reports/review appends/Ledgerly untouched; no commit/push.

**Status:** ✅ R12-02/R12-03 and guard-doc wording fixed; checks green; no cache/commit/push.
---

## 2026-12-23 — Rater-10 87.5/B at Z, historical aggregate-only note and docs refresh

**Objective:** Record external rater-10 verdict **87.5/100 (B)** at frozen Z `7e3bfa3824eed326d0a90701a65810a46822e161` (raw report 33,258 B sha256 `43875817...`; criteria W13.5/I14.0/V17.5/S13.5/C8.0/Cont9.0/Docs8.0/Eval4.0; confidence 0.82; no P0); keep historical 86.0/B at W and earlier ratings; add prompt/metadata final-verdict-5 from `history://external-rater-10`; annotate historical aggregate-only `evals/results-live-2026-12-23.md` separately without editing it; refresh current docs/checks; kit only; no Ledgerly/commit/push; raw/review/results untouched.

**Actions:**
- Created `evidence/rater/prompt-2026-12-23-final-verdict-5.md` (verbatim prompt from `history://external-rater-10`) and `metadata-2026-12-23-final-verdict-5.md`; raw report `raw-report-2026-12-23-final-verdict-5.md` preserved unedited (33,258 B sha256 `43875817cccc2665d85c117ea50c9d603a1fbd23b67af62fb5e75f0900da81ba`).
- Added `evals/results-live-2026-12-23.NOTE.md` stating the original aggregate-only file is historical, superseded for auto-trigger by raw-backed `results-live-2026-12-23-rerun.md` and authoritative real-menu `results-live-2026-12-23-realmodel.md` (+ GLM-5.4/copilot evidence); original `results-live-2026-12-23.md` untouched (8,899 B sha `6db28b4a...`); linked from evals README/README/docs evidence history.
- Updated current docs from W/86 to Z/87.5 and criteria: README, README.payload, HANDOVER, RATING, RATING-EVIDENCE, docs/rating-history, docs/evidence-history, evals/README, pages/skills-pipeline.html (visible + hidden source), memory-bank activeContext/projectbrief/master-plan, plan/tickets/risks/verification, evidence/zip/docs-trim, SESSION-INDEX/SESSION/log; historical 86.0/B at W and prior ratings retained historical.
- `scripts/verify.py`: added rater-10 raw/prompt/metadata size/hash checks, current Z/87.5/hash docs check, historical rater-9 retention check, historical aggregate-only file hash check and NOTE content/reference checks; updated stale-current regex/probes to treat W/86 as stale current while allowing Z/87.5; SESSION-INDEX expects 20 current + 11 archived and rater-10 pointer.
- Raw reports, prompt/metadata-5, historical results-live file, review appends, JSONL/artifacts and Ledgerly were not modified; no commit/push.

**Verified:** `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py` -> **401 passed, 0 failed** (exit 0; F1-F11 PASS); `--check docs` **143/0**; `--check closure` 14/0; `--check context` 14/0; `--check mechanisms` 41/0; `--check installer` 65/0; `verify_feature.py 2026-12-22-mega-improvement` 11/11 PASS; `eval_skills.py --static` 66/66; `--outcome` 7/0/0; `sync-skills.py --check` OK; `validate_memory_bank.py .` 155/0; `bash -n` wrappers OK; `py_compile` OK; no caches.

**Decisions:**
- [DEC] Current recorded rating is **87.5/100 (B) at Z `7e3bfa38...`** (rater-10); historical 86.0/B at W (rater-9) and prior ratings remain historical; no A/S claim; next external rating follows final frozen commit.
- [DEC] Historical aggregate-only `evals/results-live-2026-12-23.md` is not edited; a separate NOTE links raw rerun/real-menu evidence.
- [DEC] Raw reports/review appends/Ledgerly untouched; no commit/push.

---

## 2026-12-23 — Plan-gate fix: feature gates for current plan and CURRENT_FEATURE switch

**Objective:** Fix the rule violation where the current 2026-12-23 plan lacked `memory-bank/plans/2026-12-23-real-project-a-grade/features.json` (`verify_feature.py 2026-12-23-real-project-a-grade` failed closed) and `scripts/verify.py` still pinned `CURRENT_FEATURE` to `2026-12-22-mega-improvement`; preserve historical mega gates, docs/limits and unrelated working-tree edits; no commit/push/Ledgerly edits; raw reports and review appends untouched.

**Actions:**
- Added `memory-bank/plans/2026-12-23-real-project-a-grade/features.json` with F1–F11 mapping R1–R19 to command-backed `scripts/verify.py` categories/targeted `real-project --gate` checks and `eval_skills.py` checks (no vacuous `true`/`echo`).
- `scripts/verify.py`: `CURRENT_FEATURE` now points to `2026-12-23-real-project-a-grade` (research notes stay tied to historical `2026-12-22-mega-improvement`); added `real-project` category with eight targeted gates (`ledgerly`, `runtime`, `evals`, `harness_ab`, `implement_spec_ui`, `review_ratings`, `archive`, `remote_ci`) verifying real evidence files, hashes/sizes, live counts, review chain, archive generic wording and parked remote CI; `--gate` only valid with `--check real-project`; closure adapted to feature-date SESSION/log and rating/rater evidence; docs checks assert README/HANDOVER feature-gate example and plan/verification reference `features.json`; category runs remain recursion-free (no feature gates inside `--check`).
- Updated `README.md`, `HANDOVER.md` feature-gate examples and category list, `memory-bank/plans/2026-12-23-real-project-a-grade/{plan.md,verification.md,features.json}`, `memory-bank/activeContext.md` (1,988 B) and SESSION-INDEX count/row 21; verification R11 status wording now says verified by scripted checks/exercise with manual parked; no rating changes.
- Feature gates pass for both current and historical mega plans; mega plan `features.json` untouched; raw reports, review appends, Ledgerly and parity artifacts untouched.

**Verified:** `PYTHONDONTWRITEBYTECODE=1 python scripts/verify_feature.py 2026-12-23-real-project-a-grade` -> **11/11 PASS** (exit 0); `PYTHONDONTWRITEBYTECODE=1 python scripts/verify_feature.py 2026-12-22-mega-improvement` -> **11/11 PASS** (exit 0); `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py` -> **430 passed, 0 failed** (exit 0); `--check docs` **146/0**; `--check closure` **14/0**; `--check context` **14/0**; `--check mechanisms` **41/0**; `--check installer` **68/0**; `--check verification` **50/0**; `--check real-project` **23/0**; `eval_skills.py --static` **66/66**; `--outcome` **7 passed, 0 failed, 0 pending**; `sync-skills.py --check` OK; `validate_memory_bank.py .` **156/0**; `bash -n` wrappers OK; `py_compile` OK; no caches.

**Decisions:**
- [DEC] Current plan `features.json` gates execute only real category/evidence/eval checks; feature-gate category runs never call `verify_feature.py` again, avoiding recursion.
- [DEC] Historical mega plan gates remain intact and passing; only `CURRENT_FEATURE` and research/closure path handling changed.
- [DEC] Raw reports/review appends/Ledgerly untouched; no commit/push; current rating remains 87.5/B at Z (no new rating claim).
---

## 2026-12-23 — Rater-11 83.0/B at AB, convergence gate and stale-doc fixes

**Objective:** Record external rater-11 verdict **83.0/100 (B)** at frozen AB `ca02cf9209097beda0d08ddb42d4dd7b6764f48a` (raw report 24,419 B sha256 `209049c5...`; criteria W12.5/I14.5/V17.5/S13.5/C7.0/Cont8.5/Docs7.0/Eval2.5; confidence 0.80; no P0); preserve raw unedited; create prompt/metadata final-verdict-6 from `history://external-rater-11`; keep historical 87.5/B at Z, 86.0/B at W and earlier; add short GLM-5.4 external review 78/C line in RATING-EVIDENCE/docs-rating-history (raw outside repo, not committed); fix rater-11 F1–F4/F6/F7 docs/closure items; kit only; no Ledgerly/commit/push.

**Actions:**
- Created `evidence/rater/prompt-2026-12-23-final-verdict-6.md` and `metadata-2026-12-23-final-verdict-6.md`; raw `raw-report-2026-12-23-final-verdict-6.md` preserved unedited (24,419 B sha256 `209049c55c9dc9eff2d18daa665f8f236b3666e48c73eae7115b51328b354453`).
- Added `memory-bank/plans/2026-12-23-real-project-a-grade/convergence.md` (Status: converged; honest limits/no Grade A); made `verify.py` closure and real-project require convergence.md; plan/verification reference it.
- Corrected archive evidence: `evidence/zip-2026-12-23.md` now records AB as current source, Z/W historical; archive gate requires AB and historical Z/W metadata stays historical; current docs generic sidecar.
- Refreshed stale current docs: rewrote `memory-bank/techContext.md` (historical aggregate note, raw rerun 203/204, real-menu 8-skill 32-case 96/96/95/96/69/96, task A/B 0.0 pp, skill-following #1 null/#2 caveat 33 pp, implement-spec temp-only not production); updated `evidence/e2e/ledgerly-summary.md` historical rating note; refreshed current rating 83.0/B at AB across README/README.payload/HANDOVER/RATING/RATING-EVIDENCE/docs histories/evals README/page/activeContext/projectbrief/master-plan/plan/tickets/risks/verification/zip; refreshed docs-trim metrics later.
- `scripts/verify.py`: rater-11 artifact/hash + current AB/83/209049c5 docs checks; retained historical rater-10 Z/87.5/43875817 and rater-9 W/86/8b0644e4/d1f5da11 checks; stale-current regex allows 83/AB and flags old 87.5/Z, 86/W; SESSION-INDEX expects 22 current/11 archived + rater-11 pointer; techContext and docs-trim metric checks/probes; archive gate AB; closure/real-project require convergence.md.
- Raw reports, review appends, historical results-live file, JSONL/artifacts and Ledgerly untouched; no commit/push.

**Verified:** `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py` -> **439 passed, 0 failed** (exit 0; F1–F11 PASS); `--check docs` 153/0; `--check closure` 15/0; `--check context` 14/0; `--check mechanisms` 41/0; `--check installer` 68/0; `--check verification` 50/0; `--check real-project` 24/0; `verify_feature.py 2026-12-23-real-project-a-grade` 11/11 PASS; mega 11/11 PASS; `eval_skills.py --static` 66/66; `--outcome` 7/0/0; `sync-skills.py --check` OK; `validate_memory_bank.py .` 160/0; `bash -n` wrappers OK; `py_compile` OK; no caches.

**Decisions:**
- [DEC] Current recorded rating is **83.0/B at AB `ca02cf92...`** (rater-11); historical 87.5/B at Z, 86.0/B at W and earlier historical; no A/S claim; next external rating follows final frozen commit.
- [DEC] Current plan convergence is required (`convergence.md` Status: converged); archive evidence current source AB; raw reports/review/Ledgerly untouched; no commit/push.
