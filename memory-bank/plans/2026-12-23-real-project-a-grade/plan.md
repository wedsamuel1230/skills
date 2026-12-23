# Plan: Ledgerly real-project validation and honest A-grade evidence

**Feature:** 2026-12-23-real-project-a-grade
**Date:** 2026-12-23
**Owner:** Main / Wed (decision owner); execution workers per ticket
**Status:** executed and locally closed for T01-T07 and T08's review/rating loop; kit fresh review/re-review chain closed at `cd008aa` (historical); current independent external fresh-context final rating **88.0/100 (B)** recorded on frozen `eb5e88c` (`evidence/rater/raw-report-2026-12-23-final.md`, prompt/metadata final alongside; historical 86.5/B at `4253dd7`, 84.0/B at `f95dfe4` and 85/B at `25a8f63`); round-2 evidence committed as commit A `7c1dfc5`; R2 fixes/metadata committed as commit C `6ab34305...`; re-review at commit D (`8db2cd5`) blocked on R2-07/R2-06/R2-08, fixed in frozen source commit E; round-3 fixes and final review append committed; round-4 corrections after the 88.0/B report are applied in this frozen tree (current rating/pointers, harness counts 286/294 parsed `<skills>` entries out of 362/370 total bullet lines, extended stale-claim probes, official raw-answer-backed rerun 203/204 trials with raw JSONL and no cherry-pick, Docker Linux proof Debian 13/bash 5.2.37/Python 3.11.14); the 88-rater archive (`7b681d...`, 3,251,954 bytes, 459 entries/files, 19 `SKILL.md`, 0 parity vs `eb5e88c` export) is historical/superseded; the final release archive is rebuilt from this frozen final commit after round-4 fixes with its SHA-256/size/entries/integrity/parity recorded in external sidecar `D:/Github/skills-2026-12-23.zip.sha256` outside the archive (`evidence/zip-2026-12-23.md`); next step is a new external fresh-context rating of the corrected final tree; remote CI/push, macOS, Codex/AntiGravity and human manual checks parked. No Grade A claim. Historical planning note: this plan was drafted before execution and originally stated planning-only — no Ledgerly code, kit code, skills, scripts, docs, or existing remote state were edited at that time.
**Baseline committed tree inspected:** kit `1b9afa186e7f7ee910e0f83092091c328252da6a` (local `main`; `origin/main` is `f0373f8955124d9a959226634dff9cca74a1523d`, five commits behind). Ledgerly baseline commit `4174309 Initial Ledgerly baseline`.

## 0. Validation vehicle (Ledgerly)

The kit is validated on the newly built project `D:/Github/skills-e2e-project-2026-12-23` (**Ledgerly**), created from scratch for this validation. No pre-existing project under `D:/Github` is reused or modified. Ledgerly is outside the skills repo and has its own git history.

**Inspected Ledgerly facts (not re-run here):**

- Local-first personal expense tracker, Python stdlib only, plain HTML/CSS/JS, no build step.
- Requires Python `>=3.11` (`pyproject.toml`, README); the kit itself supports Python `>=3.9`, so platform tests must distinguish the kit floor from Ledgerly's runtime floor.
- Baseline: **39 unittest tests passing** — `test_models.py` 9, `test_storage.py` 6, `test_service.py` 10, `test_cli.py` 7, `test_server.py` 7.
- Sections present: `ledgerly/models.py` (domain), `ledgerly/storage.py` (JSON persistence/atomic saves), `ledgerly/service.py` (application logic, budgets, snapshots), `ledgerly/cli.py` + `ledgerly/__main__.py` (CLI), `ledgerly/server.py` (HTTP API + static serving), `web/index.html` + `web/app.js` + `web/styles.css` (UI), `tests/` (5 test modules), `docs/ARCHITECTURE.md` + `docs/SECTIONS.md` + `docs/FEATURE_REQUEST.md`, `scripts/check.py` (compile + tests + CLI smoke, no cache writes), `pyproject.toml`, `README.md`, `data/.gitkeep`.
- No `.github/workflows/` CI file and no `Makefile` in the baseline. Project verification entry point is `python scripts/check.py` plus `python -m unittest discover -s tests -v`.
- Seeded request: `docs/FEATURE_REQUEST.md` — **CSV export for transactions** across service, CLI, HTTP API, Web UI, tests, docs. Baseline has no CSV code/endpoint/button/imports. This is **Feature A**.
- Checked for previously suggested bugs: **no malformed-JSON 500 bug and no CLI JSON-pollution bug is seeded**. `server.py` maps malformed/non-object JSON to 400 JSON; CLI `list/summary/budget --json` emit pure JSON; CLI export JSON is clean. Therefore **do not invent a bug or seed a synthetic failure**. Triaging the CSV request exercises `triage`; do not claim a bug path that does not exist.
- Real discovery tensions found in the request/code: (1) the request asks for descriptions containing line breaks to round-trip through CSV, but `ledgerly/models.py::_clean_text` rejects all control characters including newlines; discovery must resolve whether newline validation changes or the requirement is narrowed/deviated; (2) UI export filter source (currently typed inputs vs last applied filters); (3) CLI `-o FILE` confirmation stream; (4) fixed `Content-Disposition` filename; (5) how `scripts/check.py`/README test counts and docs update after new tests.
- Tools available in the environment: Python 3.13.3 (Windows), `omp` 19.8.9, `codex` CLI 0.130.0, `pwsh` 7 + Windows PowerShell 5.1, Git Bash 5.3, WSL Ubuntu-24.04 with Python 3.12.3 and Bash 5.2.21, `gh` authenticated, `unzip`, Node/npm. Docker CLI 28.4.0 exists but its Linux engine is not running. No `antigravity`/`gemini` CLI found.

## 1. Goal and definition of success

Prove the kit on Ledgerly, fix real defects found while doing so, and submit the resulting tree and evidence to a completely fresh-context external AI rater. Claim Grade A only if the external rater awards it on evidence the rater re-ran or inspected itself.

Success requires:

1. Behavioral evidence for every kit section on Ledgerly and/or isolated temp copies: installers, payload, 10 commands, 17 skills, 12 templates, 7 stages, generator, validators, feature gates, evals, memory bank, supply chain, release zip.
2. Ledgerly's CSV feature (Feature A) delivered end to end through the pipeline across all surfaces, with its artifacts and gates, plus all 7 stages exercised with observable outputs.
3. Defects fixed at the right layer, each with a test that fails on old behavior first.
4. False/stale claims corrected; parked items remain explicitly parked.
5. Fresh external rater scores the frozen commit with the 8-criterion rubric and returns Grade A (definition in §4).
6. Release zip includes new artifacts/evidence and passes integrity checks.
7. No live/paid/remote/cross-platform/external claim without recorded output.

## 2. Ledgerly section and file map (for test design and search)

