# Independent external fresh-context rating — final verdict 5 (2026-12-23)

**Rated kit snapshot:** `D:/Github/skills` commit `7e3bfa3824eed326d0a90701a65810a46822e161` (verified via `git rev-parse HEAD`; working tree clean before and after this review).
**Rated real-project vehicle:** `D:/Github/skills-e2e-project-2026-12-23` (Ledgerly), commit `49c3cc0e887b6f1645d3e624f6ae221c31c6cede` (verified; working tree clean before and after read-only checks).
**Release archive:** `D:/Github/skills-2026-12-23.zip` (5,990,595 bytes; sha256 `403c0b3d28790ccc1939f1f4425c150b468cb1c75dcdc8ff20f42389bb23f331`) and external sidecar `D:/Github/skills-2026-12-23.zip.sha256`.
**Independent reviewer:** external fresh-context evaluator with no prior history on this repository; no edits were made to kit/Ledgerly files (only this report was written; no commit, no push). No paid model calls and no `eval_skills.py --live` were run; live evidence was inspected from recorded artifacts, including raw JSONL gzip files.

## 1. Independence statement and method

I inspected the frozen tree, the Ledgerly tree, the archive/sidecar, the plan/evidence directory, and the recorded live/eval artifacts myself, and ran the deterministic checks and smoke tests listed below. I formed the independent score table in section 3 before reading `RATING.md`, `RATING-EVIDENCE.md`, the rater raw reports, or the historical rating/evidence docs.

Disclosure: while reading core current-state docs required by the assignment (`README.md`, `HANDOVER.md`, `memory-bank/activeContext.md`, `memory-bank/SESSION-INDEX.md`, plan/risk/verification artifacts, `evals/README.md`, and the final review append), I encountered references to prior ratings and prior numeric values (including 86.0/B at W and older historical scores, and the prior rating-criteria breakdown). Those values were not used to set or adjust my scores. My independent table was written into this file before opening `RATING.md`, `RATING-EVIDENCE.md`, `docs/rating-history.md`, `docs/evidence-history.md`, or any raw report.

All checks were read-only against the rated trees. Installer/payload/guard tests ran in OS temp directories. `PYTHONDONTWRITEBYTECODE=1` was used (and `PYTHONPYCACHEPREFIX` pointed at a temp dir for `py_compile`). `git status --porcelain` was empty on both trees after checks; `find` found no `__pycache__`/`*.pyc` in the kit.

## 2. Commands run and observed results

### 2.1 Kit deterministic gates (kit root, exit codes recorded)

| Command | Observed result | Exit |
|---|---|---:|
| `git rev-parse HEAD` / `git status --porcelain` | `7e3bfa3824eed326d0a90701a65810a46822e161`; empty status | 0 |
| `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py` | **396 passed, 0 failed** (installer, verification, CI, supply-chain, bundle, context, mechanisms, docs, closure; F1–F11 PASS) | 0 |
| `python scripts/verify.py --check docs` | **138 passed, 0 failed** | 0 |
| `python scripts/verify_feature.py 2026-12-22-mega-improvement` | **11 PASS** (F1–F11), `feature: 2026-12-22-mega-improvement` | 0 |
| `python scripts/eval_skills.py --static` | **66/66 checks passed, 0 failed** | 0 |
| `python scripts/eval_skills.py --outcome` | **7 passed, 0 failed, 0 pending** | 0 |
| `python scripts/sync-skills.py --check` | `OK: 17 bundled skills, 2 sources, 17 description overrides, 0 pending pin(s); lockfile bodies and descriptions match` | 0 |
| `python scripts/validate_memory_bank.py .` | **152 passed, 0 failed** | 0 |
| `bash -n install.sh scripts/*.sh evals/*.sh` | 6/6 OK (`install.sh`, `eval-skills.sh`, `find_python.sh`, `verify-feature.sh`, `verify.sh`, `eval-behaviour.sh`) | 0 |
| `PYTHONPYCACHEPREFIX=<temp> python -m py_compile scripts/*.py install.py` | `py_compile OK` | 0 |

`scripts/verify.py` is **216,306 bytes / 5,357 lines** (325 `check(` occurrences, 84 `def` lines); `pages/skills-pipeline.html` is **206,849 bytes**. Both are maintainability/context-economy risks (see findings).

### 2.2 Release archive and sidecar

