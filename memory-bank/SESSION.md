# Session Log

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

---

## 2026-12-27 — PCB workflow v3 (gate-enforced EasyEDA workflow)
**Objective:** Fix the systematic v2 workflow gaps from the ESP32-S31 remake feedback (schematic layout, stitching, antenna keepout, buttons, USB2, ticket fail-stop, starting-value/unverified governance); not board redesign.
**Mode:** multi-session artifacts (W1–W5 sequential); 7 Keenable + Parallel MCP research agents; GLM 5.3 gap review + verification recheck.

**Actions:**
- Grilled Wed: all failure classes, extend existing artifacts, starting values with Gate A override, mandatory-adaptive S1–S6/T1–T8 fail-stop, mixed deterministic/vision QA, implement now; ego(lite) unnecessary for public sources.
- Wrote seven cited research notes + discovery/spec/tickets/plan/verification/convergence/features under `memory-bank/plans/2026-12-27-pcb-workflow-v3/`.
- Updated `docs/easyeda-workflow.md`, `docs/pcb-design-guardrails.md`, `docs/pcb-numbers.json`, `easyeda-official-skill-workflow/RUNBOOK.md`, `.opencode/commands/easyeda.md`; added `templates/RULES.md` and `templates/tickets.md`.
- Rewrote `evals/eval-pcb-numbers.sh`: fixed stale 15 mm expectation; schema/range checks for provisional thresholds; template/text/schema gates (103 checks).
- Applied GLM verification findings: SMD pad-void exemption in USB corridor rule (JSON/docs), W2/W3 evidence, legacy decoupling row annotations, vendor-limit wording; recheck clean.

**Verified:** `./evals/eval-pcb-numbers.sh` -> **103 passed, 0 failed**; `./scripts/verify-feature.sh memory-bank/plans/2026-12-27-pcb-workflow-v3` -> passed; `./scripts/verify.sh` -> **67 passed, 0 failed**; GLM `WorkflowGlmVerify` recheck -> all findings resolved, no blocking issues; `jq empty docs/pcb-numbers.json` -> exit 0.

**Decisions:**
- [DEC] Starting thresholds are provisional and overridable at Gate A with recorded reason; vendor/IPC/datasheet H constraints are exact.
- [DEC] S1–S6/T1–T8 are mandatory-adaptive (combine only with recorded rationale); WIP=1 fail-stop.
- [DEC] GND stitching target ≤5 mm (hard >10 mm only with low-speed waiver); USB corridor allows datasheet SMD pad voids, not via/anti-pad voids; GND/thermal vias separate from signal budget.
- [DEC] Gate B uses itemized DRC + component overlap unchecked 0 + measured label/title-block geometry or PENDING; blind review independent.
- [DEC] Antenna keepout requires module datasheet + hardware design guidelines; S31 unlabelled margins stay open; never shrink.

**Lessons:**
- [LESSON] Every rule needs an artifact + measurement + fail condition; a checklist that can be satisfied by narrative is not a gate.
- [LESSON] Starting values need range/schema eval and a calibration ledger; exact-pinning provisional numbers blocks learning and hides stale tests (the old 15 mm eval failure).
- [LESSON] Evidence files and ticket closeout are part of the gate; the generator's own PASS claim is not evidence.

**Artifact:** pointers in `memory-bank/plans/2026-12-27-pcb-workflow-v3/verification.md`, `features.json`, `convergence.md`; research notes under `research/`; next request XL1509 module research note at `memory-bank/plans/2026-12-27-xl1509-module/research/xl1509-datasheet-and-options.md`.

**Status:** ✅ Complete (workflow v3); next: XL1509 module requires requirements grilling.

---

## 2026-12-27 — XL1509 5 V buck converter module (design-only)

**Objective:** Build a new EasyEDA Pro XL1509-5.0E1 fixed-5 V buck module using workflow v3 (no fabrication order).
**Artifacts:** `/Users/wed/Documents/project/general/xl1509-module/` (`design/RULES.md`, `PRD.md`, `BOM.md`, `tickets.md`, `REVIEW.md`, `evidence/`), project `/Users/wed/Documents/EasyEDA-Pro/projects/XL1509 Buck Module/XL1509 Buck Module.eprj3`.