| Section | Files | Responsibility / seams | Baseline tests | Verification commands |
|---|---|---|---|---|
| Domain models | `ledgerly/models.py` | `Account`, `Transaction`, strict money/date parsing, integer cents, text validation | `tests/test_models.py` (9) | `python -m unittest tests/test_models.py -v` |
| Persistence | `ledgerly/storage.py` | `JsonStore`, validated load, atomic temp-file + `os.replace`, corruption errors | `tests/test_storage.py` (6) | `python -m unittest tests/test_storage.py -v` |
| Service | `ledgerly/service.py` | `LedgerService`: initialize, add/list/filter, summary, budgets, `export_snapshot`, RLock | `tests/test_service.py` (10) | `python -m unittest tests/test_service.py -v` |
| CLI | `ledgerly/cli.py`, `ledgerly/__main__.py` | argparse, human/JSON output, exit codes, `serve`, `export` | `tests/test_cli.py` (7) | `python -m unittest tests/test_cli.py -v`; `python -m ledgerly --help` |
| HTTP API | `ledgerly/server.py` | `ThreadingHTTPServer`, JSON API, bounded body parser, error map, static confinement | `tests/test_server.py` (7) | `python -m unittest tests/test_server.py -v` |
| Web UI | `web/index.html`, `web/app.js`, `web/styles.css` | Summary, transaction form, budgets, filterable table, error/empty states, accessible controls | indirectly by server static tests; no browser automation baseline | `node --check web/app.js`; manual/browser smoke if available |
| Tests | `tests/test_*.py` | Behavioral unittest coverage, temp dirs, ephemeral ports | 39 total | `python -m unittest discover -s tests -v` |
| Tooling | `scripts/check.py`, `pyproject.toml` | In-memory compile, tests with `PYTHONDONTWRITEBYTECODE=1`, CLI help smoke; metadata; zero deps | smoke via script | `python scripts/check.py` |
| Docs | `README.md`, `docs/ARCHITECTURE.md`, `docs/SECTIONS.md`, `docs/FEATURE_REQUEST.md` | Actual behavior, ownership, recipes, seeded request | docs not tests | link/claim checks + review |

### 2.1 File/feature search matrix for CSV (Feature A)

| Change area | Primary files | May require | Must preserve | Tests to add/update |
|---|---|---|---|---|
| CSV formatter + filters | `ledgerly/service.py` | `ledgerly/models.py` helpers; stdlib `csv`, `io` | `list_transactions` filter semantics/order; `export_snapshot` unchanged; lock | `tests/test_service.py` |
| CLI export | `ledgerly/cli.py` | service method | default `export` JSON; `--format json`; exit codes 0/1/2; pure stdout in stdout mode | `tests/test_cli.py` |
| HTTP export route | `ledgerly/server.py` | service method | existing `/api/transactions`; 400/404/405/413/500 mapping; static confinement | `tests/test_server.py` |
| Web export control | `web/index.html`, `web/app.js`, `web/styles.css` | `/api/transactions/export.csv` | filters/query sync; no external assets; `textContent` rendering; accessible error area; disabled state | manual/browser evidence; `node --check`; no adoption of new deps without approval |
| Docs/contract | `README.md`, `docs/ARCHITECTURE.md`, `docs/SECTIONS.md`, `docs/FEATURE_REQUEST.md` | — | no unsupported claims; test counts accurate; status updated only after completion | doc checks/review |
| Full check | `scripts/check.py` | new tests | compile all sources in memory, no `__pycache__`, CLI smoke | run full check |

## 3. Baseline Ledgerly behavior and seeded work

Ledgerly currently supports accounts, transactions, monthly summaries, budgets, JSON snapshot export, CLI, JSON HTTP API, and web UI. Baseline is unchanged by this plan.

**Feature A — CSV export for transactions (`docs/FEATURE_REQUEST.md`)**

- Add one shared service operation `export_transactions_csv(...)` using stdlib `csv`, same filters/order as `list_transactions`, exact header `id,date,account_id,kind,category,description,amount`, major-unit two-decimal amounts, `\n` line endings, UTF-8 no BOM, trailing newline including empty result (header only), correct quoting for commas/quotes/line breaks as resolved by discovery, no budgets/opening balances/metadata, keep `export_snapshot` and default JSON export unchanged.
- CLI: `export --format {json,csv}` defaulting to json; CSV filters `--account`, `--category`, `--kind`, `--from`, `--to`; stdout pure CSV when no `-o`; file UTF-8 LF; confirmation to stderr or omitted; invalid filters exit 2 with stderr error; JSON regression unchanged.
- HTTP: `GET /api/transactions/export.csv` with same query params; `200` `Content-Type: text/csv; charset=utf-8`, `Content-Disposition` attachment fixed filename; UTF-8 no BOM, no JSON wrapper; invalid filters `400` JSON; storage errors `500`; unsupported methods follow 405/JSON; route before static; `Cache-Control: no-store`; `/api/transactions` unchanged.
- Web: Export CSV control in Transactions section near filters; reflects filters per documented choice (typed inputs vs applied); downloads via Blob/object URL or direct URL without page reload/raw page; accessible error in existing error area; disabled while preparing; styling fits existing system; no external libraries.
- Tests: service formatting/quoting/filtering/empty/invalid/export_snapshot; CLI stdout/file/filters/JSON regression/invalid; HTTP headers/body/filters/empty/400/existing endpoints; UI manual or lightweight browser evidence if available (do not add dependency without explicit approval).
- Docs: README, ARCHITECTURE, SECTIONS, FEATURE_REQUEST status after implementation; test counts updated.

**Discovery decisions to settle in T02 (not assumed here):** newline-in-description validation vs request wording; CLI confirmation wording/stream; UI filter source requirement; fixed filename confirmation; any added filter scope remains out of scope.

**No seeded bug path:** there is no known malformed-JSON/CLI-JSON defect. `triage` is exercised on the incoming CSV request. The single-session playbook / `implement` path is exercised on the final docs/test-count ticket or on any genuine residual defect found by Verify; if no genuine single-session defect exists, do not fabricate one — record the path as not applicable and explain how `implement` was used per ticket.

## 4. Grade A definition and rubric

Same 8 weighted criteria as `RATING.md`; do not reveal prior scores or target to the rater.

| Criterion | Weight | Minimum for A | Evidence the rater must see |
|---|---|---|---|
| Workflow architecture and artifact model | 15 | 14 | Stages/owners/gates executable on Ledgerly; all 10 commands, 17 skills, 12 templates exercised; recovery/handoff/review work; no broken routing/overclaims. |
| Install and distribution | 15 | 14 | Runtime proof on Windows (PowerShell 5.1 + pwsh + Git Bash), Linux (WSL/Docker), Bash 3.2 (container/macOS or explicit rater-verified), all 6 targets/flags/spaces/no-clobber/force/payload; remote CI if permitted. |
| Verification and evidence integrity | 20 | 18 | Behavioral tests not text-presence; fail-closed negative cases; fresh-context review exact SHA; Ledgerly acceptance audit; no stale/false claims; rater re-runs gates. |
| Skill quality and provenance | 15 | 14 | Pinned sources/lock, overrides parity/budget, bodies unchanged, symlink rejection, reviewed PR workflow, live trigger/harness evidence recorded. |
| Context economy | 10 | 9 | Always-on files small; fast path works; adoption doesn't require whole kit; no doc bloat; descriptions within budget. |
| Continuity and memory bank | 10 | 9 | Fresh-context resume on Ledgerly from bank + activeContext without chat; SESSION/log/Verified, prune/stale, archive threshold, validator. |
| Documentation honesty and maintainability | 10 | 9 | Stale claims fixed; parked marked; claims match commands; links/inventories consistent; zip/rating state consistent. |
| Eval realism | 5 | 4 | Static/outcome/live mechanics verified; live 3-trial trigger run pinned model/date/trials honest rates; task-level outcome A/B or comparable empirical evidence. |