| Check | Observed result |
|---|---|
| `sha256sum skills-2026-12-23.zip` vs sidecar | both `403c0b3d28790ccc1939f1f4425c150b468cb1c75dcdc8ff20f42389bb23f331`; size 5,990,595 B |
| `unzip -t skills-2026-12-23.zip` | `No errors detected in compressed data`; exit 0 |
| Python `zipfile.testzip()` | `None` |
| Entry/file counts | **724 entries, 724 files**, 0 duplicates, 0 directory-only placeholders |
| `SKILL.md` count | **19** = 17 bundled root skills + `optional/writing-plans/SKILL.md` + preserved evidence copy `.../evidence/e2e/ledgerly-skill/SKILL.md`; matches sidecar description |
| Parity vs commit Z `git archive --format=tar 7e3bfa3…` | 724 archive files vs 724 git-archive files; **0 missing, 0 extra, 0 byte diffs** (all 724 byte-identical) |
| Archive hygiene | 0 entries containing `__pycache__`, `.pyc`, `.pyo`, `.git/`, or `*.zip`; no suspicious `agent.db`/secret/token/credential filenames |
| `.gitattributes` / EOL | `*.ps1 text eol=crlf`, other text `eol=lf`; `install.ps1` has 80 CRLF / 80 LF and is byte-identical in commit Z and archive |
| Sidecar metadata truthfulness | Path, commit Z, size, entries/files, SKILL.md count, `unzip -t`/`testzip`, 0-diff parity, build date, exclusions, old zip untouched: all match what I verified. Sidecar is external to archive as claimed. |

### 2.3 Installer / payload smoke tests (temp dirs only)

