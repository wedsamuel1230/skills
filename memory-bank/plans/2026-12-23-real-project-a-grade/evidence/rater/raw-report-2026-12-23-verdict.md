# Independent external fresh-context verdict — 2026-12-23 frozen snapshot

**Evaluator:** independent external fresh-context rater (`external-rater-4`), no prior context on this repository.
**Date:** 2026-12-23.
**Kit snapshot rated:** `D:/Github/skills` commit `ecff964681c5be5cd6f034bd7337085ad0d9b912` (`docs: finalize frozen evidence and Ledgerly plan correction`) — `git rev-parse HEAD` matched; working tree clean (`git status --short` empty).
**Ledgerly validation vehicle:** `D:/Github/skills-e2e-project-2026-12-23` commit `49c3cc0e887b6f1645d3e624f6ae221c31c6cede` — `git rev-parse HEAD` matched; working tree clean.
**Release archive:** `D:/Github/skills-2026-12-23.zip`; **sidecar:** `D:/Github/skills-2026-12-23.zip.sha256`; archive SHA-256 `5d0355567dbeda38513d3c60b165ea5eb45909e694eae7178411bc4b81f527b9`; 3,301,945 bytes; 467 entries / 467 files; 19 `SKILL.md`; 0 byte-parity diffs vs commit `ecff964` `git archive` export.

## Independence statement

My scores below were formed from the actual tree, evidence files, and commands I ran. **I wrote this independent table before opening `RATING.md`, `RATING-EVIDENCE.md`, or any previously recorded rating report.** Prior numeric scores that appeared incidentally in plan/evidence/context files were ignored and did not influence the scores, thresholds, or grade. I did not run `eval_skills.py --live`, did not make paid model calls, did not push, and did not modify kit/docs/Ledgerly files (only temporary directories were used; generated Python caches from my `py_compile` check were removed and the tree left clean).

## Method, commands, and observed outputs

All kit commands used `PYTHONDONTWRITEBYTECODE=1`. Installer/payload checks ran in temporary `--home`/project directories, including paths with spaces.