**Grade A rule:** external fresh-context rater's independent total **>= 90/100**, every criterion at/above minimum, and **no open P0 integrity defect** (no fabricated evidence, false pass, or unrecorded live/remote claim). If rater gives 88–89, report borderline A/B and do not claim A. If any P0 is open, no A regardless of total. Never edit the rater report.

## 5. Behavioral evidence vs text-presence

**Text-presence check** asserts a phrase/heading/date/token exists; it can pass while behavior is broken or docs contradict. Weak current examples: PIPELINE/command wording, template headings, `Verified` token scan, docs dates/counts, CI workflow substrings.

**Behavioral evidence** runs the artifact/instruction against an input in an isolated temp copy or Ledgerly and records observable outcome: exit code, stdout/stderr, filesystem diff, HTTP status/body/headers, persisted JSON after restart, generated file contents, browser/UI action, or fresh-context agent artifact then gated by script. Human/hardware steps labelled `Manual: <check>` never count as automated proof.

Rules:

1. Every green claim has a command and result from executor's run; rater reruns a sample independently.
2. For prose instructions (commands/skills/playbooks), behavioral means a fresh context followed the instruction and produced the named artifact, with skipped steps recorded verbatim; machine checks also verify referenced files exist and generated artifacts pass gates.
3. A test added for a bug must fail on pre-fix code (`red`) before the fix (`green`).
4. UI checks are scripted browser/HTTP where available; manual visual checks labelled manual.
5. No test that echoes constants or re-asserts source text counts as behavioral.

Concrete replacements to add in T07:

| Weak current check | Behavioral replacement |
|---|---|
| `check_docs` dates/counts/substrings | Resolve every relative Markdown link/image in root docs/playbooks to existing files; detect stale contradictions (HANDOVER says rating pending while rating file exists; activeContext says omp absent when present); compare `evals/README.md` outcome IDs with `outcome_cases.json`; compare 17-skill inventory across `install.py`, `MANIFEST.md`, `overrides/descriptions.json`, `sources.lock.json`, `sources.json`, `evals/cases.json`. |
| `check_mechanisms` PIPELINE/command text | Parse 10 commands and 17 SKILL.md; resolve referenced skills/templates/scripts; run `render-command-skill.py` on each command and validate frontmatter/body; execute generator/validator/gate fixtures. |
| `check_closure` "Verified" token | Parse SESSION `Verified`: reject none/placeholder on closure entries; require backticked command or `Manual:` with result; validate verification rows have non-empty check+evidence/no pending; validate `features.json` against actual gate execution. |
| `check_ci` workflow substrings | Validate workflow structure/matrix/pins/steps; if remote run exists, record actual run/job conclusions. |
| Installer checks | Keep/expand temp-home execution across targets, installed wrapper/script execution, payload consumer execution, no-clobber/force/space/dry-run sentinels. |
| Eval static schema | Mutate temp copies for missing coverage, over-budget description, duplicate IDs, bad split, malformed description -> must fail; absent outcome dependency -> exit 2 pending. |
| Live runner untested | Deterministic fake-`omp` outcome cases for 3-trial parsing/results/pass-fail and absent-omp exit 3; real model runs remain separate evidence. |
| Ledgerly-specific claim checks | Add tests that CSV header/quoting/filter/empty/exit/status/headers match the request; docs check that README/docs match actual test count and endpoints; no claim of UI browser test without evidence. |

## 6. Remaining gaps from 85/B and closure map (historical planning; actual results in §15)

| Gap | Can close locally? | Plan | If not closed |
|---|---|---|---|
| Remote CI not executed | **Conditional** — push needs Wed confirmation; gh auth + workflow exist. | T08/conditional after freeze: push branch, record ubuntu/macos/windows run IDs/jobs/conclusions; macOS proves Bash 3.2. | Park; do not claim remote CI; rater may deduct. |
| Cross-platform runtime unproven beyond Windows | **Mostly local** — WSL Linux, PowerShell 5.1/7, Git Bash available; Docker daemon off; Bash 3.2 needs container/source or macOS CI. | T05: full install/verify/wrapper/payload matrix on Windows/WSL/Git Bash; attempt Docker/Bash 3.2; record exact outputs. | State exact unverified platform; no claim. |
| Live 3-trial trigger eval recorded 2026-12-23; task-level A/B later recorded in T06 (historical plan) | Trigger eval done (single pinned model; `omp` 19.8.9); A/B recorded later 12 runs with null lift ceiling. | T06: smoke then full 68 cases ×3 recorded in `evals/results-live-2026-12-23.md` (68/68, 204/204 trials, 17 skills avg 1.00); task-level A/B recorded 2026-12-23 (raw artifacts preserved under `evidence/live/artifacts/` — 194 files, manifest/sha256, secret scan clean; limits recorded). | Single-model trigger eval and null-lift A/B only; no positive lift claim; Eval realism remains low. |
| Task-level outcome A/B (historical plan; recorded in T06) | **Locally possible** on Ledgerly copies with pinned model, 3 trials/arm, hidden tests + blind grading; budget/time approval. | T06: 2 bounded tasks × 2 arms × 3 trials preregistered; recorded 12 runs, 6/6 vs 6/6, **0.0 pp lift** ceiling, no skill reads in kit runs; hidden tests/raw per-run outputs/harness JSONL preserved under `evidence/live/artifacts/` (194 files, manifest/sha256, secret scan clean; limits recorded) (`evidence/live/ab-2026-12-23.md`). | Null-lift result; no positive lift claim. |
| Live Codex/AntiGravity parked | **Partial** — `codex` 0.130.0 present; AntiGravity CLI missing. | T06: Codex isolated temp-home install + real invocation/skill load/`$skill`/limits; AntiGravity only if executable appears. | Park unrun harnesses. |
| Checks largely text-presence | **Yes** | T07: behavioral tests/consistency gates in §5; negative fixtures; red-before-green. | Report unmeasured prose adherence. |
| No real-project end-to-end evidence | **Yes** | T01–T04: Ledgerly adoption, full pipeline, CSV Feature A, generator, artifacts/gates. | Cannot claim behavioral adoption. |
| Release zip may omit new artifacts | **Yes** | T08: rebuild after all edits; inclusion of new plan/evidence/fixes; integrity + sha. | Do not claim release completeness. |
| Stale docs | **Yes** | T07: fix HANDOVER/activeContext/evals README stale claims; add checks that fail on old docs. | Honesty criterion suffers. |

## 7. Test matrix — kit sections

### 7.1 Installers, payload, platforms