| Test | Observed result |
|---|---|
| `--target all --home <temp>` from temp cwd | exit 0; omp 17 skills + 10 commands; claude 17 + 10; codex 27 skills (17 + 10 wrappers) and no command dir; antigravity 27 wrappers; project 27 skills + 10 commands; no `.opencode/commands` for standalone project; stderr note that `all` includes project under cwd |
| `--target project --payload <payload>` from temp project | exit 0; project `.agents/skills` = **17** (no wrappers), project `.agents/commands` = 10, project `.opencode` absent; payload `.opencode/commands` = 10, `.agents/commands` = 10, `.agents/skills` = 17; payload top-level includes README/RULES.kit/AGENTS.kit/PIPELINE/playbooks/templates/scripts/evals/memory-bank; payload `eval_skills.py --static` **48/48**, `--outcome` **7/0/0**, `validate_memory_bank.py .` **8 passed/0**; `new_verification_skill.py ledgerly` writes `payload/.agents/skills/verify-ledgerly/SKILL.md` and `--static` stays 48/48 (generated `verify-*` excluded) |
| Standalone `--target project` | exit 0; `.agents/skills` **27 dirs** (17 bundled + 10 command-skill wrappers, e.g. `build/SKILL.md`), `.agents/commands` 10, `.opencode` absent |
| `--dry-run` (all targets and payload) | exit 0; no home/cwd/payload dirs created; files written = 0 |
| Paths with spaces (`--dest`, `--commands`, `--payload`) | exit 0; 17 skills, 10 commands, payload README present |
| No-clobber then `--force` | modifying a skill's `SKILL.md` and a command file and re-running without `--force` preserved both (37 `skip existing` lines); `--force` restored both from kit |
| Dangerous destinations, `--home <configured temp>`, temp `HOME`/`USERPROFILE` | **All 11 refused before writes (exit 1, created=[]):** `--dest C:\`, `--dest D:\`, `--dest <configured home>`, `--commands <configured home>`, `--payload <configured home>`, `--dest <actual HOME/USERPROFILE>`, `--commands <actual>`, `--payload <actual>`, literal `~` for `--dest`/`--commands`/`--payload`; error messages name filesystem root or home directory itself |
| Allowed subdirectories under actual simulated home | exit 0: `--dest <actual>/.agents/skills` installed 27 dirs + 10 commands; `--commands <actual>/.config/cmds` installed 10 commands |

The destination guard (`home_dirs` collects configured home, `Path.home()`, `HOME`, `USERPROFILE`; `validate_destination` resolves paths and refuses anchors/len(parts)<=1 and home dirs) is called for all three explicit path flags at the top of `main()` before any target loop or payload writes. I confirmed the guard fires before writes.

### 2.4 Live/eval evidence inspected (no model calls)

I decompressed and parsed every raw JSONL gzip under `evidence/live/` and compared every result-table row with raw records:

| Artifact | Observed from raw JSONL |
|---|---|
| `raw-live-2026-12-23.jsonl.gz` (official `--raw` synthetic rerun) | 204 records, 68 cases, 3 trials/case, **203 passed**, 0 parse errors, 0 `?`, mode `None`/synthetic; table vs `evals/results-live-2026-12-23-rerun.md`: 68 rows, **0 mismatches** (`implement-pos-en-train` 2/3 with third choice `none`) |
| `raw-live-realmodel-2026-12-23.jsonl.gz` (DeepSeek real-menu) | 96 records, 32 cases, 3/case, menu_mode `real`, menu_skills = 8 exposed, exit 0 / parse ok ×96, 0 errors, 0 `?`, **96/96 passed**; 32 rows vs result table: **0 mismatches** |
| `raw-live-realmodel-glm-5.4-2026-12-23.jsonl.gz` | 96 records, 32 cases, 3/case, mode real, 8 menu skills, `opencode-go/glm-5.4`, exit 0 / parse ok ×96, 0 errors, **95/96 passed**; one failed trial: `memory-bank-management-neg-en-train` trial 3 chose `memory-bank-management` (choices `none, none, memory-bank-management`; case 2/3); 32 rows: **0 mismatches** |
| `raw-live-realmodel-copilot-2026-12-23.jsonl.gz` | 96 records, 32 cases, 3/case, mode real, 8 menu skills, `github-copilot/gpt-4o-mini`; 69 exit 0/passed, 27 exit 1/parse false/choice `?`/error `exit 1; unparseable/missing choice`; **69/96 passed**; 32 rows: **0 mismatches** |

Other recorded artifacts I independently checked:

- `evidence/live/artifacts/harness/render-control.txt.gz` and `render-kit.txt.gz`: `<skills>` block has **286 vs 294** parsed `- ` entries; full render has **365 vs 373** lines whose lstrip starts with `- `, i.e. **362 vs 370** after subtracting the 3 preamble rule bullets; kit menu includes exactly the 8 model-invocable skills and none of the 9 manual-only skills; control includes none of the 17.
- `harness-session-a.jsonl.gz`: 0 `skill://` occurrences; `harness-session-b.jsonl.gz`: 30 `skill://` occurrences, 24 `skill://grilling` (streaming duplicates).
- Task A/B (`evidence/live/artifacts/runs/`): 12 run dirs, all 12 raw session gz files have **0 `skill://`** occurrences; MANIFEST sha256 `8335ea2b…` matches; 194 artifact files / 2,725,778 B, no caches.
- Skill-following #1: `skill-following/` 89 files / 1,449,381 B, 0 caches; control reads raw `skill://grill-me` occurrences 20/18/19, kit reads `skill://grilling` 19/20/20; results.json overall 0/3 vs 0/3.
- Skill-following #2: `skill-following-2/` 89 files / 1,122,448 B, 0 caches; control raw grill-me 18/19/20, kit raw grilling 19/18/18; `results.json` primary 0/3 vs 3/3, full 0/3 vs 2/3; independent marker check confirms control-t1/t3 produced **10 / 9 bold-numbered questions** with recommendations that the pre-registered regex missed, supporting the stated ~+33 pp post-hoc sensitivity caveat (not primary).
- `implement-spec/`: 38 files / 678,598 B (including MANIFEST), 0 caches; results show baseline contract 8/32 (red), T1 41 tests / 23-46 checks, T2 44 tests / 46-46 checks, final `check.py` 44 tests OK; two raw fresh-session JSONLs (187,740 B and 388,689 B) and patches/git logs present; report labels temp clone only, not production, and lists skipped tracker/PR/code-review steps.
- `e2e/` Ledgerly pack: 28 content files compared with Ledgerly tree — **28/28 normalized-content parity**, **24/28 raw-byte identical**; the 4 raw diffs are EOL-only (`evidence/build-2026-12-23.md`, `tickets.md`, `verification.md`, `docs/FEATURE_REQUEST.md`), matching docs.
- Artifact hashes: `results-live-2026-12-23.md` sha `6db28b4a…`; GLM results `13d6405a…`; Copilot real-menu results `8fc4fd06…`; copilot subset results `90d1cb99…`; MANIFEST `8335ea2b…`; skill-following-2 prereg `e7e782e3…` — all match recorded values.
- Rater artifacts: `raw-report-2026-12-23-final-verdict-4.md` = 25,711 B sha256 `d1f5da11…`; final-verdict-3 = 20,059 B sha `5ec4d6aa…`; final-verdict-2 = 24,520 B; prompt/metadata final-verdict-4 present (7,383 B / 6,032 B). (Report contents were read only after the independent table below.)

