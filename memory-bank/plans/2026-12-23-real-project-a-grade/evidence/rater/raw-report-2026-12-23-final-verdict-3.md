# Independent external evaluation — final verdict 3 (2026-12-23)

**Evaluator:** external fresh-context agent (rater-8), no prior context on this repository; did not build or review any of these changes.
**Date:** 2026-12-23.
**Independence:** this report's scores and table were formed and written from the actual tree, evidence files and commands I ran, **before** reading `RATING.md`, `RATING-EVIDENCE.md`, or any previously recorded rating/score values (some prior numbers were incidentally visible in `README.md`, plan/activeContext prose and historical evidence headers while gathering context; they were ignored and no score was adjusted to match them). A post-hoc comparison, if any, is appended only after the independent table and never changes it.
**Write scope:** this file only. No code, docs, skills, Ledgerly or kit files were modified; no commit, no push; no paid model calls and no `eval_skills.py --live`. Temp directories were used for installer/payload smokes; py_compile caches created during checking were removed afterwards.

## 1. Rated SHAs and artifacts

| Object | Expected | Verified |
|---|---|---|
| Kit frozen snapshot | `00655c01ae657267f1864c98f11d1e4e5fcc29c0` | `git rev-parse HEAD` = `00655c01ae657267f1864c98f11d1e4e5fcc29c0`; `git status --porcelain` empty |
| Ledgerly validation vehicle | `49c3cc0e887b6f1645d3e624f6ae221c31c6cede` | `git rev-parse HEAD` = `49c3cc0e887b6f1645d3e624f6ae221c31c6cede`; `git status --porcelain` empty |
| Release archive | `D:/Github/skills-2026-12-23.zip` | 4,755,688 bytes; sha256 `44ae741b8670389fc44b5ed05032f9395948a312d994b4d4eeed707e0e627642` matches external sidecar `D:/Github/skills-2026-12-23.zip.sha256` |
| Archive integrity | unzip -t / zipfile.testzip | `unzip -t` exit 0 "No errors detected"; `zipfile.testzip()` = `None` |
| Archive contents | 588 entries / 588 files / 19 `SKILL.md` | 588/588/19 confirmed (17 root skills + `optional/writing-plans/SKILL.md` + `evidence/e2e/ledgerly-skill/SKILL.md`) |
| Archive parity | 0 diffs vs commit T `git archive` | 588 vs 588, no missing/extra, 0 content diffs; `install.ps1` CRLF (80 CRLF / 80 LF) per `.gitattributes` |

Sidecar claims about size, hash, entry/file counts, `SKILL.md` count, integrity and parity all independently confirmed. Archive internal docs (README, HANDOVER, RATING, RATING-EVIDENCE, activeContext) consistently say current recorded rating 87.0/B at R `cd6f05b`, R is the rated tree, final archive is built from the final frozen commit tree with external sidecar, and no Grade A claim — truthful relative to the tree.

## 2. Method and commands actually run (exact results)

### Kit checks (repo root, `PYTHONDONTWRITEBYTECODE=1` where applicable)

| Command | Exit | Observed |
|---|---:|---|
| `python scripts/verify.py` | 0 | **356 passed, 0 failed** |
| `python scripts/verify.py --check docs` | 0 | **109 passed, 0 failed** |
| `python scripts/verify_feature.py 2026-12-22-mega-improvement` | 0 | **F1–F11 PASS** (11 gates) |
| `python scripts/eval_skills.py --static` | 0 | **static: 66/66 checks passed, 0 failed** |
| `python scripts/eval_skills.py --outcome` | 0 | **outcome: 7 passed, 0 failed, 0 pending** |
| `python scripts/sync-skills.py --check` | 0 | `OK: 17 bundled skills, 2 sources, 17 description overrides, 0 pending pin(s); lockfile bodies and descriptions match` |
| `python scripts/validate_memory_bank.py .` | 0 | **130 passed, 0 failed** |
| `bash -n install.sh scripts/*.sh` | 0 | OK |
| `python -m py_compile install.py scripts/*.py` | 0 | OK (caches removed afterwards) |

### Installer / payload smokes (temp dirs only)