| ID | Behavior to prove | Procedure | Pass criteria | Evidence |
|---|---|---|---|---|
| I1 | All targets install canonical layouts | Temp `--home`; `install.py --target omp|claude|codex|antigravity|project|all`; inspect tree | 17 skills each; omp/claude 10 raw commands; codex/antigravity wrappers; project `.agents/skills`+`.agents/commands`; no `writing-plans` | logs + tree |
| I2 | Flags/edge cases | `--dest`, `--commands`, `--dry-run`, `--force`, spaces, idempotent second run, sentinels | Dry-run no writes; existing preserved/skip; force restricted; spaces OK | logs + sentinel checks |
| I3 | Payload completeness/safety | `install.py --target project --payload <Ledgerly>` and copy with pre-existing README/AGENTS/bank sentinels | All skills/commands/templates/playbooks/scripts incl `find_python.sh`/evals/bank; existing preserved without force; idempotent | logs + tree/diff |
| I4 | Payload runtime | In payload consumer run `validate_memory_bank.py`, sample `verify_feature.py`, `eval_skills.py --static/--outcome`, wrappers | Expected counts/exit; wrapper parity; no missing helper | outputs |
| I5 | Wrappers on Windows | `powershell.exe` 5.1, `pwsh` 7, Git Bash: `install.ps1`, `install.sh`, `--dry-run`, spaced `--home` | exit 0, 17/10, no real home writes | logs |
| I6 | Wrappers on Linux | WSL Ubuntu: copy/export repo temp; `bash -n`, `install.sh`, `verify.sh`, `verify-feature.sh`, `eval-skills.sh`, payload wrappers with temp HOME | Same counts/exit; no CRLF issues | logs + versions |
| I7 | Bash 3.2 compatibility (historical plan row) | Bash 3.2 container/runtime if available; else static Bash-4-only scan + explicit blocked evidence | No bad substitution; real GNU Bash 3.2.57 Linux proof recorded in `evidence/bash32-2026-12-23.md` | logs + runtime version |
| I8 | Clean Linux container | If Docker daemon can start, run Python 3.12 slim/Debian with repo copy + temp home | Same as WSL; no host dependency | docker logs |
| I9 | Copy-only security | AST/string audit installer/scripts for `npx`/`skills.sh`/installs/network/skill script execution; force guard attacks | Copy-only; guards refuse | audit |

Note: Ledgerly requires Python >=3.11 while kit wrappers support >=3.9; test kit commands under available 3.12/3.13; probe tests include old-version rejection (<3.9) with a fake runtime.

### 7.2 Verification tools, gates, generator

| ID | Behavior | Procedure | Pass criteria | Evidence |
|---|---|---|---|---|
| V1 | Kit sensor | `python scripts/verify.py` and each `--check` category after edits | All pass with actual counts; exit 0 | output |
| V2 | Fail-closed gates | Temp fixtures: passes false/missing/blank/malformed/no check/blank check/non-zero/passing list/legacy/missing feature/timeout; wrapper parity | Negative non-zero; positive zero; fail-closed messages | logs |
| V3 | Kit + feature gates | `verify_feature.py 2026-12-22-mega-improvement` + new feature gates for this plan; wrappers | PASS only after evidence; pending fails | output |
| V4 | Generator | `new_verification_skill.py ledgerly` in Ledgerly; execute Launch/Doctor/Drive/Evidence/Cleanup (check.py, init, serve temp port/API/CLI/UI); negative cases missing/quote/newline/existing/force/root/slug | Valid YAML; no placeholders; actual app driven; scripted vs manual split; negatives fail | generated skill + logs |
| V5 | Memory bank validator | Valid Ledgerly bank; negative fixtures missing dir/file/headings/blank/placeholder/blank plan/template header; `--fix`; directory path; kit bank | Accept valid; reject each negative; fix safe/idempotent | logs |
| V6 | New behavioral checks | Mutate temp copies to trigger new doc/link/inventory/closure/mechanism checks; confirm red old / green fixed | Red then green recorded | fixtures + logs |
| V7 | Command/skill/template contracts | Parse 10 commands/17 skills/12 templates/playbooks; resolve referenced files; render all commands; validate | No dangling refs; 10 wrappers valid; 12 templates used | logs |

### 7.3 Evals

| ID | Behavior | Procedure | Pass criteria | Evidence |
|---|---|---|---|---|
| E1 | Static gate | `eval_skills.py --static`; temp mutations for coverage/budget/boundary/Cantonese/duplicate/split/parity | 66/66 (or new count); every mutation fails closed | logs |
| E2 | Outcome gate | `eval_skills.py --outcome`; include new fake-omp/validator/installer cases; missing dependency | All pass; missing deps exit 2; no live calls | logs |
| E3 | Live runner mechanics | Fake `omp` on temp PATH; absent omp; invalid model/trials | Parses choices, writes results, thresholds correct, absent exits 3 | logs |
| E4 | Real live trigger eval | Conditional on paid approval: pinned model, 3 trials, all cases; smoke first | Results record model/harness/date/trials/per-case; honest rates; no held-out tuning | results-live file |
| E5 | Harness-level trigger | Fresh isolated `omp` in Ledgerly with installed skills; representative prompts; inspect transcript | Observed skill use/route or recorded failure; no synthetic-list-only claim | transcript |
| E6 | Task-level outcome A/B | Ledgerly copies: 2 bounded tasks × kit/control × 3 trials, fixed model/prompt/time, hidden tests + blind fresh grading; preregister | Table with pass/test/lift, harness/date, failures/limits; honest conclusion | A/B logs + grader report |

### 7.4 Supply chain and provenance

| ID | Behavior | Procedure | Pass criteria | Evidence |
|---|---|---|---|---|
| S1 | Pinned sources/lock | `sync-skills.py --check`; tamper temp lock/override and confirm failure | Tree check OK; tamper detected; 0 pending | logs |
| S2 | Overrides | Static parity/budget; diff/hash bodies unchanged; NOTICE | 17/17; <=5,000; bodies unchanged; notice | diff + logs |
| S3 | Symlink safety | Temp symlink/junction fixture | Reject/report, no dangling copy | logs |
| S4 | Workflow review safety | Inspect sync workflow branch/PR only + SHA pins | Branch+PR, scoped perms | file + audit |
| S5 | Licenses/metadata/copy-only | 17 LICENSE, 17 openai.yaml, NOTICE, README warning, no npx/skills.sh execution | Present and implemented | audit |
| S6 | Release zip | Rebuild after edits; inspect new artifacts; `unzip -t`, `zipfile.testzip`, sha256 | No errors; new artifacts included; excludes `.git`/caches/temp; sha recorded | logs + listing |

### 7.5 Context, commands, skills, templates, docs

| ID | Behavior | Procedure | Pass criteria | Evidence |
|---|---|---|---|---|
| C1 | Commands execute | Run `/setup`, `/pipeline`, `/recover`, `/discover`, `/define`, `/plan`, `/build`, `/verify`, `/converge`, `/learn` in fresh contexts on Ledgerly (or exact body with skip recorded) | Each produces named artifact/state and respects gate; skips visible | transcripts + artifacts |
| C2 | Skills exercised | All 17 in applicable scenarios (§8.2) | Observable artifact/decision/review; no no-op | matrix + artifacts |
| C3 | Templates | Fill all 12 in Ledgerly plans; validate; run feature gates | All 12 represented; blank/template rejected | files + logs |
| C4 | Playbooks | Multi-session flow for CSV; single-session only for a genuine small change if one arises; record stop condition | Appropriate artifacts/gates; no fake single-session claim | transcripts |
| C5 | Context economy | Measure RULES/AGENTS sizes, description budget, files read on Ledgerly open | Fast path works; sizes/report actual | metrics |
| C6 | Continuity | Fresh context reads RULES + Ledgerly bank; resumes next action; archive >20 test in temp; prune/stale | Resumes correctly; archive keeps latest 10; stale handled | transcripts + temp bank |
| C7 | Docs consistency | New checks + manual audit of README/HANDOVER/RATING/RATING-EVIDENCE/evals README/links/claims | No stale/false claim; links resolve; parked marked | logs + audit |