| Check | Command / method | Observed result | Exit |
|---|---|---|---:|
| Kit snapshot | `git rev-parse HEAD`; `git status --short` | `ecff964681c5be5cd6f034bd7337085ad0d9b912`; clean | 0 |
| Ledgerly snapshot | `git rev-parse HEAD`; `git status --short` | `49c3cc0e887b6f1645d3e624f6ae221c31c6cede`; clean | 0 |
| Kit single sensor | `python scripts/verify.py` | **322 passed, 0 failed** (includes F1-F11 feature gates) | 0 |
| Feature gates | `python scripts/verify_feature.py 2026-12-22-mega-improvement` | 11 PASS (F1-F11) | 0 |
| Static eval | `python scripts/eval_skills.py --static` | 66/66 checks passed, 0 failed; 17 bundled skills; descriptions 4,543/5,000 chars | 0 |
| Outcome eval | `python scripts/eval_skills.py --outcome` | 7 passed, 0 failed, 0 pending | 0 |
| Supply chain parity | `python scripts/sync-skills.py --check` | 17 bundled skills, 2 sources, 17 overrides, 0 pending pins; lockfile bodies/descriptions match | 0 |
| Memory bank | `python scripts/validate_memory_bank.py .` | 100 passed, 0 failed | 0 |
| Wrapper syntax | `bash -n install.sh scripts/verify.sh scripts/verify-feature.sh scripts/eval-skills.sh scripts/find_python.sh evals/eval-behaviour.sh` | all OK | 0 |
| Python compile | `python -m py_compile install.py scripts/{verify,verify_feature,validate_memory_bank,eval_skills,sync-skills,new_verification_skill,render-command-skill}.py` | OK (caches generated then removed; tree clean) | 0 |
| Installer all targets | `install.py --target all --home <temp>` from temp cwd | exit 0; omp 17 skills+10 cmds, claude 17+10, codex 27 wrappers, antigravity 27 wrappers, project 27 (17+10 wrappers)+10 raw cmds; stderr note about project target | 0 |
| Installer project/payload | `--target project --payload "<temp>/my project"` | exit 0; `.agents/skills` 17 dirs / 17 `SKILL.md`; `.opencode/commands` 10; `.agents/commands` 10; no command-wrapper pollution; stderr note | 0 |
| Payload evals/bank | In payload temp dir: `eval_skills.py --static`; `--outcome`; `validate_memory_bank.py .`; generator + re-run static | static **48/48**, outcome **7/0/0**, bank **8/0**; generating `verify-ledgerly` kept static **48/48** | 0 |
| Installer edge cases | `--dry-run`; no-clobber payload/skill/commands; `--force`; spaced paths; generated `verify-my-multi-app` | dry-run wrote 0 files; no-clobber preserved local edits; `--force` restored/replaced; spaces handled; multi-hyphen skill excluded | 0 |
| Release archive integrity | `sha256sum`, `unzip -t`, Python `zipfile.testzip()`, entry scan | SHA matches sidecar `5d035556...`; `unzip -t` no errors; `testzip()` `None`; 467 entries/files; 19 `SKILL.md`; no `.git/`, `__pycache__`, `.pyc`, `.zip`, `.sha256`, `.env`, `node_modules`, `.DS_Store` | 0 |
| Archive parity | Extracted `git archive HEAD` to temp; compared all members byte-for-byte | 0 zip-only, 0 git-only, 0 diffs; 467/467 members identical | 0 |
| Sidecar truthfulness | Read sidecar metadata | Source commit `ecff964...`, size 3,301,945, 467/467, 19 `SKILL.md`, hash, integrity, parity all match observed archive | 0 |
| Live results (original) | Parsed `evals/results-live-2026-12-23.md` | 68 case rows, all 3/3 = **204/204** trials; model `opencode-go/deepseek-v4.1-flash`; date 2026-12-23; aggregate-only artifact preserved | 0 |
| Live raw rerun | Decompressed `evidence/live/raw-live-2026-12-23.jsonl.gz`; parsed 204 JSONL records | 1,189,482 bytes decompressed, SHA `02787e99...`; **204 records / 68 cases × 3 trials**; all model pinned; all `exit_code=0`, `parse_ok=true`, `error=null`; **203 passed, 1 failed** (`implement-pos-en-train` trial 3 `none`); 0 secret-pattern hits; 0 table-vs-raw mismatches; result copies byte-identical SHA `5acce073...` | 0 |
| Second-model subset | Parsed `results-live-copilot-gpt-4o-mini-2026-12-23.md` | 12 cases × 2 = 24 calls; 18/24 correct, 2 parsed wrong, 4 unparseable; 11/12 cases ≥0.5; one 0/2 (`domain-modeling-pos-en-extra-train`); limits recorded | 0 |
| Harness evidence | Parsed `render-control.txt.gz` / `render-kit.txt.gz`; inspected session gzips | control **286** parsed `<skills>` entries out of **362** exact `- ` lines; kit **294** / **370** (+8); session A has 0 `skill://`, session B reads `skill://grilling` (24 occurrences) | 0 |
| A/B evidence | Inspected 12 preserved run dirs and 193-row manifest | 12 runs; all exit 0, existing-suite rc 0, hidden rc 0; 0 `skill://` reads in 6 kit runs; 193/193 manifest rows match size+SHA-256; 194 files including `MANIFEST.md`; 0 unlisted/missing; null lift 6/6 vs 6/6 | 0 |
| Bash 3.2 evidence | Read `bash32-2026-12-23.md`; recomputed current wrapper hashes | All six current wrapper SHA-256 values match the hashes recorded at Bash 3.2 run time; recorded Bash 3.2.57 syntax 6/6, install exit 0, installer 53/0, verification 50/0, static 66/66 | 0 |
| Docker evidence | Read `docker-2026-12-23.md` | Recorded Docker Desktop 28.4.0 linux/amd64, Debian 13, bash 5.2.37, Python 3.11.14; bash -n 6/6, install omp 17/10, installer 53/0, verification 50/0, static 66/66; full-container 2 failures disclosed as snapshot missing the then-new rerun file | 0 |
| Kit stale-claim probes | Imported `scripts/verify.py`; tested current red/green probes | `historical note: the live eval was recorded, but it never happened.` and `The live eval completed; the run never happened.` now flagged live+current; `historical ... but task-level A/B is still parked`, `remains deferred for future sessions`, `parked; multi-model follow-up planned` flagged current | 0 |
| Kit docs links | Walked all Markdown relative links (excluding `.git`) | 42 kit links checked; only 3 illustrative `./src/.../GLOSSARY.md` examples inside upstream `domain-modeling/GLOSSARY-FORMAT.md` do not resolve; no broken links in kit-owned docs/templates/commands/plans | 0 |
| Ledgerly full check | `python scripts/check.py` | compiled 17 Python files in memory; **60 tests OK**; CLI `--help` smoke OK; `All checks passed.` | 0 |
| Ledgerly tests | `python -m unittest discover -s tests` | **60 tests OK** | 0 |
| Ledgerly JS | `node --check web/app.js` | no output | 0 |
| Ledgerly feature gates | `python scripts/verify_feature.py memory-bank/plans/2026-12-23-csv-export` | 10 PASS (F1-F10) | 0 |
| Ledgerly payload evals | `python scripts/eval_skills.py --static` / `--outcome` | static **48/48**; outcome **7/0/0** | 0 |
| Ledgerly bank | `python scripts/validate_memory_bank.py .` | **31 passed, 0 failed** | 0 |
| Ledgerly pack parity | Compared kit `evidence/e2e/` copies with Ledgerly HEAD | 24/24 plan files, 3/3 docs subset, generated `verify-ledgerly/SKILL.md` byte-identical; 0 diffs | 0 |
| Ledgerly layout | Counted installed payload | 18 skill dirs (17 bundled + `verify-ledgerly`), 10+10 commands, 12 templates | 0 |