| Scenario | Exit | Observed |
|---|---:|---|
| `--target omp --home T` | 0 | 17 `SKILL.md`; `.omp/agent/{skills,commands}` |
| `--target claude --home T` | 0 | 17 `SKILL.md`; `.claude/{skills,commands}` |
| `--target codex --home T` | 0 | 17 skills + 10 command wrappers = 27 `SKILL.md`; `.agents/skills` |
| `--target antigravity --home T` | 0 | 17 + 10 wrappers = 27 `SKILL.md`; `.gemini/config/skills` |
| `--target all --home T` (from temp project) | 0 | all five targets incl. project `.agents`; stderr note about project inclusion |
| `--target project` standalone (temp project) | 0 | 27 dirs in `.agents/skills` (17 skills + 10 wrappers), 10 raw commands in `.agents/commands`, **no `.opencode`**; stderr note |
| `--target project --payload T` | 0 | 17 skills (no wrappers), 10 `.opencode/commands` + 10 `.agents/commands`, payload files; stderr note; static **48/48**, outcome **7/0/0**, bank **8/0** (payload layout) |
| `--target project --dry-run` (path with spaces) | 0 | 0 files written; preview only |
| install in `proj space` | 0 | 27 skills; spaces handled |
| re-run without `--force` after local edit | 0 | 37 "skip existing" lines; local edit preserved (no clobber) |
| re-run with `--force` | 0 | local edit replaced with upstream content |

### Live/eval artifacts (re-parsed independently, not just read as prose)

| Artifact | Records / cases | Result | Matches recorded claims |
|---|---|---|---|
| `raw-live-2026-12-23.jsonl.gz` | 204 / 68 | 203 passed, 0 errors | Yes: raw rerun 203/204, 68/68 cases ≥0.5; 0 table mismatches |
| `raw-live-realmodel-2026-12-23.jsonl.gz` | 96 / 32 | 96 passed, 0 errors | Yes: DeepSeek real-menu 96/96; 0 table mismatches |
| `raw-live-realmodel-glm-5.4-2026-12-23.jsonl.gz` | 96 / 32 | 95 passed, 0 errors | Yes: GLM 95/96, one false-positive negative (`memory-bank-management-neg-en-train` 2/3); 0 table mismatches |
| `raw-live-realmodel-copilot-2026-12-23.jsonl.gz` | 96 / 32 | 69 passed, 27 errors | Yes: copilot 27/32 cases, 69/96 trials, 27 token-limit failures; 0 table mismatches |
| Harness render gz | control/kit | 286/294 parsed `<skills>` entries; 365/373 total `- ` lines (3 preamble bullets before `<skills>`; 362/370 excluding them) | Yes (wording "listing bullet lines" is slightly loose since the 362/370 includes non-skill bullets, but totals are accurate) |
| A/B `artifacts/` | 194 files, 2,726,286 B | `MANIFEST.md` sha256 `bdb2714ff05217f6b7c085598d661bbe91acec910b9d4850e0d7d225f3da35a9` | Matches recorded manifest hash and 194-file claim |
| `skill-following/` | 89 files, 1,449,941 B | report sha256 `6c53253c1031017125f9552f1e26c0092cc076813461f14729bed73f2bbfa314`; overall null 0/3 vs 0/3, subchecks kit 3/3 vs control 0/3, kit read `skill://grilling` 3/3, control read `skill://grill-me` 3/3 | Matches recorded claims; honest null with limits |
| Rater-7 raw report | — | sha256 `38046bd8e51cf4da28d458165b109503505220a03e34765854bd0a8a8b95d59f` | Matches recorded hash |
| GLM results / raw gz | — | sha256 `13d6405a...` / `9ec91342...` | Match recorded hashes |

### Ledgerly (read-only)

| Command | Exit | Observed |
|---|---:|---|
| `python scripts/check.py` | 0 | 60 tests OK, CLI smoke passed, "All checks passed." |
| `python -m unittest discover -s tests` | 0 | Ran 60 tests, OK |
| `node --check web/app.js` | 0 | OK |
| `python scripts/verify_feature.py memory-bank/plans/2026-12-23-csv-export` | 0 | **F1–F10 PASS** |
| `python scripts/eval_skills.py --static` | 0 | **48/48** |
| `python scripts/eval_skills.py --outcome` | 0 | **7 passed, 0 failed, 0 pending** |
| `python scripts/validate_memory_bank.py .` | 0 | **31 passed, 0 failed** |
| Evidence-pack parity vs Ledgerly `49c3cc0` | — | 24/24 plan files byte-identical, 3/3 docs subset byte-identical, generated `verify-ledgerly/SKILL.md` byte-identical; 0 missing/diffs |
| Tracked caches / stray files | — | no tracked `__pycache__`/`.pyc`; `.scratch/` is tracked planning output; working tree clean |