### 2.5 Ledgerly real-project checks (read-only)

| Command | Observed result | Exit |
|---|---|---:|
| `git rev-parse HEAD` / `git status --porcelain` | `49c3cc0e887b6f1645d3e624f6ae221c31c6cede`; empty | 0 |
| `PYTHONDONTWRITEBYTECODE=1 python scripts/check.py` | `Ran 60 tests … OK`, CLI `--help` smoke passed, `All checks passed.` | 0 |
| `python -m unittest discover -s tests` | `Ran 60 tests … OK` | 0 |
| `node --check web/app.js` | no output | 0 |
| `python scripts/verify_feature.py memory-bank/plans/2026-12-23-csv-export` | **10 PASS** (F1–F10), `feature: 2026-12-23-csv-export` | 0 |
| `python scripts/eval_skills.py --static` | **48/48** (payload layout; generated `verify-ledgerly` excluded) | 0 |
| `python scripts/eval_skills.py --outcome` | **7 passed, 0 failed, 0 pending** | 0 |
| `python scripts/validate_memory_bank.py .` | **31 passed, 0 failed** | 0 |

Ledgerly tree has 17 bundled skills + generated `verify-ledgerly` skill, 10 commands in both `.opencode/commands` and `.agents/commands`, `docs/agents/*` from `/setup`, full plan artifacts under `memory-bank/plans/2026-12-23-csv-export/` including fresh-context `review-fresh.md` (blocked at `960cb5a` with F1–F7, re-review at `17f6308` verdict ready for kit closure, N1 fixed at `49435a0`), `verification.md` traceability, and manual UI/spreadsheet checks explicitly `Manual: not performed (parked)`.

### 2.6 What I did not re-execute

Recorded online provenance (`17/17` commits/trees via GitHub/authenticated `gh`), real Bash 3.2.57 build/run, Docker Linux run, PowerShell/Codex/AntiGravity runtime, remote CI, Chrome CDP UI checks, and paid live model runs were inspected as recorded evidence but not re-executed by me. I independently verified the local lock consistency (`sync-skills.py --check`), the hook local-fork inventory claims as represented in the preserved diff report, all raw JSONL/counts/table parity, artifact hashes/counts, archive parity, installer behavior, and Ledgerly checks re-runnable offline.

## 3. Independent criterion scores (written before reading prior ratings)