**Key decisions:**
- Fixed 5 V XL1509-5.0E1 (C61063), FB tied directly to VOUT; EN 100 kΩ pulldown + TP5; D1 reverse SS54 (input label 8–36 V), D2 catch SS54, D3 green LED + 1 kΩ; 2.54 mm 1×2 headers; 4× M3 NPTH; 65×45 mm 2-layer board (measured footprint change from 40×28 mm).
- No input fuse (written absence); 1 A continuous / 2 A peak; 2 A continuous not claimed (no thermal test).
- Test points changed from C17463929 to C238130 (Keystone 5017, single 135×70.1 mil pad) after vendor footprint internal 4.4 mil DRC errors; netlist unchanged.

**Verified:**
- Schematic S1–S6: 18 components, 7 nets, netlist diff 0, BOM 11 rows/18 pieces real LCSC, DRC errors 0 (L1 ATTRMATCHCODE warning accepted), independent schematic review PASS.
- PCB: 18 components / 41 pads / 67 tracks / 105 GND vias / 4 GND fill polygons; itemized DRC **0 errors** (connection/netlist/clearance/free-fill); free90=0, land90=3, acute=0, junction_acute=0; via-in-pad 0; GND NN max 4.57 mm; L1 keepout 0.0000 mm²; M3 hole-edge copper clearance 69 mil ≥59 mil; top/bottom 2-layer renders saved.
- Independent GLM 5.3 PCB review (`Xl1509PcbReview`): PASS WITH CAVEATS; 2 blocking evidence gaps fixed (genuine bottom render hash differs; T8-blind-review.json written + tickets updated); nonblocking GND-stub waiver and static-fill caveat documented.

**Lessons:**
- [LESSON] Headless EasyEDA 4.1.128 `pcb_PrimitivePour.rebuildAllCopperRegions` returns empty after pour creation without a seeded POURED; fallback `pcb_PrimitiveFill` (net GND) with exact Shapely-clearance/keepout polygons + DRC/netlist verification works but is static (must regenerate after edits).
- [LESSON] Vendor footprints can hide internal DRC errors (test point pad-to-slot region 4.4 mil); replace with clean single-pad footprint rather than exempting.
- [LESSON] Separate top/bottom renders must verify `setLayerInvisible`, not `setLayerVisible` (API second arg is `setOtherLayerInvisible`, not a boolean visible flag); check SHA-256 differs.

**Status:** ✅ Complete (design-only); not fabrication released.

---

## 2026-12-27 — PCB workflow v5 (paste-2 executable verification controls)

**Objective:** Act on `local://paste-2.md` independent engineering review: spawn a review agent to turn it into tickets, then implement the offline verification layer (not just more prose rules).

**Artifacts:** `memory-bank/plans/2026-12-27-pcb-workflow-v5/tickets.md` + `verification.md` + `features.json`; `docs/pcb-numbers.json` `workflow_v5`; `scripts/pcb_v5/`; `evals/pcb_v5/`; updated docs/RUNBOOK/command/templates/install payload; `evals/eval-pcb-numbers.sh` v5 checks; `scripts/verify.sh` v5 suite check.

**Actions:**
- Spawned review agent `ReviewPaste2Tickets`; it produced 19 tickets (V5-01..V5-19) separating v4.1-covered policy from executable gaps.
- Implemented offline tickets V5-01..V5-05 and V5-07..V5-15: authoritative precedence/superseded contradictions, additive profiles, evidence schema/revision/digest validator, invalidation engine, Gate 0 offline fixtures, frozen electrical contract, deterministic electrical/interface/ERC verifier, part qualification checker, buck/LDO power/thermal calculator, layout/return-path/keepout verifier, Gerber/Excellon fixture parser/package checker, T12 first-article validator, read-only snapshot + separate release verifier, 20-defect suite with valid controls.
- Downgraded universal contradictions: non-HS 90° advisory; no universal 2-via signal cap; stitching by return-path coverage; five-zone example only; unexplained single-pin nets; verified copper trunk allowed; 2 mm gap non-critical recommendation only; USB 0.25 mm skew project target (FS waiver ≤5 mm); total-via >20% investigation trigger.
- V5-06/V5-16 live EasyEDA Gate 0, V5-17 real part records, V5-18 real export/CAM/JLCDFM, V5-19 physical T12 remain **BLOCKED** (not faked).
- Rev B identity advisory: headless metadata APIs returned `false` for folder projects; created a separate closed copy `XL1509 Buck Module Rev B Corrected` (friendlyName/name/description distinct; project UUID `8b09bfe8cc0ff057df41f2af7c4f6d4d26872797f7eb20075e4fb4bf4abe27a5`), reopened headless twice and read back 18 PCB components. Original user GUI Rev B sessions untouched; cloned board/doc UUIDs remain the same design IDs.
- Added v5 asking state `AWAITING_USER` (alias `ASKING`) before T1: after Gate B ask user `manual_draft_user` vs `ai_automatic`, no silent default; gate via `scripts/pcb_v5/user_decision.py check` (exit 3 = awaiting), record `design/user-decisions.json` (`pcb_draft_layout_mode`); mode change invalidates layout/routing/package evidence. Verified: 80 unit tests OK, eval 175/0, verify.sh 68/0.