## 3. Independent criterion table (formed before reading prior ratings)

| # | Criterion (weight) | Score | Evidence and reasoning |
|---|---|---:|---|
| 1 | Workflow architecture and artifact model (15) | **14.0** | Coherent seven-stage pipeline (`recover→discover→define→plan→build→verify→learn`) with owner/artifact/gate per stage (`PIPELINE.md`), always-on `RULES.md`, 10 commands, two playbooks, 12 templates, fail-closed `features.json` gates, fresh-context review requirement, generated `verify-<app>` skill, memory-bank. Ledgerly exercises the full chain end to end: discovery/research/spec/5 tickets/plan/TDD/verification/convergence/review/review-fresh/handoff/retro, 60 tests, and a real fresh review that found and fixed a High CRLF bug (F1/F2) with red→green proof. Deductions: stages 1–3 share one context; enforcement is procedural (commands are prompts); the `implement-spec` integration exercise is a bounded 2-ticket temp clone without tracker/PR/code-review agent. |
| 2 | Install and distribution (15) | **14.0** | Copy-only stdlib `install.py` (600 lines) + Bash/PowerShell wrappers; all five targets + `all` verified in temp homes; standalone project vs `--payload` command-path distinction verified by execution and documented correctly; 17 skills/10 commands; no wrapper pollution in payload; generated `verify-*` excluded from payload skill count; no-clobber, `--force`, `--dry-run`, spaces, and stderr notes verified; archive/sidecar hash, integrity, 588/588/19 counts and 0-diff parity verified; CI matrix and PR-only sync workflow statically sound; bash -n/py_compile clean. Deductions: macOS/remote CI and live Codex/AntiGravity runtime are parked (honest, not hidden); Codex/AntiGravity get 10 command-skill wrappers as a workaround rather than native commands. |
| 3 | Verification and evidence integrity (20) | **17.5** | Strongest area. All deterministic gates re-run green (verify 356/0, docs 109/0, 11 gates, static 66/66, outcome 7/0/0, sync OK, bank 130/0). Raw live JSONL preserved for all four runs and independently re-parsed (204/68, 96/32, 96/32, 96/32; 203/96/95/69 passes; 0/0/0/27 errors) with 0 per-case table mismatches; GLM false positive and copilot failures reported accurately; harness counts re-derived from render gz; A/B manifest hash and 194-file count confirmed; skill-following 89 files/1,449,941 B and null result confirmed; provenance 16/17 online with 1 blocked clearly labelled; Bash 3.2.57 and Docker proofs recorded with the container's 2 full-verify failures honestly explained; Ledgerly pack parity 24/24 + 3/3 + skill confirmed; fresh review chain shows real findings, red/green mutation probes, and remediation. Deductions: verification is author-run (only the external rating supplies independence); `verify.py` is a 4.5k-line single-file lexical/regex monolith whose many doc-phrase checks are self-referential and brittle; some evidence (implement-spec sessions) is temp-only and not preserved in-repo; `kit-fixes` "Final gates (current working tree)" 350/0 is now stale vs 356/0. |
| 4 | Skill quality and provenance (15) | **13.5** | 17 skills pinned to full upstream SHAs with `sources.lock.json`; `sync-skills.py --check` verifies tree/body/description parity; 16/17 online verified (16/16 trees + bodies) and 1/17 blocked private source explicitly labelled; per-skill LICENSE; descriptions adapted via overrides with negative boundaries and Cantonese/mixed triggers, budget 4,543 < 5,000; real-menu evals show 8 model-invocable skills at 96/96 (DeepSeek) and 95/96 (GLM), 9 manual-only correctly hidden. Deductions: skill bodies are upstream snapshots (quality not independently authored); `memory-bank-management` has documented upstream divergence (`uv` commands, missing `templates.obsidian/`); provenance 1/17 unverified; skill-level eval evidence is trigger-choice, not semantic quality; skill-following A/B is overall null. |
| 5 | Context economy (10) | **8.5** | Terse `activeContext.md` (27 lines/3.8 KB), 46-line `SESSION-INDEX`, 115-line README, 60-line RATING, 42-line RATING-EVIDENCE; history moved to `docs/`; fast-path read order defined; context-hygiene and playbook-to-todo rules; docs-trim metrics recorded. Deductions: README (12.4 KB), HANDOVER (11.4 KB), RATING/RATING-EVIDENCE (8.5 KB each), plan/verification/risks/tickets (7–15 KB each) are still dense and repetitive; evidence tree is ~281 MB and plans are verbose; activeContext is good but recovery still points to many large docs. |
| 6 | Continuity and memory bank (10) | **9.0** | Complete bank: projectbrief, activeContext, SESSION-INDEX (15 current + 11 archived), append-only SESSION, master-plan, systemPatterns, techContext, GLOSSARY, per-day logs, archive; validation script 130/0; recovery order, >20 archive rule, concurrency rules, compaction rule, handoff skill; Ledgerly also used the bank (31/0). Deductions: SESSION-INDEX links all entries to the same file without anchors; SESSION.md (51 KB) and daily log (49 KB) are large; bank is heavily kit-self-referential. |
| 7 | Documentation honesty and maintainability (10) | **8.5** | Unusually candid: parked items, partial provenance, temp-only implement-spec, eval realism ceiling, 0.0 pp A/B lift, null skill-following result, GLM false positive, copilot token-limit failures, upstream divergence, and the sensor monolith are all disclosed. Stale-claim/link/archive checks plus mutation probes in `verify.py`; archive metadata kept out of current docs and in the sidecar; README project-target table fixed; archive internal docs truthful. Deductions: docs are verbose/repetitive and many historical files retain old "current" ratings (labelled historical, but noisy); `kit-fixes` 350/0 "current working tree" is stale; 4.5k-line `verify.py` with hard-coded phrase lists is a maintainability burden; self-referential doc checks can pass while prose drifts. |
| 8 | Eval realism (5) | **3.5** | Real-menu trigger eval (8 model-invocable skills, 32 cases×3) on two strong models plus a provider-limited third; raw artifacts preserved; task-level A/B on Ledgerly with hidden tests (12 runs, 6/6 vs 6/6, 0.0 pp lift) honestly reports no ceiling lift; pre-registered skill-following A/B (2×3) reports null overall with structural subchecks; `implement-spec` temp-clone exercise; Ledgerly itself is a real built feature with fresh review. Deductions: trigger evals are still a synthetic single-prompt menu-choice harness (not real harness routing), 9 manual-only skills untriggered, no demonstrated task capability lift, skill-following control arm had omp's bundled `grill-me`, and implement-spec was temp-only. |