## 8. End-to-end Ledgerly matrix

### 8.1 Stages, commands, artifacts

| Stage | Command | Lead skill(s) | Ledgerly artifact / effect | Behavioral check / gate | Evidence |
|---|---|---|---|---|---|
| 0 Recover | `/recover`, `/pipeline` | `memory-bank-management` | Reads canonical bank; reports task/blockers/last verified/next action; starts earliest stage | Fresh context resumes correctly; validator passes | transcript + bank |
| 1 Discover | `/discover` | `triage` (incoming request), `grilling`, `grill-with-docs`, `domain-modeling`, `research` | `discovery.md`, `research/*.md` with URLs/`[INFERENCE]`, `GLOSSARY.md`, decision/ADR for CSV/newline/filter behavior | Frontier empty/parked with owner; claims cited; decisions recorded; seams chosen with `codebase-design` | artifacts + review |
| 2 Define | `/define` | `to-spec` | `spec.md` with problem, solution, seams, acceptance rows mapped to request | Seams confirmed; ambiguity resolved; newline/deviation decision explicit | artifact + confirmation |
| 3 Plan | `/plan` | `to-tickets` | `tickets.md` vertical slices with blocking edges, `plan.md`, `principles.md`, `risks.md`, `tdd.md` as needed | Slices demoable in one fresh context; blockers first; owner approval | artifacts |
| 4 Build | `/build` | `implement-spec` (ticket graph), `implement` (single-session/final ticket), `tdd`, `writing-for-agents` for docs | CSV code/tests in all affected layers; integration branch/commits; `activeContext.md` | Red before green at seam; narrow tests after edits; `python scripts/check.py` and unittest green; commit per ticket | git log + test logs |
| 5 Verify | `/verify` | `code-review` + fresh reviewer, generator | `verification.md` traceability; `features.json` gates; `verify-ledgerly/SKILL.md`; review findings at exact SHA | Gates pass; generated skill Launch/Doctor/Drive/Evidence/Cleanup executed; scripted vs manual split; findings fixed | gates + review + logs |
| 5b Converge | `/converge` | — | `convergence.md` status converged; gaps appended to `tickets.md` | No open gap; status converged only after audit | artifact |
| 6 Learn | `/learn` | `retro`, `handoff`, `memory-bank-management` | `SESSION.md` entry with `Verified`, `logs/2026-12-23.md`, lessons, decisions, next action; prune/stale; handoff doc | Verified names command+result; validator passes; fresh resume; retro record | bank + transcript |

### 8.2 Skill exercise matrix (all 17)

| Skill | Ledgerly scenario | Observable proof |
|---|---|---|
| `grilling` | CSV Discover: newline description vs validation, CLI confirmation, UI filter sync, filename | Discovery decision log resolved/parked with owners |
| `grill-with-docs` | Discover against Ledgerly docs/request | Glossary + ADR/decision record for CSV contract/newline rule |
| `domain-modeling` | CSV naming/contract (`export_transactions_csv`, filter semantics, CSV format) | Glossary/ADR with Decision/Rejected/Why |
| `research` | Primary-source note (stdlib `csv` newline/quoting behavior, HTTP attachment headers) | `research/*-2026-12-23.md` with URLs or `[INFERENCE]` |
| `to-spec` | Define CSV Feature A | `spec.md` with seams + acceptance rows |
| `to-tickets` | Plan CSV vertical slices | `tickets.md` blockers + owner approval |
| `implement` | Final docs/test-count ticket or genuine small residual defect via `/build` fresh context | Code/tests/commit + activeContext (or documented not-applicable if no single-session work) |
| `implement-spec` | CSV code ticket graph on integration branch | Fresh implementer per ticket; baseline + CSV suite green |
| `tdd` | Each CSV ticket + any residual fix | Recorded red test → green → refactor; narrow commands |
| `code-review` | Verify CSV diff | Two-axis review findings file; issues fixed |
| `retro` | Learn after environment/harness issue (e.g., Python 3.11 floor vs available runtimes) | Retro record + durable check/env change |
| `handoff` | Handoff to fresh Verify/build context | Handoff doc + fresh context continues from it |
| `memory-bank-management` | Recover/Learn/prune/archive | Bank validates; fresh resume; archive temp test |
| `setup-matt-pocock-skills` | Initial `/setup` | `docs/agents/` tracker/labels/domain config (local-markdown tracker) |
| `triage` | Incoming CSV request in `docs/FEATURE_REQUEST.md` | Triage brief/classification and route to multi-session |
| `codebase-design` | Choose service seam shared by CLI/HTTP/UI | Seam/interface decision in spec/plan; tests at highest seam |
| `writing-for-agents` | Update Ledgerly README/docs/AGENTS after adoption | Concise operational docs checked by links/claims |

If a skill applies only weakly, record why and exact evidence; never count file presence as exercise.

### 8.3 Template matrix (all 12)

| Template | Ledgerly use | Validation |
|---|---|---|
| `discovery.md` | CSV Feature A | Filled, nonblank, no template header, decision log |
| `research` note pattern | CSV research | Citations/URLs or `[INFERENCE]` |
| `spec.md` | CSV Feature A | Seams + acceptance rows |
| `tickets.md` | CSV slices | Vertical slices, blockers, statuses |
| `plan.md` | CSV implementation plan | Tasks map to spec rows + TDD steps |
| `principles.md` | Ledgerly project | Nonblank checks per principle |
| `risks.md` | CSV Feature A | Risks with detection/mitigation |
| `verification.md` | CSV Feature A | Traceability rows with checks/evidence; no pending |
| `convergence.md` | CSV Feature A | `Status: converged` only after audit |
| `features.json` | CSV Feature A | Gates executed and pass via `verify_feature.py` |
| `tdd.md` | CSV service/CLI/API tickets | Seam, red/green/refactor, evidence |
| `AGENTS.md` | Payload adoption / `templates/AGENTS.md` | `AGENTS.kit.md` + template present; minimal rules usable; no overwrite without force |
| `verify-app.md` | Generator input → `verify-ledgerly/SKILL.md` | Launch/Doctor/Drive/Evidence/Cleanup; scripted vs manual |

### 8.4 Command matrix (all 10)

`/setup` (docs/agents config), `/pipeline` (routes and copies playbook, starts earliest unfinished), `/recover` (state report), `/discover` (discovery/research/glossary/ADR), `/define` (spec), `/plan` (tickets/plan), `/build` (CSV code/tests/commits), `/verify` (verification/gates/review/generator), `/converge` (convergence/gap append), `/learn` (SESSION/log/lessons). Record actual harness invocation, fresh-session ID/transcript, artifact, and gate. If slash commands cannot auto-load, execute exact file body in a fresh context and record `Skipped in <harness>: ...`; never report a slash invocation that did not happen.

### 8.5 Feature A acceptance matrix (CSV)