| # | Criterion | Weight | Score | Evidence / rationale |
|---:|---|---:|---:|---|
| 1 | Workflow architecture and artifact model | 15 | **13.5** | Seven-stage pipeline with clear stage/owner/artifact/gate table; always-on `RULES.md` (1.9 KB) separated from `PIPELINE.md` procedure; slim `AGENTS.md`; 10 commands map to stages; 12 templates incl. traceability, features.json, verify-app; 10 command skills / generated `verify-app`; fail-closed gates, fresh-context review, correction ladder, playbook-to-todo skip recording. Real Ledgerly E2E followed the chain end-to-end (discovery/research/ADRs/spec/5 tickets/plan/risks/tdd/verification/convergence/review/retro). Deductions: convention-driven rather than mechanically enforced; heavy per-feature artifact set; 9 of 17 skills are manual-only so the auto-routed surface is only 8; realism of "one stage one owner" depends on harness discipline. |
| 2 | Install and distribution | 15 | **14.0** | Stdlib-only Python installer + thin bash/PS wrappers with execution-probed Python and uv fallback; copy-only; 5 targets + all; payload mode; no-clobber/force/dry-run; spaces; robust pre-write guards against roots and configured/actual homes across `--dest/--commands/--payload` (independently tested: 11 refusals, 0 writes; allowed home subdirs); safe removal; 65 installer checks; 53/50/66 checks under real Bash 3.2 and Docker recorded; CI matrix with pinned actions/smoke/parity statically checked; archive verified 724/724 byte-identical to Z, 19 SKILL.md, integrity clean, no caches/vcs, install.ps1 CRLF, sidecar accurate. Deductions: remote CI/macOS/Codex/AntiGravity live runtime remain unverified; archive embeds 6.8 MB of evidence/session artifacts (distribution bloat); payload intentionally omits repo-wide `verify.py`. |
| 3 | Verification and evidence integrity | 20 | **17.5** | Very strong: 396/0 sensor, 138/0 docs, 11/11 feature gates, 66/66 static, 7/0/0 outcome, 152/0 bank, 48/48+7/0/0+8/0 payload, 60-test/10-gate/31-0 Ledgerly; raw JSONL independently parsed for all four runs with 0 table mismatches; render/menu counts, session skill-read counts, artifact hashes/sizes/file counts, implement-spec artifacts, skill-following results/caveat, e2e 28/28 normalized / 24/28 raw parity all independently confirmed; review chain preserved with real findings and resolutions; raw reports/prompts/metadata preserved with verified hashes; fail-closed gates/probes tested. Deductions: the sensor is self-authored (not independent) and is a 216 KB / 5,357-line monolith with literal/anchored checks tied to rater artifacts and doc wording; some proof classes (online provenance, Docker, Bash 3.2, paid runs, Chrome) were recorded only; one original 204/204 aggregate artifact has no raw JSONL (superseded by raw rerun 203/204); recent review found a blocking installer guard bypass that had to be fixed post-W (now fixed and probed). |
| 4 | Skill quality and provenance | 15 | **13.5** | 17 skills: 16 upstream bodies reportedly verbatim from pinned `mattpocock/skills` commit/tree + 1 documented intentional local fork `memory-bank-management`; local `sync-skills.py --check` verifies lock/tree/body/description consistency; descriptions single-sourced in `overrides/descriptions.json` with explicit "Do not use for…" boundaries and Cantonese/mixed triggers, total 4,543/5,000 chars; all 17 have LICENSE + `agents/openai.yaml`; 8 model-invocable / 9 manual-only matches frontmatter; bodies generally substantive (e.g., code-review 6.5 KB, writing-for-agents 11 KB, to-spec 3.2 KB), with some thin composition/wrapper bodies (`grill-with-docs` delegates to two skills; `implement` is concise). Provenance evidence is detailed (17/17 commits/trees online, 16/17 upstream-identical bodies, 6 shared content diffs/17 EOL-only/4 upstream `.pyc`/2 preserved local files, both missing `templates.obsidian/`), sync workflow opens reviewed PR. Deductions: hook fork is not upstream-identical (maintenance/upstreaming burden; absent template remains referenced); online verification could not be re-run offline; auto-trigger skill quality is only measured for the 8 model-invocable skills. |
| 5 | Context economy | 10 | **8.0** | Fast path is genuinely small: `RULES.md` 1.9 KB + `activeContext.md` 1.95 KB + `SESSION-INDEX.md` 6.0 KB + latest SESSION entry 3.45 KB ≈ 13.3 KB; `AGENTS.md` 1.9 KB; `PIPELINE.md` 9.4 KB read only on gate uncertainty; trimmed targets met at Z (README 10,993 B, HANDOVER 7,801 B, RATING 7,933 B, RATING-EVIDENCE 7,955 B, activeContext 1,953 B); history moved to `docs/`, templates/commands compact. Deductions: `verify.py` 216 KB/5,357 lines, `pages/skills-pipeline.html` 207 KB, `kit-review-fresh.md` 164 KB, SESSION 66 KB, daily log 59 KB, and repeated rating/evidence narrative across README/HANDOVER/RATING/RATING-EVIDENCE/plan/verification/tickets/risks/projectbrief remain dense for anyone maintaining or fully recovering; no fresh-context re-measurement beyond documented metrics. |
| 6 | Continuity and memory bank | 10 | **9.0** | `activeContext.md` has current task/pending/recovery with `Last Updated`; `SESSION-INDEX.md` indexes 19 current + 11 archived entries and links both files; append-only SESSION with 19 entries, archive, daily logs, projectbrief/master-plan/techContext; `validate_memory_bank.py` 152/0 checks validator enforcement; rules for pruning/staleness/pre-compact/one-writer/append-only; handoff/playbooks; real Ledgerly bank validated 31/0 with 19 files and session/review chain. Deduction: continuity remains mostly convention/validator-driven; SESSION/log volume is large; index/latest-pointer consistency needed repeated remediation and is checked by bespoke probes. |
| 7 | Documentation honesty and maintainability | 10 | **8.0** | Honesty is exceptionally strong: current rating explicitly at W while final tree is Z; historical values labelled; parked/unverified items explicit (remote CI, macOS, Codex/AntiGravity, manual UI/spreadsheet); provenance 16/17 bodies and local fork disclosed; GLM 95/96 single false positive; Copilot provider cap; A/B 0.0 pp lift; skill-following #1 null and #2 caveat; implement-spec temp-only; raw reports preserved; archive metadata external sidecar; docs trimmed and R12-05 wording fixed at Z; current links/claims covered by 138 docs checks with stale-claim probes. Maintainability deductions: 216 KB lexical/regex sensor with hard-coded rater artifact hashes/expected ratings and stale-phrase detectors is brittle and couples product verification to rating history; 207 KB static HTML page; substantial duplication across README/HANDOVER/RATING/RATING-EVIDENCE/plan/verification and 164 KB review append; `evals/results-live-2026-12-23.md` is an aggregate-only historical file without an inline superseded note (explained only in README/evals README), and it reports 204/204 while the raw rerun is 203/204. |
| 8 | Eval realism | 5 | **4.0** | Real recorded harness runs, not just static cases: synthetic 68×3 raw rerun 203/204; real-menu 8 exposed skills 32×3 DeepSeek 96/96; GLM-5.4 95/96 with one honest negative false positive; Copilot provider-limited 27/32/69-96 (27 token-cap failures); harness render counts and real `skill://grilling` session; 12-run task A/B (6/6 vs 6/6, 0.0 pp lift, 0 skill reads); skill-following 6-run #1 null + 6-run #2 primary +100 pp with bold-marker sensitivity caveat; temp-clone implement-spec 2 fresh sessions 44 tests/46-46 contract; real Ledgerly E2E. All capped by explicit limits. Deductions: trigger menu is still a synthetic 8-skill/single-prompt setup with 9 manual-only skills excluded; no multi-model task-level A/B or demonstrated task lift; skill-following n=3 single model with structural regex sensitivity; Copilot incomplete; implement-spec temp-only/skipped tracker/PR/code-review; no realistic large-menu/multi-turn evaluation. |
| | **Total** | **100** | **87.5** | |

