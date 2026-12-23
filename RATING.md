# Rating: engineering skill pipeline

**Tree:** 2026-12-23 frozen tree, commit K (`ecff964681c5be5cd6f034bd7337085ad0d9b912`); **rating date:** 2026-12-23
**Rated commit:** `ecff964681c5be5cd6f034bd7337085ad0d9b912` (independent external fresh-context verdict; prior external 88.0/B on `eb5e88cd62ab65ee832e70de16daff6645282687`, 86.5/B on `4253dd70d087441b4318253f845d10e26ec9e3c2`, 84.0/B on `f95dfe460aecc50ee044761c4c6eebf243f2139c` and prior plain-agent 85/B on `25a8f632ac3a956fc700ca063d3651b5c371be40` are historical)
**Primary method:** independent external fresh-context evaluation of the frozen tree; scores were formed and written before opening prior rating files.
**Current headline:** **85.5 / 100 (B)**, confidence medium-high, from the external fresh-context verdict on the 2026-12-23 tree at `ecff964`.
**Historical headlines:** **88.0 / 100 (B)** on `eb5e88c`; **86.5 / 100 (B)** on `4253dd7`; **84.0 / 100 (B)** on `f95dfe4`; **85 / 100 (B — high B, borderline A)** on the 2026-12-22 tree at `25a8f63` (fresh plain-agent re-rating); earlier scores were 76/75/73/72/71/70/68 (agent G 76, agent F criteria table 75).

The recorded current rating is the independent external fresh-context verdict `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/rater/raw-report-2026-12-23-verdict.md` (raw, unedited; sha256 `dfe44702ef4b7f15cc3a2ccec91d7068a2914c18300e7a3b5bf845a358cadc86`), with prompt `evidence/rater/prompt-2026-12-23-verdict.md` and metadata `evidence/rater/metadata-2026-12-23-verdict.md`. Prior reports: `evidence/rater/raw-report-2026-12-23-final.md` (88.0/B, `eb5e88c`, sha256 `9d79b7e4...`), `evidence/rater/raw-report-2026-12-23-rerating.md` (86.5/B, `4253dd7`, sha256 `ec9f0974...`), `evidence/rater/raw-report-2026-12-23.md` (84.0/B, `f95dfe4`, sha256 `af6cedfb...`) and `memory-bank/plans/2026-12-22-mega-improvement/rating-2026-12-22.md` (85/B, `25a8f63`). This is a **B**, not an A or S claim.

**Round-5 corrections applied after the 85.5/B verdict are in this frozen tree** (no new rating is claimed for the corrected tree): updated current rating/pointers to 85.5/B at commit K `ecff964`; corrected `MANIFEST.md` SHA-256 in harness/AB evidence to `dfd6e5255c65bb3fd688b6f3519de27ccda82017ed319405bdb63281d2dbe5a6` (193 listed artifact rows plus manifest = 194 files, 2.6 MiB); corrected stale `verification.md` 84.0/deferred and aggregate-only rationale wording; corrected Ledgerly current state to `49c3cc0e887b6f1645d3e624f6ae221c31c6cede` and removed the stale plan-pending note; archived oldest SESSION entries to `memory-bank/archive/sessions-2026.md` keeping latest 10; integrated the authoritative real-menu eval (`evals/results-live-2026-12-23-realmodel.md`: 8 model-invocable skills, 32/32 cases ≥0.5, 96/96 trials, 8 skills avg 1.00; 36 manual-only cases skipped for 9 `disable-model-invocation: true` command-driven skills; raw JSONL 96 records, 0 parse errors/secrets; no cherry-pick) while keeping earlier 68-case synthetic-menu runs historical; and built the final release archive from this frozen final commit (M) tree with external sidecar `D:/Github/skills-2026-12-23.zip.sha256`. The archive inspected by the verdict rater at K (`5d0355567dbeda38513d3c60b165ea5eb45909e694eae7178411bc4b81f527b9`, 3,301,945 bytes, 467 entries/files, 19 `SKILL.md`, 0 parity diffs vs K export) is historical/superseded; no old hash/size/entry count is claimed current. The round-5 final review append at L `dabdd975` is committed in this frozen tree (commit M); next step is a new external fresh-context rating of the corrected tree; no Grade A claim.

## Latest criteria (external fresh-context verdict, 2026-12-23 tree at `ecff964`)