## Independent criterion table

These scores are my own, recorded before opening `RATING.md`, `RATING-EVIDENCE.md`, or prior rating reports.

| # | Criterion | Weight | Score | Evidence and deduction |
|---|---|---:|---:|---|
| 1 | Workflow architecture and artifact model | 15 | **14.0** | Seven stages, 10 commands, 17 skills, 12 templates, playbooks, artifact paths, ownership/gates and fresh-review model are coherent and demonstrated end-to-end on Ledgerly (triage → discovery/research/glossary/ADRs → spec → 5 vertical tickets → TDD build → 60 tests/10 gates → fresh review F1-F7 → remediation → re-review → convergence/learn). Explicit skipped paths (`implement-spec`, per-ticket separate review, interactive skill autoload) are recorded. Small deduction for heavy procedural duplication and the fact several workflow steps were followed directly rather than through live harness autoload. |
| 2 | Install and distribution | 15 | **14.0** | Copy-only stdlib installer verified across omp/claude/codex/antigravity/project/all, payload, spaces, dry-run, no-clobber, force, wrapper behavior, stderr UX notes, and generated `verify-*` coexistence; Windows PowerShell/pwsh/Git Bash, WSL, real GNU Bash 3.2.57, and Docker Debian 13 proofs are recorded. Release archive is byte-identical to commit K, 467 entries, 19 `SKILL.md`, external sidecar hash/integrity all verified. Deduction for parked macOS runtime, remote CI, and live Codex/AntiGravity runtime. |
| 3 | Verification and evidence integrity | 20 | **16.5** | Strong behavioral evidence: 322/0 kit sensor, 11/11 gates, 66/66 static, 7/0/0 outcome, 100/0 bank, 193/193 artifact hashes, 204 raw JSONL records with 0 table mismatches and 0 secrets, 12 A/B runs, 60 Ledgerly tests/10 gates/pack parity, fresh review/remediation chain. Deductions: (a) harness/AB docs state `MANIFEST.md` SHA `cd62b902...` while the actual file SHA is `dfd6e525...` (193 rows + manifest = 194 files); (b) current `verification.md:78` still says external rater recorded 84.0 and a new external re-rating is deferred, contradicting the later 88.0 record and current state; (c) no fresh independent review append exists at final commit K after the round-4 J review blocked R4-01; (d) live trigger eval's synthetic menu includes manual-only skills absent from the real harness menu, so its evidence is narrower than a real trigger test; (e) stale-claim detector still misses the residual stale wording above. No P0 fabrication/false-pass found. |
| 4 | Skill quality and provenance | 15 | **14.0** | 17 skills pinned to full upstream SHAs; `sources.lock.json` body/tree hashes match; `sync-skills.py --check` passes; descriptions applied deterministically via `overrides/descriptions.json`; bodies unchanged; per-skill LICENSE and `agents/openai.yaml`; symlink rejection; reviewed PR-only weekly sync workflow; 4,543/5,000 description budget; positive/negative/Cantonese/mixed cases and train/held-out split. Upstream bodies are substantive and well-written. Deduction for 9 skills being manual-only (`disable-model-invocation: true`), limiting actual model-triggered coverage, and description budget near ceiling. |
| 5 | Context economy | 10 | **8.0** | Always-on `RULES.md` (1.8 KB) and `AGENTS.md` (1.8 KB) are slim; `activeContext.md` is 5.4 KB; fast path and recovery instructions are clear; skill descriptions are within budget. However `SESSION.md` is 59.6 KB / 20 entries and is part of the documented fast path, nearing the archive threshold; README (16.9 KB) and HANDOVER (10.7 KB) duplicate substantial material; evidence/plan surface is large. |
| 6 | Continuity and memory bank | 10 | **9.0** | Bank structure, activeContext, SESSION, logs, projectbrief, master-plan, validator 100/0; archive threshold behavior tested in Ledgerly temp (22→12 archived, 10 kept); Ledgerly 31/0; fresh-context recover/resume recorded; handoff/retro/learn artifacts present; append-only discipline. Small deduction: SESSION is at 20 entries / 59.6 KB and activeContext carries historical rating noise that a fresh agent must filter. |
| 7 | Documentation honesty and maintainability | 10 | **7.5** | Most claims match commands; parked items are explicit and not claimed verified; historical snapshots are marked; links resolve in kit-owned docs; archive/sidecar and Ledgerly SHA references are accurate; 322-check sensor is substantial. Deductions: concrete wrong manifest hash in harness/AB docs (`cd62...` vs actual `dfd6...`); stale `verification.md:78` re-rating/84.0 wording; `verification.md:93` still describes the 88.0 deciding rationale as aggregate-only/no raw responses even though the official raw rerun is now preserved; final K tree has no fresh review append after J; docs are very numerous and carry overlapping historical/current layers. |
| 8 | Eval realism | 5 | **2.5** | Static/outcome/live mechanics work; pinned model/date/trials; raw JSONL makes the 203/204 rerun independently auditable; second-model subset is reported honestly; A/B is honestly null (6/6 vs 6/6, 0 skill reads); one real harness session observed `skill://grilling`. However 36 of 68 trigger cases target 9 manual-only skills that are `disable-model-invocation: true` and do not appear in the real omp model skill menu (harness: only 8 of 17 model-invocable), so more than half the "trigger" cases test a synthetic prompt menu rather than actual skill discovery; A/B produced no outcome lift and kit runs read no skills; second model subset is narrow with 4/24 unparseable. Realism is therefore low despite honest reporting. |