**Total: 87.5 / 100 — Grade B.**
**Confidence:** 0.82 (high-moderate; strong direct checks on kit/archive/installer/raw-evidence/Ledgerly; recorded-only proofs for online provenance, Docker/Bash 3.2 runtime, paid live calls, Chrome and remote CI).
**Deciding criterion:** Verification and evidence integrity (20-weight) is the dominant strength at 17.5/20, reinforced by install/distribution at 14/15; the grade remains B rather than A because the independently verified evidence is capped by eval realism (4.0/5), residual context/maintainability weight (verify.py monolith, dense duplicated docs), and the maintenance/upstreaming burden of the local-fork skill.
**No P0 issue found.**

## 4. Key findings and risks (independent pass)

| ID | Severity | Finding / risk | Status / evidence |
|---|---|---|---|
| I-01 | **Low** | `scripts/verify.py` is a 216,306 B / 5,357-line monolith with ~325 checks, many literal/regex checks on current doc wording plus hard-coded rater/history artifact hashes and expected current-rating strings. This is brittle and couples product verification to rating-process artifacts; making a doc edit can require verifier edits. | Open maintainability debt; acknowledged in docs (`F4-04`/`R8-04`). I ran it: 396/0 green, and docs check 138/0. |
| I-02 | **Low** | Context/document duplication and residual density: README/HANDOVER/RATING/RATING-EVIDENCE/plan/verification/tickets/risks repeat current state/evidence; SESSION 66 KB, day log 59 KB, review chain 164 KB, HTML page 207 KB. Fast path is small, but full recovery/review is heavy. | Open residual; target sizes met at Z. |
| I-03 | **Low** | Eval realism ceiling: trigger evidence uses a synthetic 8-skill menu/single prompt; 9 manual-only skills have no auto-trigger data; task A/B had 6/6 vs 6/6 (0.0 pp, 0 skill reads); skill-following #1 null and #2 only 3 trials/arm with marker-formatting sensitivity (~33 pp); GLM has one false positive; Copilot is provider-limited. | Explicitly documented and not overclaimed; no capability claim. |
| I-04 | **Low** | Provenance is not uniform: 16/17 upstream-identical bodies; `memory-bank-management` is an intentional local fork (6 content diffs, 17 CRLF/LF-only, 4 upstream `.pyc`, 2 preserved local files) and upstream/local both reference absent `templates.obsidian/`. Online snapshot verification is recorded, not re-run by me. | Documented in NOTICE/README/MANIFEST + provenance/hook-diff evidence; local `sync-skills.py --check` passes. Upstreaming local fixes remains follow-up work. |
| I-05 | **Low** | Final frozen tree Z has not itself been externally rated: current recorded rating is at W `8b0644e4`, while Z `7e3bfa3` includes post-W installer guard, doc-trim and wording fixes. Archive is built from Z and verified, so archive and rating snapshot differ. | Honestly labelled throughout current docs; next external rating follows frozen commit. |
| I-06 | **Low** | Release archive (5.99 MB, 724 files) includes the full evidence/review/log/session archives (6.8 MB in tree, compressed), including large gzip/JSONL session records and a 164 KB review; distribution carrying evaluation history may be heavier than a lean skill kit. No caches, VCS dirs, secrets, or zips were found in the archive (my scan); sidecar parity is exact. | Accepted design (verifiable archive), but a distribution-weight/maintainability consideration. |
| I-07 | **Low** | Superseded aggregate artifact `evals/results-live-2026-12-23.md` shows implement 3/3 (204/204) while the raw-answer-backed rerun is 203/204 (implement 2/3, third `none`); the file itself has no inline superseded note, though README/evals README label it historical. | Minor reader risk; raw rerun and README are accurate. |
| I-08 | **Info** | Archive metadata (hash, size, entries, parity) lives only in the external sidecar by design; current docs reproduce only generic claims, so if the sidecar is separated from the zip the exact metadata is lost from the repo. | Explicit architecture choice; sidecar exists and matches. |
| I-09 | **Info** | Parked/unverified: remote CI/push, macOS runtime, live Codex/AntiGravity, human manual Ledgerly UI visual/mobile and spreadsheet-open checks, further paid evals/new external rating. | Explicitly parked in docs/plan/verification; not claimed verified. |