| Criterion | Weight | Score |
|---|---|---|
| Workflow architecture and artifact model | 15 | 14.0 |
| Install and distribution | 15 | 14.0 |
| Verification and evidence integrity | 20 | 16.5 |
| Skill quality and provenance | 15 | 14.0 |
| Context economy | 10 | 8.0 |
| Continuity and memory bank | 10 | 9.0 |
| Documentation honesty and maintainability | 10 | 7.5 |
| Eval realism | 5 | 2.5 |
| **Total** | **100** | **85.5** |

Arithmetic check: 14.0 + 14.0 + 16.5 + 14.0 + 8.0 + 9.0 + 7.5 + 2.5 = **85.5**. Grade **B**, confidence medium-high. Deciding criteria at frozen K: Verification/evidence integrity 16.5 (wrong manifest hash in harness/AB docs; stale verification wording and aggregate-only rationale; no post-J fresh review append at K), Eval realism 2.5 (9 of 17 skills are `disable-model-invocation: true` manual-only and 36/68 trigger cases target them through the synthetic 17-skill menu while the real harness exposes only 8 model-invocable kit skills; A/B null lift and narrow second-model subset), reinforced by Documentation honesty 7.5; no P0 integrity defect. The official raw-answer-backed rerun (203/204, 204 raw JSONL records, 0 mismatches/secrets) and K archive parity are genuine strengths but did not close those gaps at K. After the verdict, the real-menu run recorded 32/32 cases ≥0.5 and 96/96 trials on all 8 model-invocable skills (8 skills avg 1.00), skipping 36 manual-only cases; this addresses model-invocable auto-trigger realism while manual-only skills remain command-driven and out of auto-trigger scope. A/B null lift and the narrow second-model subset remain, and no new rating is claimed until final review and a fresh external rating of the corrected tree.

What the external verdict rater ran on frozen K `ecff964`: `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py` **322 passed, 0 failed**; `verify_feature.py 2026-12-22-mega-improvement` **11/11 PASS**; `eval_skills.py --static` **66/66**; `--outcome` **7 passed, 0 failed, 0 pending**; `sync-skills.py --check` OK; `validate_memory_bank.py .` **100 passed, 0 failed**; `bash -n` and `py_compile` OK; temp installer/payload checks all targets plus generated `verify-ledgerly` static 48/48; archive `unzip -t`/`testzip()` clean, 467 entries/files, 19 `SKILL.md`, 0 parity diffs vs K export; raw rerun 204 records / 68 cases ×3, 203 passed, 1 failed (`implement-pos-en-train` 2/3, third `none`), 0 parse errors, 193/193 manifest rows verified (194 files incl manifest), second-model 18/24 correct/2 parsed wrong/4 unparseable, harness counts 286/294 parsed `<skills>` entries out of 362/370 exact bullet lines, Ledgerly 60 tests, 10/10 gates, 48/48 static, 7/0/0 outcome, 31/0 bank, pack byte-identical at `49c3cc0`. Limits/parked: single-model synthetic/manual-only trigger realism, no positive task-level lift, macOS/remote CI, live Codex/AntiGravity, human manual UI/spreadsheet checks, further paid/new rating.

## Prior criteria (external fresh-context final rating, 2026-12-23 tree at `eb5e88c`)

| Criterion | Weight | Score |
|---|---|---|
| Workflow architecture and artifact model | 15 | 14 |
| Install and distribution | 15 | 14 |
| Verification and evidence integrity | 20 | 17 |
| Skill quality and provenance | 15 | 13.5 |
| Context economy | 10 | 8.5 |
| Continuity and memory bank | 10 | 9 |
| Documentation honesty and maintainability | 10 | 8.5 |
| Eval realism | 5 | 3.5 |
| **Total** | **100** | **88.0** |

Arithmetic check: 14 + 14 + 17 + 13.5 + 8.5 + 9 + 8.5 + 3.5 = **88.0**. Grade **B**, confidence medium-high. Deciding criteria at the rating snapshot: Verification/evidence integrity 17 (the original full live trigger eval preserved aggregate result tables only, not raw model responses; A/B null lift; no demonstrated skill outcome lift) and Eval realism 3.5 (no positive task-level lift; ceilings) kept the tree below A; no P0 integrity defect. Install 14 (Bash 3.2.57 Linux proof and archive parity; Docker proof recorded after the snapshot; macOS/remote CI parked), Continuity 9 and Docs 8.5 improved; harness count mislabel, stale-claim lexical misses and Ledgerly plan lag were noted (round-4 corrections address the kit issues). After the report, the raw-answer-backed official rerun recorded **203/204 trials** (one `none` choice on `implement-pos-en-train`, implement avg 0.92, other 16 skills 1.00; 204 raw JSONL records; no cherry-pick) and Docker Linux proof was recorded (`evidence/docker-2026-12-23.md`); no new rating is claimed.