**Total: 88.5 / 100 — Grade B (80–89). Confidence: high (~0.85). No P0 findings.**
**Deciding criterion:** Verification and evidence integrity (criterion 3) is the strongest and most distinguishing; the score stays B rather than A because eval realism is structurally bounded (criterion 8, 3.5/5), skill-quality evidence is upstream/trigger-only (criterion 4, 13.5/15), and context economy/maintainability remain constrained by verbose docs and the 4.5k-line sensor (criteria 5 and 7, 8.5/10 each).

## 4. Key findings and risks

| ID | Severity | Finding | Assessment |
|---|---|---|---|
| R8-01 | Info | Frozen SHAs, archive hash, integrity, 588/588/19 counts and 0-diff parity all verified | Pass |
| R8-02 | Low | `evidence/kit-fixes-2026-12-23.md` "Final gates (current working tree)" records verify 350/0, docs 103/0, SESSION-INDEX 14 current; current tree is 356/0, docs 109/0, 15 current after the later skill-following A/B integration | Minor stale evidence heading; SESSION entry 15 and docs-trim carry the newer counts; no current doc repeats the old counts as current |
| R8-03 | Low | Harness evidence says "362/370 rendered `- ` bullet lines in the skill-listing section"; those counts are all `- ` lines in the render minus 3 preamble bullets, including non-skill bullets outside `<skills>` | Totals and parsed 286/294 `<skills>` entries are accurate; wording is loose |
| R8-04 | Low | `verify.py` is a ~4,564-line single file with many lexical doc-phrase checks and self-referential fixtures; `pages/skills-pipeline.html` is 205 KB | Maintainability and brittleness risk; no functional failure observed |
| R8-05 | Low | Provenance is 16/17 online; `wedsamuel1230/hook` private/404/auth-blocked | Honestly labelled; upstream tree/body for 1 skill cannot be independently confirmed |
| R8-06 | Low | Eval realism ceiling: synthetic 8-skill single-prompt trigger menu; task A/B 0.0 pp lift; skill-following overall null 0/3 vs 0/3 | Explicitly stated; no capability claim made |
| R8-07 | Low | `implement-spec` exercise ran on a temp clone only; session JSONLs live in a temp path not preserved in-repo (report has sizes/hashes) | Bounded claim; not production Ledgerly; tracker/PR/code-review skipped as recorded |
| R8-08 | Low | Context/docs remain large and repetitive despite trim (README 12.4 KB, plan/tickets/risks/verification 7–15 KB each, evidence 281 MB) | Hurts context economy slightly; activeContext/SESSION-INDEX are terse |
| R8-09 | Info | Ledgerly evidence pack parity verified (24/24 + 3/3 + generated skill), all 60 tests / 10 gates / 48/48 / 7/0/0 / 31/0 green; `.scratch/` tracked planning output and clean tree | Pass |