**Total: 14.0 + 14.0 + 16.5 + 14.0 + 8.0 + 9.0 + 7.5 + 2.5 = 85.5 / 100.**
**Letter grade: B (80–89).** Not A. **Confidence: medium-high** (all major claims re-run or parsed independently; residual uncertainty mainly from unrun macOS/remote CI/live Codex/AntiGravity and human UI checks).
**Deciding criterion:** Verification and evidence integrity (16.5/20), reinforced by Eval realism (2.5/5) and Documentation honesty (7.5/10). No P0 integrity defect, but the combo of synthetic/manual-only trigger realism, residual false/stale documentation claims, and lack of a post-K fresh review is enough to keep this clearly below the 90 A threshold.

## Key findings and risks

| Severity | Finding | Evidence |
|---|---|---|
| Low | **Wrong manifest hash in harness/AB evidence docs.** `evidence/live/harness-2026-12-23.md:184-185` and `ab-2026-12-23.md:231-232` cite `MANIFEST.md` SHA-256 `cd62b902c7502a7fd87e6d7aff93dc418e2994019dbe9805e42dbd8118daa29d`; actual `MANIFEST.md` SHA-256 is `dfd6e5255c65bb3fd688b6f3519de27ccda82017ed319405bdb63281d2dbe5a6`. All 193 listed artifact rows do verify and 194 files exist including the manifest, so this is a metadata-claim error rather than fabricated artifact data. | Independent hash + manifest row check |
| Low–Medium | **Stale current-state verification wording.** `memory-bank/plans/2026-12-23-real-project-a-grade/verification.md:78` states the external rater recorded 84.0/B and "a new external re-rating is deferred (no Grade A or new score claim yet)" while the same file later records the 88.0/B final rating and the tree's activeContext says a new external rating of the corrected tree is next. The stale-claim detector misses this because the phrase "new external re-rating" is treated as allowed future scope. | Read of `verification.md` + direct call to `stale_current_claim_problems` returned `[]` for line 78 |
| Low–Medium | **Eval realism gap: manual-only skills in synthetic trigger menu.** 9 of 17 skills (`grill-with-docs`, `handoff`, `implement`, `implement-spec`, `retro`, `setup-matt-pocock-skills`, `to-spec`, `to-tickets`, `triage`) set `disable-model-invocation: true`; 36/68 trigger cases target them. `scripts/eval_skills.py` live mode builds a synthetic 17-skill menu from overrides and prompts the model directly, so those cases cannot represent actual harness skill loading. The harness evidence explicitly shows only 8 model-invocable kit skills. | `SKILL.md` scan; `evals/cases.json`; `scripts/eval_skills.py:868-885`; `harness-2026-12-23.md` |
| Low | **Final commit K lacks a fresh review append after round-4 J blocker.** The fresh review chain ends at J with R4-01 (archive not actually rebuilt) blocking; K rebuilds the archive/sidecar and fixes Ledgerly stale plan, and those are independently verified here, but no fresh reviewer append at K exists in `kit-review-fresh.md`. | `kit-review-fresh.md` tail; git log K |
| Low | **Stale rationale in current 88.0 summary.** `verification.md:93` still says the 88.0 deciding Verification 17 rationale includes "aggregate-only outputs", although the official raw-answer-backed rerun is now preserved; the original aggregate-only run is explicitly historical. | `verification.md:93`; raw rerun artifacts parsed |
| Low | **Context fast-path weight.** `SESSION.md` is 59.6 KB / 20 entries (at threshold), `activeContext.md` 5.4 KB; fast path reads both; README/HANDOVER duplicate large portions. | `wc -l -c` |
| Low | **Eval runner is prompt classification, not harness invocation.** The live trigger runner calls `omp --model M -p "<menu prompt>"` and parses a one-word choice; it does not check `skill://` loading. Raw outputs are short one-word answers (max 25 chars), consistent with runner design and honestly labeled as synthetic-menu limit in most current docs. | `eval_skills.py` live_checks; raw JSONL; live-probe/harness docs |
| Info | **Docker full-container snapshot had 2 verify failures** due to a concurrent missing rerun file; disclosed in `docker-2026-12-23.md` and now resolved on host. Targeted Linux checks all passed; not a current defect. | Docker evidence |
| Info | **Parked items are honestly labeled** throughout current docs: macOS, remote CI/push, live Codex/AntiGravity, human manual Ledgerly UI/spreadsheet checks, further paid/new external rating. | activeContext, HANDOVER, README, verification |