What the external final rater ran on frozen `eb5e88c`: `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py` **321 passed, 0 failed**; `verify.py --check docs` **75/0**; `verify_feature.py 2026-12-22-mega-improvement` **11/11 PASS**; `eval_skills.py --static` **66/66**; `eval_skills.py --outcome` **7 passed, 0 failed, 0 pending**; `sync-skills.py --check` OK; `validate_memory_bank.py .` **94 passed, 0 failed**; wrappers `bash -n` and `py_compile` OK; temp installer/payload checks all targets, payload 17 skills, 10+10 commands, generated `verify-ledgerly` static 48/48; archive sidecar SHA-256 matched (`7b681d...`), 459 entries/files, 19 `SKILL.md`, `unzip -t`/`testzip()` clean, 0 parity diffs vs `eb5e88c` export; live artifacts parsed 204/204 and second-model 18/24 correct, 2 parsed wrong, 4 unparseable; A/B manifest all 193 listed hashes/sizes matched; harness session B contained `skill://grilling`; Ledgerly 60 tests, 10/10 gates, 48/48 static, 7/0/0 outcome, 31/0 bank, byte-identical evidence pack. Limits at the rating snapshot: single-model trigger eval and aggregate-only full live outputs; small/ceiling A/B tasks with no skill reads in kit runs; macOS/remote CI/live Codex/AntiGravity and manual UI/spreadsheet checks parked at that snapshot.

## Prior criteria (prior external fresh-context re-rating, 2026-12-23 tree at `4253dd7`)

| Criterion | Weight | Score |
|---|---|---|
| Workflow architecture and artifact model | 15 | 14 |
| Install and distribution | 15 | 13.5 |
| Verification and evidence integrity | 20 | 17 |
| Skill quality and provenance | 15 | 13.5 |
| Context economy | 10 | 8.5 |
| Continuity and memory bank | 10 | 8.5 |
| Documentation honesty and maintainability | 10 | 8 |
| Eval realism | 5 | 3.5 |
| **Total** | **100** | **86.5** |

Arithmetic check: 14 + 13.5 + 17 + 13.5 + 8.5 + 8.5 + 8 + 3.5 = **86.5**. Grade **B**, confidence medium-high. Historical deciding criteria: Install/distribution 13.5 (macOS, Docker, remote CI unrun; archive built from commit E rather than final HEAD at rating time) and Verification/evidence integrity 17 (A/B auditability limited at re-rating; hidden tests/raw outputs/harness JSONL now preserved under `evidence/live/artifacts/` — 194 files, manifest/sha256, secret scan clean; limits recorded), reinforced by stale current-state docs at rating time and no demonstrated skill outcome lift; no P0 integrity defect.

What the external re-rater ran on frozen `4253dd7`: `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py` **315 passed, 0 failed**; `verify.py --check installer` 53/0, `--check verification` 50/0, `--check docs` 69/0; `verify_feature.py 2026-12-22-mega-improvement` **11/11 PASS**; `eval_skills.py --static` **66/66**; `eval_skills.py --outcome` **7 passed, 0 failed, 0 pending**; `sync-skills.py --check` OK; `validate_memory_bank.py .` **90 passed, 0 failed**; wrappers `bash -n` and `py_compile` OK; temp installer/payload checks including all targets, spaced paths, dry-run/no-clobber/force, and generated `verify-*` exclusion; live artifacts parsed to 204/204 and 18/24 correct/2 parsed wrong/4 unparseable for the copilot subset; Ledgerly 60 tests, 10/10 gates, 48/48 static, 7/0/0 outcome, 31/0 bank and byte-identical evidence pack.