## 5. Parked / unverified items (not counted as failures; explicitly excluded from claims)

- Remote CI matrix execution and any remote push — parked pending owner confirmation; workflow YAML statically verified (matrix ubuntu/macos/windows, pinned action SHAs, smoke, normalized parity; sync opens PR and does not push `main`).
- macOS runtime, live Codex skill loading, live AntiGravity runtime — parked; Bash 3.2/Linux and Docker proofs are recorded only (I did not re-run them).
- Human manual Ledgerly UI visual/mobile inspection and spreadsheet-open checks — `Manual: not performed (parked; no human operator)`; scripted Chrome CDP evidence recorded only.
- Further paid evaluations and a fresh external rating at exact final commit Z — require approval/pinned model; not run in this review.

## 6. Next actions

1. Obtain a new external fresh-context rating at exact frozen commit Z (this report can serve as input; current recorded rating remains at W).
2. Reduce maintenance coupling in `scripts/verify.py` without losing behavioral coverage: split installer/verification/supply-chain/docs/closure checks or externalize expected artifact metadata; separate rating-history assertions from product checks; keep the latest raw-artifact SHA checks in a small evidence manifest instead of the main sensor.
3. Trim remaining duplication and volume (SESSION/log/review/page) or clearly mark historical records as non-current; add an inline superseded/historical banner to `evals/results-live-2026-12-23.md` pointing at the raw rerun.
4. Optionally upstream the intentional local fixes in `memory-bank-management` (or re-pin when upstreamed) and address/remove the dangling `templates.obsidian/` reference; keep provenance evidence refreshed.
5. If/when allowed, run remote CI matrix, macOS/Codex/AntiGravity runtime, human Ledgerly manual checks, and a multi-turn/multi-model task-level evaluation to raise the eval-realism ceiling.

## 7. Post-table comparison with prior ratings (written after the independent table was saved)

Only after the independent table in section 3 was written to this file did I open `RATING.md`, `RATING-EVIDENCE.md`, `docs/rating-history.md`, `docs/evidence-history.md`, `evidence/rater/raw-report-2026-12-23-final-verdict-4.md`, and `evidence/rater/{prompt,metadata}-2026-12-23-final-verdict-4.md`. My scores in section 3 were **not changed** after that reading.