**Verified:** `python3 -m unittest discover -s evals/pcb_v5 -p 'test_*.py' -v` -> **80 passed, 0 failed**; `./evals/eval-pcb-numbers.sh` -> **175 passed, 0 failed**; `./scripts/verify.sh` -> **68 passed, 0 failed**; `./scripts/verify-feature.sh memory-bank/plans/2026-12-27-pcb-workflow-v5` -> 4/4 PASS. Independent reviewer `ReviewV5Implementation` found F1-F5; all fixed and re-verified (see `verification.md`).

**Status:** ✅ Complete offline slice; live/hardware tickets BLOCKED; no fab release.

---

## 2027-01-01 — wed-mode system: pack, router, config, Jev shadow and discipline loop

**Objective:** Implement the approved L3 wed-mode system and issue #1 Jev layer on branch `feat/wed-mode-system`: invocation axis, setup-once config, router/playbooks/light bootstrap, reflect/meditate/diagnose/evals, contracts/receipts/anti-rationalization, two-axis review + converge, how/why + glossary/ADR, pack metadata and pack-aware integration; no push/PR/GitHub writes.

**Actions:**
- Created branch `feat/wed-mode-system`; kept the approved Jev draft as M2 base and moved it into `packs/wed-mode/skills/jev-decision-gate/`; no root skill folders edited.
- Added additive local MIT pack `packs/wed-mode/` (pack.json, README, CHANGELOG, LICENSE, VERSION, SCOPE, `.out-of-scope`, changeset, local content-hash lockfile, overrides) and 7 skills: manual `wed-mode`, `setup-wed-skills`, `reflect-wed-skills`, `meditate-wed-skills`, `diagnosing-wed-skills`; model-invoked `explain-wed-skills`, `jev-decision-gate`.
- Added `/wed` command; 7 verbatim playbooks; principles index; light bootstrap (712 chars, index + L1/L2/L3 only); contracts for skill contract, receipts (USED/IMITATED/UNVERIFIED), anti-rationalization/Red Flags, two-axis Standards/Spec with Critical blocking, converge gaps-as-tasks, how->why->edit, inline glossary/ADR during grilling.
- Added `docs/agents/wed-config.json`, templates (wed-config, skill-contract, receipt, regression-case), scripts `wed_config.py`, `wed_bootstrap.py`, `eval_regressions.py`, `eval_jev_shadow.py`; router samples and unit tests under `evals/wed_mode` and `evals/jev_gate`; 3 regression cases in `evals/regressions.json`.
- Jev narrowed to playbook pick + L1/L2/L3 (20 labelled shadow cases: 8 playbook + 12 level, >=3 clear L3); OpenCode Go + Console fallback; env-only key; redaction; fail-closed dangerous decision with `authorizes:false`; hash-only audit; shadow live PENDING/no key/auto off.
- Integrated pack into installer/verifier/evals/context budget/manifests/docs: 28 skills (21 core + 7 pack; 14 auto/14 manual), 12 commands, 115 trigger cases, pack overrides, description budget 7,000 (measured 6,055), docs/CHANGELOG v0.5.0, ADR 0010; fixed Windows Bash path handling for PCB eval.

**Verified:** `PYTHONDONTWRITEBYTECODE=1 python scripts/eval_skills.py --static` -> **99/99**; `python scripts/verify.py --check bundle` -> **28/0**; `--check installer` -> **68/0**; `--check mechanisms` -> **66/0**; `--check verification` -> **52/0**; `--check context` -> **14/0**; `--check supply-chain` -> **24/0**; `python scripts/verify_feature.py 2027-01-01-wed-mode-system` -> **6/6 PASS**; `python -m unittest discover -s evals/wed_mode -p 'test_*.py'` -> **22 passed**; `python -m unittest discover -s evals/jev_gate -p 'test_*.py'` -> **24 passed**; `python scripts/eval_regressions.py --run` -> **3/3**; `python scripts/eval_jev_shadow.py --check` -> **20 valid**; `--live` -> **PENDING exit 2** (no key, nothing sent); `python scripts/wed_config.py --validate docs/agents/wed-config.json` -> OK; `python scripts/wed_bootstrap.py --check` -> 712 chars <=1600.