**Round-2 evidence recorded before this re-rating:** real GNU Bash 3.2.57 Linux runtime (`evidence/bash32-2026-12-23.md`: syntax 6/6, `install.sh --target omp`/`all` exit 0, installer 53/0, verification 50/0, static 66/66); harness-level `omp` session observing `skill://grilling` loaded and followed (`evidence/live/harness-2026-12-23.md`); task-level A/B 12 runs (2 tasks × 2 arms × 3 trials, 6/6 vs 6/6, **0.0 pp lift** ceiling, no skill reads in kit runs — `evidence/live/ab-2026-12-23.md`); second-model subset on `github-copilot/gpt-4o-mini` 24 calls (11/12 cases ≥0.5, 18/24 correct, 2 parsed wrong, 4 unparseable, one 0/2 — `evidence/live/results-live-copilot-gpt-4o-mini-2026-12-23.md`); kit polish and audit trail. Limits remain: single-model A/B, small/ceiling tasks, no positive lift, synthetic-menu trigger eval; A/B/harness raw artifacts are preserved under `evidence/live/artifacts/` (194 files, manifest/sha256, secret scan clean).

## Prior criteria (external fresh-context rating, 2026-12-23 tree at `f95dfe4`)

| Criterion | Weight | Score |
|---|---|---|
| Workflow architecture and artifact model | 15 | 14 |
| Install and distribution | 15 | 12.5 |
| Verification and evidence integrity | 20 | 17 |
| Skill quality and provenance | 15 | 13 |
| Context economy | 10 | 8 |
| Continuity and memory bank | 10 | 8.5 |
| Documentation honesty and maintainability | 10 | 8 |
| Eval realism | 5 | 3 |
| **Total** | **100** | **84.0** |

Arithmetic check (historical): 14 + 12.5 + 17 + 13 + 8 + 8.5 + 8 + 3 = **84.0**. Historical at that rating, Install 12.5 (macOS/Docker/remote CI unrun; old release zip) and Eval realism 3 (no task-level A/B or harness evidence at rating time) were decisive gaps. Raw report: `evidence/rater/raw-report-2026-12-23.md`.

## Prior criteria (fresh plain-agent rating, 2026-12-22 tree at `25a8f63`)

| Criterion | Weight | Score |
|---|---|---|
| Workflow architecture and artifact model | 15 | 14 |
| Install and distribution | 15 | 13 |
| Verification and evidence integrity | 20 | 16 |
| Skill quality and provenance | 15 | 13 |
| Context economy | 10 | 8 |
| Continuity and memory bank | 10 | 9 |
| Documentation honesty and maintainability | 10 | 9 |
| Eval realism | 5 | 3 |
| **Total** | **100** | **85** |

Arithmetic check (historical): 14+13+16+13+8+9+9+3 = **85**. Grade B (high B, borderline A), confidence medium-high.

## Plain-agent results

| Agent | Tree | Score | Main finding |
|---|---|---|---|
| A | pre-fix | 68 | Gates passed a blank discovery artifact |
| B | pre-fix | 70 | Fresh clone verify failed; structural checks |
| C | post-payload | 73 | Payload incomplete; pending gate did not fail |
| D | portable verify | 71 | Verify not portable; three artifact homes |
| E | consumer path | 72 | Payload bank broken; blank artifacts passed |
| F | behavioural evidence | 75 | F6/F12 were tautological; self-rating stale |
| G | payload safety | 76 | Payload clobbered existing files; clone lost plans; evals routing-only |
| H (fresh re-rating) | 2026-12-22 mega-improvement (`25a8f63`) | **85** | Playbooks and closure evidence fixed; remote CI, live Codex/AntiGravity and task-level A/B were not yet recorded; live trigger eval later recorded 2026-12-23; many checks are text-presence |
| I (external fresh-context) | 2026-12-23 validated tree (`f95dfe4`) | **84.0** | Ledgerly E2E, live trigger eval and review remediation verified; Install 12.5 and Eval realism 3 cap the grade; no P0 integrity defect |
| J (external fresh-context re-rating) | 2026-12-23 re-rating tree (`4253dd7`) | **86.5** | Bash 3.2.57 Linux, harness session, A/B null lift, second-model subset and zip parity verified; Install 13.5 and Verification 17 cap the grade; stale current-state docs, A/B auditability and archive-from-E findings; no P0 integrity defect |
| K (external fresh-context final rating) | 2026-12-23 final frozen tree (`eb5e88c`) | **88.0** | Final kit/Ledgerly evidence and archive parity verified; Install 14, Continuity 9, Docs 8.5 improved; Verification 17 and Eval realism 3.5 cap the grade (aggregate-only full live outputs, null A/B lift); harness count mislabel/stale-claim lexical misses noted and round-4 corrected/extended; no P0 integrity defect |
| L (external fresh-context verdict) | 2026-12-23 frozen tree K (`ecff964`) | **85.5** | Verified archive K parity, raw rerun, Docker/Bash 3.2 and Ledgerly pack; findings: wrong manifest hash, stale verification wording, aggregate-only rationale, 9/17 manual-only synthetic trigger gap, no post-J fresh review at K, stale RATING plan/context notes; no P0 integrity defect |