### Positive observations

- The kit is materially validated on a real project: Ledgerly's CSV feature spans service/models/CLI/HTTP/web/docs with 60 tests, 10 real behavioral gates, fresh review F1–F7 (including a real Windows CRLF bug), remediation, re-review, and byte-identical evidence pack at Ledgerly HEAD.
- Raw live evidence is independently parseable and truthful: 204 records / 68 cases × 3, 203/204 passed, 0 parse errors, 0 secret hits, 0 table mismatches; the single `none` trial is preserved rather than retried away.
- The A/B result is honestly reported as null/ceiling with 0 skill reads, and 193/193 artifact hashes verify; hidden tests and per-run logs are preserved.
- Installer and payload are genuinely no-clobber/force/dry-run/spaces-safe in my temp tests; generated `verify-*` coexistence works.
- Archive integrity is exact: SHA/zip test/467-file parity/19 `SKILL.md`/external sidecar all match commit K; no caches/secrets in the archive.

## Parked / unverified items

- Live Codex runtime skill load in temp home (recorded as blocked/unobservable; `codex` exec 403) and AntiGravity CLI/runtime (CLI absent).
- Remote CI matrix and any push (no confirmation; no push performed).
- Real macOS runtime (Bash 3.2.57 Linux and Docker Debian 13 proofs recorded instead).
- Human manual Ledgerly visual/mobile styling and spreadsheet-open checks (`Manual: not performed`); scripted headless Chrome CDP and 390px JSON evidence exist separately.
- Further paid model evaluations and a new external fresh-context rating of the corrected final tree (this report is an independent evaluation of K, but no paid/live model calls were run by me).
- Full-container `verify.py` after the missing rerun file was added has not been re-run in Docker; host full verify is 322/0.