| Request criterion | Service test | CLI test | HTTP test | UI evidence | Docs check |
|---|---|---|---|---|---|
| Exact header/columns/order | `test_service` CSV header + rows; amounts `0.05`, `1234.50` | CSV stdout/file parse | CSV body parse | UI download matches filters | README/ARCHITECTURE/SECTIONS |
| Filters match `list_transactions` | category case-insensitive, kind, date, account | `--category/--kind/--from/--to/--account` | query params same | current category/kind filters | docs list flags/params |
| Empty result header-only + trailing newline | service test | CLI stdout/file | HTTP body header | empty filtered UI downloadable | docs if relevant |
| Quoting commas/quotes/line breaks | parse round-trip via `csv.reader`; resolve newline validation in discovery | file/stdout parse | body parse | special-character description download | docs note deviation/decision |
| Invalid filters fail | `ValidationError` | exit 2 + stderr `error:` | 400 `{error}` | accessible error message | docs |
| JSON export unchanged | `export_snapshot` tests | default `export` / `--format json` | `/api/transactions` unchanged | UI JSON flow unchanged | docs |
| Content headers/no BOM/no-store | — | file UTF-8 LF | `Content-Type` + attachment + no BOM + Cache-Control | Blob download | docs contract |
| Method/route behavior | — | CLI exit codes | 405/404 existing mapping; route before static | error/disabled state | docs |

## 9. Failure and edge-case matrix

| Case | Expected fail-closed/observable result | Where tested |
|---|---|---|
| Feature gate false/missing/blank/malformed/no check/non-zero | Non-zero exit; no flip | V2/E2 |
| Wrapper exit parity | Same exit as Python; args forwarded | I6/V2 |
| Missing/old Python, Store alias, timeout, uv fallback | Probe rejects unsuitable; guidance non-zero; no hang | I5/I6 + fake probes |
| `--force` outside root/root/home/symlink | Refuse; sentinel intact | I2 |
| Existing files/bank/AGENTS/README without force | Preserved; `skip existing` | I2/I3 |
| Paths with spaces; CRLF/LF; `.ps1` policy | Works; normalized parity | I2/I5/I6 |
| Blank/template/placeholder/missing bank artifact | Validator non-zero; identifies file | V5 |
| SESSION >20 entries | Archive oldest, keep latest 10 | C6 |
| Symlink/junction upstream | Reject/report | S3 |
| Description over budget/missing boundary/Cantonese/parity | Static eval non-zero | E1 |
| Missing outcome dep / missing omp / invalid live flags | Exit 2 pending / exit 3 parked / usage | E2/E3 |
| Generator missing/quote/newline/existing/force/slug | Reject/escape/refuse; no malformed YAML | V4 |
| Ledgerly CSV description newline vs validation | Discovery resolves; tests conform; no silent mutation | T02/T03 |
| Ledgerly CSV special chars comma/quote | Round-trip via `csv.reader`; no extra columns | T03 |
| Ledgerly CSV empty result | Header-only + newline across service/CLI/HTTP/UI | T03 |
| Ledgerly CSV invalid filters | 400 JSON; CLI exit 2 stderr; UI error area | T03 |
| Ledgerly CSV route method/static | 405/404; static assets still serve; `/api/transactions` unchanged | T03 |
| Ledgerly CLI CSV stdout purity | No confirmation/no JSON noise on stdout; file writes UTF-8 LF | T03 |
| Ledgerly UI download/error/disable | Browser/HTTP evidence; manual labelled | T03/verify-ledgerly |
| Ledgerly corrupt ledger/exit codes/API 413/traversal/concurrency | Existing tests remain green; regression check | T01/T04 |
| Skipped playbook step | Verbatim `Skipped in <harness>: <step>. <reason>.` | C1/C4 |
| Stale doc contradiction | New consistency check fails old, passes fixed | V6/T07 |
| Review finding open at Verify | No converged/done until resolved/recorded | T04 |
| Release zip missing artifact/integrity | Inclusion/zip integrity fails | S6/T08 |
| Paid/remote unavailable | Parked explicitly; no claim | T05/T06/T08 |

## 10. Concrete kit fixes/tests (T07)

Only fix real defects found; keep changes minimal; tests red-before-green where guarding bugs.

1. **Historical planning note (docs honesty):** update `HANDOVER.md` §8, `memory-bank/activeContext.md` and `evals/README.md` outcome list; these stale docs were subsequently corrected in round 3. Update docs after actual runs only.
2. **Behavioral verification additions:**
   - Relative link resolver + stale-claim checks; eval README vs `outcome_cases.json` ID parity; 17-skill inventory parity across manifests/install/overrides/sources/evals; command/skill/template reference resolution.
   - Closure evidence validator: SESSION `Verified` format/result, verification rows check+evidence/no pending, `features.json` gates executed.
   - Temp-mutation tests for sync/static/validator/installer/generator failure classes.
   - Deterministic fake-`omp` tests for `eval_skills.py --live` mechanics (3 trials/results/threshold/absent exit 3) and fake runtime-probe tests (old Python/Store alias/timeout).
   - Execute `render-command-skill.py` for all 10 commands and validate output; ensure payload includes required scripts (otherwise add to `PAYLOAD_SCRIPTS` and test).
3. **Cross-platform (T05):** Windows pwsh/PowerShell 5.1/Git Bash, WSL Linux, Docker if available, Bash 3.2 attempt; fix portability defects found; record unverified platforms.
4. **Live eval + A/B (T06):** pinned model, smoke then full 3-trial trigger eval; preregistered Ledgerly A/B on copies (e.g., task 1: implement CSV service+CLI from request; task 2: add filtered CSV HTTP+UI or fix a genuine bounded bug found in baseline audit; control arm plain model, kit arm pipeline), hidden tests + blind fresh grading. Record honest result (including no lift). Paid approval gate; park if not approved.
5. **Codex/AntiGravity (T06):** Codex CLI isolated-home install + real invocation; AntiGravity only if executable exists.
6. **Release/docs (T08):** freeze SHA, fresh external rating, apply report after; rebuild zip including new plan/evidence/fixes; record listing/integrity/sha; preserve RATING as external output. Remote CI conditional on Wed push confirmation.

## 11. Ticket graph (authoritative)

`tickets.md` mirrors this graph with full acceptance criteria.