**Decisions:**
- [DEC] Additive local pack at `packs/wed-mode/` (editable copy-first, no auto-update overwrite, no telemetry); root skills stay upstream snapshots; pack lockfile records local content hashes only, no fabricated upstream SHAs.
- [DEC] 14 user-invoked skills never call another user-invoked skill; model-invoked skills may be called; L3 is never downgraded; dangerous ops need exact-item Wed confirmation.
- [DEC] Jev shadow stays PENDING without a key/approval; auto disabled; Jev never authorizes; secrets never in state/commits; audit hash-only; fallback Go -> Console -> main LLM -> human.
- [DEC] No push, PR, issue update or remote CI run; all GitHub writes need exact Wed confirmation.

**Status:** ✅ Local implementation complete on branch `feat/wed-mode-system`; live Jev shadow, push/PR/issue/remote CI, PCB live/hardware and paid evals parked.

---

## 2027-01-01 — Jev live shadow measured; push/PR #2 and issue #1 update

**Objective:** Run the real 20-case Jev shadow after Wed set `OPENCODE_API_KEY`; record the result and keep auto disabled unless explicitly approved; publish branch/PR/issue update within the prior approval.

**Actions:**
- Read the Windows User env key per-process without printing it; key never entered repo files, state or logs.
- Ran `python scripts/eval_jev_shadow.py --live`: **20/20 correct (100%), 0 errors, p50 610 ms, p95 728 ms, avg cost $0.00001927**, model `jev-1.16`, endpoint `go` for all 20; `promotion_pass=true`, `auto_enabled=false`, `requires_human_approval=true`; wrote `evals/results-jev-shadow-2027-01-01.json` (7,672 B; no secret-like strings).
- Updated current status docs (README, README.payload, MANIFEST, evals/README, pack README/SCOPE/changeset, plan verification/convergence, activeContext, evidence history) while keeping historical PENDING notes where they describe the earlier pre-key state.
- Pushed branch `feat/wed-mode-system`, opened PR #2, and commented on issue #1 with implementation/verification status; no merge, no auto enable, no secret in outputs.

**Verified:** live command output `jev shadow live: accuracy 20/20 (100%), errors 0, p95 728 ms, avg cost $0.00001927; promotion_pass=True; auto_enabled=false; requires_human_approval=true`; `python scripts/eval_jev_shadow.py --check` -> 20 valid, live not run; full `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py` run after docs edits and recorded in latest output.

**Decisions:**
- [DEC] Auto mode remains disabled pending explicit Wed approval; Jev never authorizes dangerous operations; live measurement does not imply capability lift or auto promotion.

**Status:** ✅ Live Jev shadow measured and recorded; auto off; PR #2 open; remote CI not claimed; merge pending Wed approval.

---

## 2027-01-01 — Jev auto mode enabled; cross-platform pack hash fix; PR #2 merge approved

**Objective:** Apply Wed's explicit approval to merge PR #2 and enable Jev auto mode, and fix the failing Ubuntu/macOS pack lock verification before merge.

**Actions:**
- Added `jev_auto` policy to `scripts/wed_config.py` (`enabled`, scope `playbook_pick`/`level_classify`, optional `approved_by`, `approved_at`, `evidence`); enabled mode requires approval fields and an ISO date; unknown/dangerous scopes rejected; template defaults disabled.
- Enabled auto mode in `docs/agents/wed-config.json` (`enabled: true`, `approved_by` Wed, `approved_at` 2027-01-01, `evidence` evals/results-jev-shadow-2027-01-01.json) after recorded live 20/20 promotion; added tests; ADR 0011; updated RULES/AGENTS/pack docs/skills/evals README/GLOSSARY/evidence history; auto scoped to playbook pick + L1/L2/L3 only; low confidence escalates, L3 never downgraded, dangerous operations never auto-authorized.
- Fixed cross-platform `packs/wed-mode` lock hash bug: Windows `Path` sorting was case-insensitive while POSIX was case-sensitive; `verify.py` now sorts by relative POSIX path and all 7 `sources.lock.json` hashes were recomputed.
- Confirmed the 3 Windows CI failures (fake runtime probes, PCB eval encoding, PCB v5 unit suite) are pre-existing on `main` (`verify` run 52148015537, 2026-12-27) and not caused by this branch; did not fix unrelated pre-existing failures.
- Updated `evals/jev_shadow_cases.json` promotion metadata and `scripts/eval_jev_shadow.py` summary to carry current auto policy; kept recorded live result unedited as historical measurement evidence.
- Updated activeContext, plan verification/convergence/risks and docs metrics; branch remains `feat/wed-mode-system`.