Historical scores A-G came from the 2026-11-30 baseline; H (85, `25a8f63`), I (84.0, `f95dfe4`), J (86.5, `4253dd7`), K (88.0, `eb5e88c`) and L (85.5, `ecff964`) are the 2026-12-2x ratings. The current headline is L's **85.5 (B)** on `ecff964`; prior ratings are historical, and round-5 corrections after L are applied in this tree without a new rating claim.

## Historical context (2026-11-30 baseline)

### What changed after 75

- Removed the tautological F6/F12 machine gates; review and behavioural evidence are manual rows now.
- Added a rerunnable `evals/eval-behaviour.sh`; the live run scored **10/10** after fixing a biased Discover prompt.
- Payload ships its own README, MANIFEST, LICENSE, NOTICE, local skills and a valid bank.
- `verify.sh` accepts the payload only when the bank validates, the eval passes and a sample feature gate passes.
- Added substantive-artifact gate F11; a blank discovery or verification now fails.
- Added `Makefile` targets and a per-ticket acceptance step in `/build`.

### Historical criteria (PlainRateF = 75, agent F)

This table is agent F's 2026-11-30 baseline breakdown. Its scores sum to **75** (13+11+15+12+8+7+7+2), not the 76 historical headline, which was agent G's overall score without this criteria table.

| Criterion | Weight | Score |
|---|---|---|
| Workflow architecture and artifact model | 15 | 13 |
| Install and distribution | 15 | 11 |
| Verification and evidence integrity | 20 | 15 |
| Skill quality and provenance | 15 | 12 |
| Context economy | 10 | 8 |
| Continuity and memory bank | 10 | 7 |
| Documentation honesty and maintainability | 10 | 7 |
| Eval realism | 5 | 2 |
| **Total (PlainRateF)** | **100** | **75** |

## What changed in the 2026-12-22 mega-improvement

- Cross-platform stdlib `install.py` (Python >= 3.9) with thin `install.sh`/`install.ps1`; targets omp, Claude Code, Codex, AntiGravity, project and all; copy-only.
- Stdlib `scripts/verify.py` single sensor, fail-closed `scripts/verify_feature.py`, and `scripts/validate_memory_bank.py` (no `uv` or network).
- Pinned `sources.json` SHAs and `sources.lock.json` hashes; reviewed sync PR workflow; per-skill `LICENSE` files and `agents/openai.yaml` for all 17; deterministic description overrides in `overrides/descriptions.json`.
- `writing-plans` moved to `optional/writing-plans/` and removed from the default 17-skill bundle.
- Evals cover all 17 skills with positive, near-miss negative and Cantonese/mixed train/held-out cases; deterministic outcome checks added; live 3-trial trigger eval later recorded 2026-12-23 on one pinned model (`evals/results-live-2026-12-23.md`).
- `RULES.md`, slim `AGENTS.md`, `GLOSSARY.md`, ADRs 0004-0008, the `verify-<app>` generator/template, Learn ladder and prune/staleness rules.
- Root `single-session.md`/`multi-session.md` playbooks shipped in root and payload; fresh-context review closed F1-F7.

## Remaining gaps to A