| Ticket | Title | Blocked by | Scope / acceptance summary |
|---|---|---|---|
| **T01** | Ledgerly adoption, setup and recovery | none | Confirm baseline commit/39 tests (`python scripts/check.py`); adopt payload from temp `--home` into Ledgerly; preserve existing README/docs/bank sentinels; verify 17 skills/10 commands/12 templates/scripts/evals + `find_python.sh`; `/setup` writes `docs/agents/` local-markdown tracker/labels/domain docs; `/recover` reports baseline; validator passes; evidence pack started. |
| **T02** | CSV Discover, Define, Plan | T01 | Triage CSV request; multi-session Discover/Define/Plan in one context; `discovery.md`, `research/` cited, glossary/ADR, `spec.md` seams/acceptance, `tickets.md` vertical slices with blockers + owner approval, `plan.md`, `principles.md`, `risks.md`, `tdd.md`; resolve newline validation/UI filter/CLI confirmation/filename design questions; validator passes. |
| **T03** | CSV Build across service, CLI, HTTP, web, tests, docs | T02 | Build CSV ticket graph with `implement-spec` on integration branch, one fresh implementer per ticket, TDD red→green; service formatter/filter/quoting/empty/JSON-unchanged tests; CLI `--format`/filters/streams/exit codes/JSON regression; HTTP export headers/filters/400/405/route/no-store + existing endpoints; web button/filter sync/download/error/disabled/styles + manual/browser evidence; docs/test count/FEATURE_REQUEST status; `python scripts/check.py` and full unittest green; commits/activeContext. Use `/build` + `implement` for final docs ticket or any genuine small residual; do not invent bugs. |
| **T04** | CSV Verify, Converge, Learn + generator | T03 | Fresh-context reviewer at exact SHA; `code-review` two axes; acceptance audit in `verification.md`; `features.json` gates run via `verify_feature.py`; `new_verification_skill.py ledgerly` generated + Launch/Doctor/Drive/Evidence/Cleanup executed (scripted vs manual); findings fixed; `/converge` status converged; `/learn` SESSION `Verified`, logs, lessons/decisions, handoff, fresh-context resume, archive/prune temp test; validator passes. |
| **T05** | Cross-platform runtime proof | T04 (fresh diff) | Run kit install/verify/wrapper/payload matrix on Windows PowerShell 5.1 + pwsh 7 + Git Bash, WSL Ubuntu; attempt Docker Linux and Bash 3.2 (container/source); test all targets/flags/spaces/no-clobber/force/dry-run/payload wrappers; fix any defects with tests; record exact platform/version/output and unverified platforms. Does not require Ledgerly feature changes. |
| **T06** | Live trigger eval, task A/B, Codex runtime | T04, T05, paid approval for live; T07 for fake-omp test if available | Fake-omp runner mechanics can run once T07 lands; then smoke + full 3-trial live trigger eval with pinned model (record date/model/harness/trials/rates/limits); preregistered Ledgerly 2×2×3 A/B on copies with hidden tests + blind fresh grading (honest result); Codex isolated-home real check; AntiGravity only if present; record parked items. |
| **T07** | Kit honesty fixes + behavioral checks | T01 (adoption evidence), can run parallel with T02–T04 | Fix stale HANDOVER/activeContext/evals README claims; add behavioral/consistency checks listed in §5/§10; demonstrate each new check fails on old tree/fixture then passes; add fake-omp/validator/generator/installer/tamper tests; run `verify.py` categories/full, evals static/outcome, sync check, bank validator; record outputs. |
| **T08** | Kit closure, release, external fresh rating, conditional remote CI | T04, T05, T06, T07 | Fresh-context Verify review of frozen kit SHA + acceptance audit; update kit docs only with actual evidence; freeze SHA; prepare rater snapshot/evidence; fresh-context independent external rater with same rubric (no prior scores/target, raw report preserved); apply report honestly (Grade A only if >=90/floors/no P0); rebuild release zip including new plan/evidence/fixes with listing/`unzip -t`/testzip/sha256; record final Learn/SESSION/validation; if Wed confirms push, run remote CI matrix and record run IDs/conclusions; otherwise park remote CI explicitly. |

Execution order: T01 → T02 → T03 → T04, with T07 alongside after T01 (must finish before T06/T08) and T05 after T04; T06 after T04/T05/(T07 fake-omp); T08 last (conditional remote CI after freeze and confirmation). One fresh context per ticket; blockers first; every ticket records evidence and updates `activeContext.md`.

## 12. Pass/fail criteria

Pass requires:

- T01–T08 accepted; no open P0; any conditional remote/live item either actually run with recorded outputs or explicitly parked with approval record.
- Kit: `python scripts/verify.py` exit 0 with counts; new feature gates pass; `eval_skills.py --static` and `--outcome` pass; `sync-skills.py --check` OK; `validate_memory_bank.py .` passes; wrappers pass; new behavioral/link/inventory checks pass.
- Ledgerly: baseline + CSV tests green via `python scripts/check.py` and `python -m unittest discover -s tests -v`; all stage artifacts/templates validated; all 10 commands and 17 skills exercised or documented not-applicable; fresh reviewer exact SHA; `verify_feature.py` passes; `verify-ledgerly/SKILL.md` executed with Launch/Doctor/Drive/Evidence/Cleanup; fresh resume works.
- Behavioral proof replaces weak checks; no stale/false claims; parked items marked.
- Live evidence only from actual runs; A/B honestly reported.
- Release zip includes new artifacts and passes integrity/sha checks.
- External rater report on frozen SHA: total >=90, criterion floors met, no P0 -> Grade A recorded only then; otherwise report score/gaps without claiming A.

Fail if any gate is bypassed, any check deleted/edited to pass, any live/remote/cross-platform claim lacks output, or the rater gets prior scores/expected target or is not actually fresh-context.

## 13. Risks and blockers

See `risks.md`. Immediate decisions needed:

1. **Remote CI/push:** requires Wed's explicit confirmation; local branch is 5 commits ahead of origin. Without it, remote CI remains parked.
2. **Further paid evaluations:** the bounded trigger eval was already approved, run on pinned `opencode-go/deepseek-v4.1-flash` (`omp/19.8.9`, 68/68 cases, 204/204 trials, 17 skills avg 1.00) and recorded in `evals/results-live-2026-12-23.md`; task-level A/B was subsequently recorded (12 runs, 6/6 vs 6/6, **0.0 pp lift** ceiling, no skill reads in kit runs; hidden tests/raw per-run outputs/harness JSONL preserved under `evidence/live/artifacts/` — 194 files, manifest/sha256, secret scan clean; limits recorded — `evidence/live/ab-2026-12-23.md`). Any further paid evaluations or a new external fresh-context rating require separate budget/model approval and a pinned model.
3. **Bash 3.2/macOS runtime:** real GNU Bash 3.2.57 Linux proof is recorded in `evidence/bash32-2026-12-23.md` (syntax 6/6, installer 53/0, verification 50/0, static 66/66); Docker Linux container proof is recorded in `evidence/docker-2026-12-23.md` (Debian 13, bash 5.2.37, Python 3.11.14; installer 53/0, verification 50/0, static 66/66, bash -n 6/6); macOS and remote CI remain parked.
4. **AntiGravity runtime:** no executable found; parked unless provided.
5. **Ledgerly UI browser automation:** baseline has no browser test tooling; use HTTP/static/JS syntax checks and manual/browser evidence if available; add no dependency without approval.

## 14. Artifacts this feature will produce

Under `memory-bank/plans/2026-12-23-real-project-a-grade/`:

- `plan.md`, `tickets.md`, `risks.md`, `verification.md`
- `evidence/`: command logs, transcript excerpts, hashes, Ledgerly snapshot/archive, cross-platform logs, live/A-B outputs, release zip checks, `rater/` prompt and raw report.
- Optional `discovery.md`/`spec.md` only if plan-level decisions arise; feature artifacts live in Ledgerly's `memory-bank/plans/<date>-csv-export/`.

Ledgerly remains at `D:/Github/skills-e2e-project-2026-12-23/` with its own git history; no existing project under `D:/Github` is modified. The read-only snapshot for the rater is placed under `evidence/` or provided as a verified copy.