**Verified:** `python scripts/wed_config.py --validate docs/agents/wed-config.json` -> OK; template -> OK; `python -m unittest discover -s evals/wed_mode -p 'test_*.py'` -> 23 passed; `evals/jev_gate` -> 24 passed; `python scripts/verify.py --check mechanisms` -> 66 passed, 0 failed; full `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py` run after final edits (see latest output); `python scripts/eval_jev_shadow.py --check` -> 20 valid.

**Decisions:**
- [DEC] Auto mode enabled by explicit Wed approval after recorded promotion; governed by `docs/agents/wed-config.json` `jev_auto`; accepted choice decisions for playbook pick + L1/L2/L3 may be applied automatically with a report line; dangerous ops never auto-authorized; low confidence escalates; L3 never downgraded.
- [DEC] Historical measured summary keeps `auto_enabled:false`/`requires_human_approval:true` at run time; current approval is recorded in config/ADR 0011/current docs, not by rewriting the measurement file.
- [DEC] Windows CI failures are pre-existing on main and left untouched; only the branch-caused cross-platform hash mismatch is fixed.

**Status:** ✅ Auto mode enabled and hash fix pushed; PR #2 merge approved; install target omp requested; remote CI re-run pending.

---

## 2027-01-01 — Windows CI fixes: Git Bash MSYS paths and UTF-8 PCB I/O

**Objective:** Fix the 3 pre-existing Windows CI failures (fake runtime probes, PCB numbers eval encoding, PCB v5 unit suite encoding) on a branch, without masking with environment flags.

**Actions:**
- Reproduced probe failure with Git for Windows bash 5.2.37: MSYS Bash cannot resolve `C:/...` PATH entries inside `PATH`; `bash_visible_path` now returns `/<drive>/...` for mingw/msys/cygwin (Linux/WSL stays `/mnt/<drive>/...`); updated `regression-windows-bash-path` expected value and old-bug note.
- Added explicit `encoding="utf-8"` to all `.read_text()`/`.write_text()` in `evals/eval-pcb-numbers.sh`, `scripts/pcb_v5/*.py`, `evals/pcb_v5/*.py`, and UTF-8 decoding to PCB test subprocess captures; no pytest/env workaround.
- Verified local probe against Git for Windows bash: `fake_runtime_probe_problems` returns `[]` for both `C:\Program Files\Git\bin\bash.exe` and `usr\bin\bash.exe`.
- Confirmed PCB eval `175 passed, 0 failed` and PCB v5 unittest `Ran 80 tests ... OK` under a non-UTF-8 locale (`PYTHONUTF8`/`PYTHONIOENCODING` unset, cp950 local; remote cp1252).
- Branch `fix/windows-ci` created from `main` after PR #2 merge; push/PR pending exact Wed approval.

**Verified:** `PYTHONDONTWRITEBYTECODE=1 python scripts/eval_regressions.py --run` -> **3/3 PASS**; `python scripts/verify.py --check verification` with UTF-8 env unset -> **52 passed, 0 failed**; `evals/eval-pcb-numbers.sh` (non-UTF-8 env) -> **175 passed, 0 failed**; `python -m unittest discover -s evals/pcb_v5 -p 'test_*.py'` (non-UTF-8 env) -> **80 tests OK**; Git Bash fake-runtime probe -> `[]`.

**Decisions:**
- [DEC] Fix Windows CI at the root (MSYS path conversion + explicit UTF-8 file/subprocess encoding), not by setting `PYTHONUTF8` in CI.
- [DEC] Keep Linux `/mnt/<drive>/...` and Git Bash `/c/...` paths distinct; regression fixture updated to the corrected MINGW contract.
- [DEC] Changes live on branch `fix/windows-ci`; push/PR/merge requires exact Wed confirmation.

**Status:** ✅ Local fixes complete and targeted checks pass; branch `fix/windows-ci` ready, push/PR pending approval.