## Next actions

1. Fix the harness/AB manifest hash to `dfd6e525...` and state 194 files = 193 manifest rows + manifest, or regenerate the manifest hash only if the manifest itself changes.
2. Remove/update the stale 84.0/re-rating-deferred sentence and aggregate-only rationale in `verification.md`; add those exact strings to stale-claim checker negative probes so the detector catches them.
3. Clarify in README/README.payload/HANDOVER/plan that 9 of 17 skills are manual-only and excluded from the real harness model menu; report trigger eval as 32 model-invocable cases + 36 synthetic manual-only cases (or rerun a real harness trigger test for the 8 model-invocable skills and label the rest description discrimination).
4. Have a fresh reviewer append a final review at K (or record that this independent verdict is the final review) and close the J R4-01/R4-02 chain explicitly.
5. Consider archiving the oldest SESSION entries once the threshold is crossed and trimming activeContext historical rating noise for faster recovery.
6. Optionally re-run full Docker verify now that `evals/results-live-2026-12-23-rerun.md` exists, to turn the disclosed snapshot limitation into a green proof.

---
*Independent table written 2026-12-23 before opening `RATING.md`/`RATING-EVIDENCE.md` or prior rating reports. This report is the only file I wrote; no commit was made.*

## Post-independence comparison to recorded ratings

*This section was appended only after the independent table above was written; it did not change any score.*