1. **Remote CI and macOS runtime unexecuted; Docker Linux now proved.** The ubuntu/macos/windows matrix is statically checked but has not run on a real remote; no macOS host exists. Real Bash 3.2.57 Linux proof is recorded (`evidence/bash32-2026-12-23.md`); Docker Linux container proof is recorded (`evidence/docker-2026-12-23.md`: Docker Desktop 28.4.0, linux/amd64, Debian 13, bash 5.2.37, Python 3.11.14; bash -n 6/6, install omp exit 0 17/10, verify installer 53/0, verification 50/0, static 66/66, feature help; the container's two full-verify failures were solely the then-missing concurrent rerun file, now present). macOS and remote CI remain parked.
2. **Eval realism: synthetic runs historical; real-menu proof authoritative for auto-trigger.** Original live trigger eval (68 cases ×3, all 17 names) and official raw-answer-backed rerun (203/204 trials, 204 JSONL records, 0 parse errors/secrets, implement 2/3) remain historical synthetic-menu artifacts preserved under `evidence/live/` (`raw-live-2026-12-23.jsonl.gz` sha256 `13c355b9...`; results sha256 `5acce073...`). Authoritative real-menu run (`evals/results-live-2026-12-23-realmodel.md`, `evidence/live/real-menu-2026-12-23.md`, sha256 `82c1ce32...`; raw JSONL gzip sha256 `f252bc7f...`, 5,636 B): only the 8 model-invocable skills were exposed; 32/32 cases ≥0.5, **96/96 trials**, all 8 skills avg 1.00, 0 errors/unparseable/secrets, no cherry-pick; 36 manual-only cases skipped for 9 `disable-model-invocation: true` skills (command-driven, not auto-triggered). Harness-level omp session observed `skill://grilling` load/follow; task-level A/B 12 runs passed 6/6 vs 6/6 with **0.0 pp lift** (ceiling effect; no skill reads in kit runs); second-model `gpt-4o-mini` subset 11/12 cases ≥0.5, 18/24 correct, 2 parsed wrong, 4 unparseable, one 0/2; A/B raw per-job outputs/hidden tests preserved under `evidence/live/artifacts/`; no positive lift evidence.
3. **Live Codex/AntiGravity parked.** Their runtime behavior and trigger/description handling remain unverified; Codex description omission is acknowledged.
4. **Checks are largely text-presence and monolith.** `scripts/verify.py` is ~3.9k lines of mostly text/convention checks with heuristics; playbook adherence and skill efficacy remain hard to measure and stale-claim checks are lexical, though round-4 extends adversarial probes for historical/future-wrapped and mixed live-completion contradictions.
5. **Stale docs, manifest hash, pointer lag and context weight corrected through round 5.** Current docs point to 85.5/B at `ecff964`; harness/AB evidence now records `MANIFEST.md` sha256 `dfd6e5255c65bb3fd688b6f3519de27ccda82017ed319405bdb63281d2dbe5a6` (193 listed rows + manifest = 194 files) instead of `cd62b902...`; `verification.md` stale 84.0/deferred and aggregate-only rationale wording corrected; Ledgerly current state is `49c3cc0e887b6f1645d3e624f6ae221c31c6cede` and its stale plan re-review phrase is fixed; oldest SESSION entries archived to `memory-bank/archive/sessions-2026.md` keeping latest 10. Residual documentation weight remains: README/HANDOVER overlap and many historical/current layers.
6. **Final release archive architecture updated in round 5.** The archive inspected by the verdict rater at K (`5d0355567dbeda38513d3c60b165ea5eb45909e694eae7178411bc4b81f527b9`, 3,301,945 bytes, 467 entries/files, 19 `SKILL.md`, 0 parity diffs vs K export) is historical/superseded after round-5 fixes; no old hash/size/entry count is claimed current. The final release archive is built from this frozen final commit (M) tree with external sidecar `D:/Github/skills-2026-12-23.zip.sha256` (outside the archive), which records exact hash/size/entries/integrity/parity. The round-5 final review append at L `dabdd975` is committed in this frozen tree (commit M); next step is a new external fresh-context rating of the corrected final tree; no Grade A claim.

Resolved since the historical baseline: the `uv`/network bank-validation dependency (now stdlib `validate_memory_bank.py`) and the optional `writing-plans` dependency (now explicitly out of the 17-skill bundle).

## Path to A and S

| Priority | Action | Dimension |
|---|---|---|
| P0 | Run the CI matrix green on a real remote (ubuntu/macos/windows) with recorded run IDs; macOS runtime still needs a real host (real GNU Bash 3.2.57 and Docker Linux proofs are recorded) | Verification / Evidence |
| P0 | Extend task-level A/B beyond the ceiling-effect pair (harder tasks or multi-model); preserve hidden-test code and raw per-run outputs/transcripts for auditability; add a second-model full trigger run | Eval realism |
| P1 | Run live Codex/AntiGravity runtime checks and record trigger/limits | Verification |
| P1 | Keep stale-claim detection current and strengthen behavioral evidence where text-presence checks overclaim | Evidence / Honesty |
| P2 | Final 2026-12-23 release archive built from this frozen final commit (M) tree; external sidecar checksum/size/entries/integrity/parity at `D:/Github/skills-2026-12-23.zip.sha256`; K archive `5d0355...` historical/superseded; round-5 final review append at L `dabdd975` committed in this frozen tree (commit M); next step new external fresh-context rating of corrected tree | Maintenance |

[INFERENCE] Closing the P0 items should move the tree toward A; that is a projection, not a measurement. No A or S grade is claimed.

**S grade** is not a higher self-score. It requires: 92+ from a fresh agent; five consecutive sessions with zero skipped verification rows; CI green for 30 days; one-command install verified on two harnesses by another agent; one ticket completed by another agent without help; and the behavioural eval passing on a pinned harness.

## Structured rubric (appendix)

An earlier verifier scored the method with `agent-method-rating` on six dimensions.

| Context | Scores (decision, verification, context, reuse, evidence, maintenance) | Total | Grade |
|---|---|---|---|
| Single-session | 4,4,4,4,3,3 | 74 | B |
| Multi-session | 5,4,4,4,3,2 | 76 | B |

This scores the method, not the shipped deliverable. The plain-agent score is the headline.

## Sources

- Current external fresh-context verdict (85.5/B, 2026-12-23 at `ecff964`): `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/rater/raw-report-2026-12-23-verdict.md` (prompt/metadata verdict alongside; sha256 `dfe44702...`)
- Prior external fresh-context final rating (88.0/B, 2026-12-23 at `eb5e88c`): `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/rater/raw-report-2026-12-23-final.md` (prompt/metadata alongside)
- Prior external fresh-context re-rating (86.5/B, 2026-12-23 at `4253dd7`): `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/rater/raw-report-2026-12-23-rerating.md` (prompt/metadata alongside)
- Prior external fresh-context rating (84.0/B, 2026-12-23 at `f95dfe4`): `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/rater/raw-report-2026-12-23.md`
- Prior plain-agent re-rating report (85/B, 2026-12-22 tree at `25a8f63`): `memory-bank/plans/2026-12-22-mega-improvement/rating-2026-12-22.md`
- Round-2 evidence: `evidence/bash32-2026-12-23.md`, `evidence/live/{harness,ab}-2026-12-23.md`, `evidence/live/results-live-copilot-gpt-4o-mini-2026-12-23.md`, `evidence/kit-polish-2026-12-23.md`, `evidence/zip-2026-12-23.md`
- Round-4 evidence: `evidence/live/{raw-live-2026-12-23.md,raw-live-2026-12-23.jsonl.gz,results-live-2026-12-23-rerun.md}`, `evals/results-live-2026-12-23-rerun.md`, `evidence/docker-2026-12-23.md`; original `evals/results-live-2026-12-23.md` preserved historical
- Round-5 evidence: `evidence/rater/{prompt,metadata,raw-report}-2026-12-23-verdict.md`; `evidence/live/{ab,harness}-2026-12-23.md` manifest hash corrected; `memory-bank/archive/sessions-2026.md` archived older SESSION entries; real-menu run `evals/results-live-2026-12-23-realmodel.md`, `evidence/live/{real-menu-2026-12-23.md,results-live-2026-12-23-realmodel.md,raw-live-realmodel-2026-12-23.jsonl.gz}`
- Fresh-context review: `memory-bank/plans/2026-12-22-mega-improvement/review.md`
- Convergence and verification: `memory-bank/plans/2026-12-22-mega-improvement/convergence.md`, `verification.md`
- Eval results: `evals/results-2026-12-22.md`
- Evidence pack: `RATING-EVIDENCE.md`
- Historical plain-agent evidence: `memory-bank/plans/2026-11-30-skill-pipeline/research/plain-agent-ratings-2026-11-30.md`
- Historical behavioural eval: `evals/results-live-2026-11-30.md`
- Historical grade path: `memory-bank/plans/2026-11-30-skill-pipeline/research/grade-a-2026-11-30.md`
- Historical open-source comparison: `memory-bank/plans/2026-11-30-skill-pipeline/research/open-source-comparison-2026-11-30.md`