| Criterion | My independent score at Z | Prior rater-9 at W (`final-verdict-4`) | Difference and reason (not adjusted to match) |
|---|---:|---:|---|
| Workflow architecture | 13.5 | 14.0 | I weigh convention-driven enforcement, the heavy per-feature artifact set, and the 9/17 manual-only skill surface slightly more heavily. |
| Install and distribution | 14.0 | 13.5 | Prior rater-9 rated W before the first-write destination guard existed (its F4-01). At Z the guard is present; I independently tested 11 refusals (root, configured home, simulated actual home, literal `~` for all three path flags) with zero writes plus allowed home subdirectories and verified archive parity. |
| Verification and evidence integrity | 17.5 | 17.0 | Z has the post-W guard/probes and 396/0 sensor; I independently re-parsed all raw JSONL, verified table parity 0 mismatches, hashes/sizes/counts, archive parity, and Ledgerly. Rater-9's W run also found two stale current claims. Still capped by monolith/self-authored checks and recorded-only proofs (same residual). |
| Skill quality and provenance | 13.5 | 13.5 | Same score; 16/17 upstream-identical bodies and the documented local fork remain the key qualifier. |
| Context economy | 8.0 | 8.0 | Same; fast path is small (~13.3 KB) but the repo retains dense duplicated evidence/review/log/page content. |
| Continuity and memory bank | 9.0 | 8.5 | At Z the `SESSION-INDEX.md` latest-pointer defect F4-02 is fixed (points to W 86.0/B / `final-verdict-4`), and I verified 19 current + 11 archived entries; rater-9 scored W where the stale pointer existed. |
| Documentation honesty and maintainability | 8.0 | 8.0 | Same; honesty is excellent. The R12-05 target-size wording was fixed at Z (activeContext 1,953 B; README 10,993 B; RATING 7,933 B; RATING-EVIDENCE 7,955 B; HANDOVER 7,801 B, all within targets), but the 216 KB sensor, 207 KB page, 164 KB review chain, and duplication remain. |
| Eval realism | 4.0 | 3.5 | Judgment difference, not an adjustment: I weighed the two strong-model real-menu 32-case runs (DeepSeek 96/96, GLM 95/96), real harness menu/orchestration observation, real Ledgerly E2E and 12-run task A/B/temp implement-spec slightly higher (4.0), while still explicitly capping it for the isolated 8-skill/single-prompt menu (not the full 294-entry render), 9 excluded manual-only skills, null A/B lift, n=3 skill-following with marker sensitivity, and temp-only implement-spec. The prior 3.5 is defensible if the isolated menu is treated as fully synthetic; the difference is a half-point of judgment. |
| **Total** | **87.5 / B** | **86.0 / B** | Both Grade B, high confidence, no P0. |

Additional integrity notes from the post-table reading:

- Current tree **Z** (`7e3bfa3`) is not the snapshot _RATING.md_ rates: `RATING.md` and `RATING-EVIDENCE.md` truthfully say the current recorded rating is **86.0/B at W `8b0644e`** and that the next external rating follows the final frozen commit. This report supplies an independent verdict at Z (87.5/B); existing rating docs were not edited.
- Rater-9's findings F4-01 (first-write guard), F4-02 (stale SESSION-INDEX pointer) and F4-03 (stale e2e summary) are indeed fixed at Z; I verified the guard behavior, the W 86.0/B pointer, and the updated e2e summary. Its open limits F4-04 (sensor monolith), F4-05 (residual doc density), F4-06 (eval realism ceiling) and F4-07 (recorded-only online/Docker/Bash proofs) remain accurately tracked.
- Rater-9 prompt/metadata are present and consistent with the observed raw report: raw report 25,711 B sha256 `d1f5da11efdcaa0b399a791ed811f98d191172bbf3e593161b4c360c1f971d2d`, prompt 7,383 B, metadata 6,032 B. The prompt records the same independence requirement; the metadata records the 721-file/5,986,365 B W archive (`a52c956f...`), while the current Z archive is 724 files/5,990,595 B (`403c0b3d...`), consistent with the documented post-W rebuild and external sidecar, not a mismatch.
- Review chain (`evidence/kit-review-fresh.md`) shows a real blocking installer bypass (R12-01) found at X, fixed at Y, plus the R12-05 target-wording nit fixed at Z; this is a strength for honesty but confirms the verification was iterative and initially missed the actual-OS-home guard. My independent 11-case guard probe confirms the current fix.
- No contradiction found between my recomputed evidence (raw JSONL counts/parity, hashes, archive parity, Ledgerly re-runs) and the current claims beyond the minor I-07 note about the aggregate-only historical results file lacking an inline superseded banner.