After fixing the independent table at **85.5/100 (B)**, I opened `RATING.md`, `RATING-EVIDENCE.md`, and the prior raw final report `evidence/rater/raw-report-2026-12-23-final.md`. The recorded current headline is **88.0/100 (B)** on frozen `eb5e88cd62ab65ee832e70de16daff6645282687`, with prior 86.5/B at `4253dd7`, 84.0/B at `f95dfe4`, and plain-agent 85/B at `25a8f63` historical. That recorded rating is for a different snapshot (commit `eb5e88c`), not for final commit `ecff964`.

Recorded 88.0 criteria vs my independent criteria on `ecff964`:

| Criterion | Weight | Recorded 88.0 (`eb5e88c`) | My independent (`ecff964`) | Main difference |
|---|---:|---:|---:|---|
| Workflow architecture | 15 | 14 | **14.0** | Same; both credit the end-to-end Ledgerly pipeline. |
| Install and distribution | 15 | 14 | **14.0** | Same; archive K parity/sidecar and Docker/Bash 3.2 evidence verified. |
| Verification and evidence integrity | 20 | 17 | **16.5** | Raw live JSONL is now present (an improvement), but I found a concrete false manifest SHA in harness/AB docs, a stale `verification.md:78` current-state claim, no post-J review append at K, and the manual-only synthetic-menu gap. |
| Skill quality and provenance | 15 | 13.5 | **14.0** | I treated the pinned-lock/offline provenance and upstream skill bodies as strong; I did not penalize lack of network re-fetch beyond noting it. |
| Context economy | 10 | 8.5 | **8.0** | SESSION grew from ~53 KB/18 entries at `eb5e88c` to ~59.6 KB/20 entries at `ecff964`, increasing fast-path cost. |
| Continuity and memory bank | 10 | 9 | **9.0** | Same; bank validator 100/0, recover/archive behavior demonstrated, Ledgerly bank 31/0. |
| Documentation honesty | 10 | 8.5 | **7.5** | Beyond the prior findings, I found the wrong manifest hash in harness/AB docs (also repeated as `cd62...` in the prior raw final report), `verification.md:78`'s stale 84.0/re-rating-deferred sentence, `RATING.md:3` calling `eb5e88c` the "final frozen tree" while K is final, and `RATING.md:144` still saying Ledgerly `plan.md` carries the stale re-review phrase after Ledgerly fixed it at `49c3cc0`. |
| Eval realism | 5 | 3.5 | **2.5** | The prior report noted the synthetic menu and null A/B; I additionally found that 36/68 trigger cases target 9 `disable-model-invocation: true` manual-only skills that are absent from the real harness model menu, making over half the trigger set synthetic-only. The raw rerun improves auditability but does not fix that realism gap. |
| **Total** | **100** | **88.0** | **85.5** | Both Grade B; both below A; no P0 integrity defect found. |

**Why my score is lower despite new raw evidence:** the official raw rerun genuinely strengthens auditability (203/204 trials, 0 parse errors, 0 table mismatches, 0 secrets), and K's archive is byte-exact. However, I weight the manual-only trigger-eval realism gap heavily for the 5-point Eval realism criterion, and I found concrete documentation-accuracy defects that the recorded rating either repeated or missed (notably the wrong `MANIFEST.md` SHA, which also appears in the prior raw final report). I did not adjust any score to match the recorded 88.0 or any earlier grade; the recorded 88.0 remains a valid rating of the earlier `eb5e88c` snapshot, while this report is an independent rating of `ecff964`.

**Rater-audit comparison:** the recorded raw final report (`raw-report-2026-12-23-final.md`, SHA `9d79b7e4...`) is preserved unedited and matches prompt/metadata references; its claim that `MANIFEST.md` SHA is `cd62b902...` is contradicted by the current file (`dfd6e525...`) and was not corrected there, consistent with the “raw reports untouched” rule. `RATING.md`/`RATING-EVIDENCE.md` record the 88.0 snapshot honestly with historical ratings clearly separated, but contain the residual current-state inaccuracies listed above. No prior report or `RATING*.md` file was modified by me.