## 15. Execution status (2026-12-23 integration)

Historical plan kept intact; actual outcome recorded here and in `tickets.md`/`verification.md`:

- **T01 done:** Ledgerly baseline `4174309` 39 tests confirmed; payload adopted from temp home; `/setup` docs/agents written; `/recover` report recorded; 17 bundled skills + 10 commands in both command dirs + 12 templates; `check.py` green; evidence in `evidence/e2e/ledgerly-plans/evidence/{adoption,recover}-2026-12-23.md`. Kit defect found: `--target project --payload` polluted `.agents/skills`; fixed in `install.py` and covered by `verify.py`.
- **T02 done:** triage + Discover/Define/Plan with 2 cited research notes, glossary, ADRs 0001/0002, spec, 5 vertical tickets, plan/principles/risks/tdd; newline/confirmation/Visible-Filters/filename/scope decisions resolved; evidence in `discover-define-plan-2026-12-23.md` + copied plan docs.
- **T03 done:** CSV export implemented across service/models, CLI, HTTP, web UI, tests, docs through tickets 01-05 (`c4c0640`, `5ef558f`, `caf0762`, `ab02976`, `3cddd4c`, `dd570cf`); 60 tests final; scripted Chrome CDP UI evidence; no seeded bug invented.
- **T04 done:** `verification.md` rows all verified with scripted/manual split, 10 feature gates, generated `verify-ledgerly` skill executed, local review `review.md`, fresh-context review `review-fresh.md` at `960cb5a` (F1-F7), remediation `0595a50`, re-review at `17f6308` (`ready for kit closure`), N1 fix `49435a0`, `convergence.md` `Status: converged`, Learn/handoff/retro/SESSION/logs; final `49c3cc0e887b6f1645d3e624f6ae221c31c6cede` (plan correction; closure record `43c208c`).
- **T05 done:** Windows PowerShell 5.1/pwsh 7/Git Bash, WSL Ubuntu 24.04, six targets/flags/guards, payload runtime, Ledgerly check under Windows Python 3.13 / WSL Python 3.12; real GNU Bash 3.2.57 Linux proof recorded in `evidence/bash32-2026-12-23.md`; Docker Linux proof recorded in `evidence/docker-2026-12-23.md` (Docker Desktop 28.4.0, Debian 13, bash 5.2.37, Python 3.11.14); macOS/AntiGravity/Codex live load parked with exact evidence — `evidence/runtime-2026-12-23.md`.
- **T06 evidence complete (null A/B lift):** fake-`omp` mechanics verified; smoke 1/1; original full 68×3 live trigger eval on `opencode-go/deepseek-v4.1-flash` (`omp/19.8.9`), 2026-12-23T03:29:43→03:41:10+08:00 (686.89s), exit 0, 68/68 cases ≥0.5, every case 3/3 (204/204 trials), 17 skills avg 1.00, no errors/timeouts — `evals/results-live-2026-12-23.md` (historical aggregate-only) + `evidence/live/`. Official raw-answer-backed rerun (`--raw`): 68/68 cases ≥0.5, 203/204 trials; `implement-pos-en-train` 2/3 (third `none`), implement 0.92, other 16 skills 1.00; 204 raw JSONL records, 0 parse errors, 0 secrets, no cherry-pick (`evals/results-live-2026-12-23-rerun.md`, `evidence/live/raw-live-2026-12-23.jsonl.gz`, `evidence/live/raw-live-2026-12-23.md`). Harness session on temp Ledgerly baseline observed `skill://grilling` loaded/followed (`evidence/live/harness-2026-12-23.md`; counts corrected to 286/294 parsed `<skills>` entries out of 362/370 total bullet lines). Task-level A/B 12 runs: 6/6 vs 6/6, **0.0 pp lift** ceiling, no skill reads in kit runs (`evidence/live/ab-2026-12-23.md`). Second-model subset `github-copilot/gpt-4o-mini`: 24 calls, 11/12 cases ≥0.5, 18/24 correct, 2 parsed wrong, 4 unparseable, one 0/2 (`evidence/live/results-live-copilot-gpt-4o-mini-2026-12-23.md`). Codex checked (live skill load unobserved/403), AntiGravity CLI absent — parked.
- **T07 done:** stale docs fixed, behavioral/consistency checks added with red-before/green-after evidence, payload + generated `verify-*` defect fixed — `evidence/kit-fixes-2026-12-23.md`.
- **T08 final external rating 88.0/B at `eb5e88c`; prior 86.5/B at `4253dd7` and 84.0/B at `f95dfe4` historical; round-4 corrections applied in this frozen tree:** fresh kit review/re-review chain closed at `cd008aa` (historical). Current external fresh-context final report on frozen `eb5e88c` records **88.0/100 (B)** (no P0; criteria 14/14/17/13.5/8.5/9/8.5/3.5; Verification/Eval realism decisive) at `evidence/rater/raw-report-2026-12-23-final.md`, sha256 `9d79b7e4...`, with rater audit trail metadata/prompt `evidence/rater/{metadata,prompt}-2026-12-23-final.md`. Prior external re-rating 86.5/B at `4253dd7` (`evidence/rater/raw-report-2026-12-23-rerating.md`, sha256 `ec9f0974...`), first external 84.0/B at `f95dfe4` (`evidence/rater/raw-report-2026-12-23.md`, sha256 `af6cedfb...`) and plain-agent 85/B at `25a8f63` are historical. Round-2/3 evidence (Bash 3.2.57 Linux proof, harness session, A/B null lift with preserved raw artifacts under `evidence/live/artifacts/` — 194 files, manifest/sha256, secret scan clean; limits recorded; gpt-4o-mini subset 18/24 correct/2 parsed wrong/4 unparseable/one 0/2, polish) recorded; official raw-answer-backed trigger rerun 68/68 cases ≥0.5, 203/204 trials, implement-pos-en-train 2/3 (third `none`), implement 0.92, other 16 skills 1.00, 204 raw JSONL records, original 204/204 aggregate-only preserved, no cherry-pick (`evals/results-live-2026-12-23-rerun.md`, `evidence/live/raw-live-2026-12-23.jsonl.gz`, `evidence/live/raw-live-2026-12-23.md`), and Docker Linux proof (`evidence/docker-2026-12-23.md`) recorded after the 88.0 report. The archive inspected by the 88.0 rater (`7b681d...`, 3,251,954 bytes, 459 entries/files, 19 `SKILL.md`, 0 parity diffs vs `eb5e88c` export) is historical/superseded after round-4 fixes. Round-4 corrections: ratings/pointers updated, harness counts corrected to 286/294 parsed `<skills>` entries out of 362/370 total bullet lines, stale-claim probes extended, raw report preserved, Docker and raw rerun integrated; final release archive rebuilt from this frozen final commit after round-4 fixes with external sidecar `D:/Github/skills-2026-12-23.zip.sha256` (outside archive; no in-repo checksum relied on). Next step is a new external fresh-context rating of the corrected final tree; remote CI/push, macOS, Codex/AntiGravity and human manual checks parked; no Grade A/new score claim.
- **Evidence pack:** `evidence/e2e/ledgerly-summary.md` + copied Ledgerly plan/review/verification/convergence/skill/evidence files; kit evidence index in the summary.