## 5. Parked / unverified items (accepted as labelled, not penalised beyond stated scope)

- Remote CI matrix and any push — parked pending owner confirmation; workflow only statically checked.
- macOS runtime — parked; real GNU Bash 3.2.57 Linux and Docker Linux proofs recorded instead.
- Live Codex temp-home skill load and AntiGravity runtime — parked.
- Human manual Ledgerly UI visual/mobile and spreadsheet-open checks — parked (`Manual: not performed`), scripted 390px Chrome check recorded.
- Further paid model evals and a new external fresh-context rating — require approval + pinned model; recorded artifacts inspected, no paid calls run by this evaluator.
- `wedsamuel1230/hook` upstream provenance — blocked without credentials (1/17).

## 6. Next actions (priority order)

1. Refresh or relabel the `kit-fixes` "Final gates (current working tree)" block (350/0, 14 current) to point to SESSION entry 15 / current counts so no evidence file reads as current when it is historical.
2. Tighten the harness-count wording ("total `- ` lines in render minus 3 preamble bullets" rather than "skill-listing section").
3. Consider splitting `scripts/verify.py` into category modules and moving doc-phrase checks to data tables; keep the same fail-closed behavior.
4. If a higher grade is sought: preserve `implement-spec` session JSONLs in-repo, run one non-synthetic harness-routing eval (not just menu choice), and reduce duplicate large docs (README/HANDOVER/RATING/plan prose) while keeping activeContext/SESSION-INDEX terse.
5. No P0/P1 defects found; no code changes required for correctness of the frozen snapshot or archive.

## 7. Post-hoc comparison (after independent table was written; scores unchanged)

Only after writing sections 1–6 above did I open `RATING.md` / `RATING-EVIDENCE.md`:

| Criterion | Prior recorded (rater-7, R `cd6f05b`) | This report (rater-8, T `00655c0`) | Delta |
|---|---:|---:|---:|
| Workflow architecture | 13.5 | 14.0 | +0.5 |
| Install and distribution | 14.0 | 14.0 | 0.0 |
| Verification and evidence | 17.5 | 17.5 | 0.0 |
| Skill quality and provenance | 13.5 | 13.5 | 0.0 |
| Context economy | 8.5 | 8.5 | 0.0 |
| Continuity and memory bank | 8.5 | 9.0 | +0.5 |
| Documentation honesty and maintainability | 8.0 | 8.5 | +0.5 |
| Eval realism | 3.5 | 3.5 | 0.0 |
| **Total** | **87.0 (B)** | **88.5 (B)** | **+1.5** |

Notes: the prior verdict was recorded at R `cd6f05b`; this evaluation covers the later frozen tree T `00655c0`, which includes the post-R archive-doc and README project-table fixes and the integrated skill-following A/B artifact (all independently verified here). The +0.5 on docs reflects the verified README project-table and archive-sidecar fixes plus the honest null A/B integration; the +0.5 on continuity reflects the added SESSION-INDEX (15 current + 11 archived) and bank 130/0 validation; the +0.5 on workflow reflects the end-to-end Ledgerly artifact chain re-verified here. The table in section 3 was not changed. Both verdicts agree: Grade B, high confidence, no P0, deciding factor eval realism ceiling plus partial provenance / monolith maintainability.
