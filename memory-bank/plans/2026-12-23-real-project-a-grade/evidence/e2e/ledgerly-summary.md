# Ledgerly real-project evidence summary (2026-12-23)

> **Historical snapshot (2026-12-23):** this pack records the Ledgerly E2E validation at completion. Current kit state is in `memory-bank/activeContext.md`, `RATING.md` and the current rater/evidence files; the "Not claimed" section below reflects the snapshot and is updated with subsequent results where noted.

Self-contained summary and index for the Ledgerly validation vehicle. This pack contains copies of the key Ledgerly plan/evidence files; the live project tree remains at the path below.

## Repository

- **Path:** `D:/Github/skills-e2e-project-2026-12-23` (Ledgerly — local-first personal expense tracker, Python stdlib only, plain HTML/CSS/JS, `requires-python >=3.11`).
- **Final commit:** `49c3cc0e887b6f1645d3e624f6ae221c31c6cede` — `docs: correct stale plan re-review status` (local `main`, never pushed; prior closure record `43c208c8f0e1a600855480df851127c756bf5d07`).
- **Baseline commit:** `4174309a1d48c7e3e4c5d21d19b2f9775945ff9f` — `4174309 Initial Ledgerly baseline` (39 tests passing, no CSV code).
- **Working tree at pack assembly:** clean (`git status --short` empty); no `__pycache__`/`.pyc` present.
- **Scope:** Ledgerly only; the kit repo is `D:/Github/skills` (never edited by Ledgerly workers). The kit was validated on this project; no pre-existing `D:/Github` project was modified.

## Project sections

| Section | Files | Responsibility |
|---|---|---|
| Domain models | `ledgerly/models.py` | `Account`, `Transaction`, money/date parsing, description newline policy, text validation |
| Persistence | `ledgerly/storage.py` | `JsonStore`, validated load, atomic temp-file + `os.replace` |
| Service | `ledgerly/service.py` | `LedgerService`, filters, summary, budgets, `export_transactions_csv`, `export_snapshot` |
| CLI | `ledgerly/cli.py`, `ledgerly/__main__.py` | argparse, human/JSON/CSV output, `serve`, `export --format {json,csv}` |
| HTTP API | `ledgerly/server.py` | `ThreadingHTTPServer`, JSON API, `GET /api/transactions/export.csv`, static serving |
| Web UI | `web/index.html`, `web/app.js`, `web/styles.css` | Summary, transactions/form, budgets, filters, **Export CSV** (Visible Filters, Blob download) |
| Tests | `tests/test_*.py` | 5 modules, temp dirs, ephemeral ports, real-subprocess raw-byte CLI regression |
| Tooling | `scripts/check.py`, `pyproject.toml` | in-memory compile, 60 unittest tests, CLI `--help` smoke, zero dependencies |
| Docs | `README.md`, `docs/ARCHITECTURE.md`, `docs/SECTIONS.md`, `docs/FEATURE_REQUEST.md`, `docs/adr/0001-*`, `docs/adr/0002-*`, `GLOSSARY.md` | behavior, ownership, CSV contract, approved deviations |
| Kit payload | `.agents/skills/` (17 bundled + generated `verify-ledgerly`), `.opencode/commands/` + `.agents/commands/` (10 each), `templates/`, `PIPELINE.md`, `RULES.kit.md`, `AGENTS.kit.md`, payload `scripts/`, `evals/` | installed from a temp `--home` with no-clobber |
| Feature plan/evidence | `memory-bank/plans/2026-12-23-csv-export/` | discovery, research, spec, tickets, plan, principles, risks, tdd, verification, features.json, verify_gates.py, convergence, review(s), handoff, retro, evidence/* |

## Pipeline and commits (baseline → final)

| Stage | Commit(s) | Result |
|---|---|---|
| Adoption/setup/recover | `16c0d67` adoption + setup; `73c67ef` evidence; `c8b8cf6` recover; `1b9de06` fixed payload verification | 39-test baseline green; payload adopted from temp home; existing README/docs/data preserved; `/setup` docs under `docs/agents/`; 17 skills + 10 commands in both command dirs; 12 templates; bank validator passed; `check.py` still 39 tests |
| Discover/Define/Plan | `01cdf8e` | triage brief; discovery + 2 cited research notes; glossary + ADRs 0001/0002; spec; 5 vertical tickets; plan/principles/risks/tdd; design questions resolved (newline allowance, Visible Filters, stderr confirmation, fixed filename, extra filters out of scope) |
| Build tickets 01–05 | `c4c0640` service/models; `5ef558f` CLI; `caf0762` HTTP; `ab02976` web UI; `3cddd4c` docs; `dd570cf` build closeout (`dd570cfd841af27cae1e4d895c97e5adc2ce1259`) | Notable: CLI commit evolved from 6 to 14 tests; build ended at 59 tests (ticket 04 CDP UI check; no browser dependency added) |
| Verify/Converge/Learn | `f62fdc4` | `verification.md` acceptance audit; `review.md` local two-axis; 10 gates in `features.json` + `verify_gates.py`; generated `.agents/skills/verify-ledgerly/SKILL.md` executed Launch/Doctor/Drive/Evidence/Cleanup; convergence `Status: converged`; SESSION/logs/handoff/retro; kit payload `verify-*` exclusion defect reproduced then fixed in kit and synced copy-only |
| Fresh-context review | `960cb5acd6d2fecaafae210ee27aba305a3cb7eb` reviewed | `review-fresh.md` verdict **blocked**, findings F1–F7 |
| Remediation | `0595a50a62f5c1f956768d395839244cc26e0b24` fix; `91838a0` evidence; `17f63080cf5c95095d804899edc101161dc7ee25` activeContext; `960cb5a`/`9e0e799` Learn | F1–F7 fixed; CLI subprocess raw-byte test red→green; 60 tests; Gate F6 rewritten; scripted 390px Chrome check; kit-exercise accounting file |
| Fresh re-review | exact SHA `17f63080cf5c95095d804899edc101161dc7ee25` | appended `review-fresh.md` verdict **ready for kit closure**; all F1–F7 resolved; new Low docs nit N1 |
| Final closure | `49435a08cd0cc875f741ed818a690d83932fb5a1` N1 fix; `43c208c8f0e1a600855480df851127c756bf5d07` closure record; `49c3cc0e887b6f1645d3e624f6ae221c31c6cede` plan correction | N1 fixed in `docs/SECTIONS.md`; closure records finalized; Ledgerly plan.md re-review status corrected and pack copy refreshed byte-identically |

## Acceptance counts (independently re-run from the pack's final Ledgerly tree, 2026-12-23)

| Check | Command | Result |
|---|---|---|
| Full check | `PYTHONDONTWRITEBYTECODE=1 python scripts/check.py` | `Ran 60 tests ... OK`, CLI smoke passed, `All checks passed.`, exit 0 |
| Tests | `python -m unittest discover -s tests -v` | 60 OK: 12 models, 6 storage, 17 service, 14 CLI, 11 server |
| Feature gates | `python scripts/verify_feature.py memory-bank/plans/2026-12-23-csv-export` | 10 PASS (F1–F10), exit 0 |
| Static eval (payload) | `python scripts/eval_skills.py --static` | 48/48 passed, 0 failed, exit 0 |
| Outcome eval (payload) | `python scripts/eval_skills.py --outcome` | 7 passed, 0 failed, 0 pending, exit 0 |
| Memory bank | `python scripts/validate_memory_bank.py .` | 31 passed, 0 failed, exit 0 |
| JS syntax | `node --check web/app.js` | exit 0 |
| UI browser | headless Chrome CDP (recorded) | Visible Filters download byte-identical to endpoint; disabled/`aria-busy`; error in `role=alert`; 390×844 no horizontal overflow |
| Human manual checks | visual/mobile inspection and spreadsheet-open | `Manual: not performed (parked; no human operator)` — not claimed as verified |

## Fresh review findings (F1–F7) and resolution

- **Reviewer:** separate fresh-context Verify reviewer, no authoring history, reviewed exact SHA `960cb5acd6d2fecaafae210ee27aba305a3cb7eb`; report preserved in `ledgerly-plans/review-fresh.md`.
- **Verdict at 960cb5a:** `blocked` (F1 High, F2–F4 Medium, F5–F7 Low).
- **Re-review at 17f6308:** all F1–F7 resolved; verdict `ready for kit closure`; one new Low nit N1 fixed in `49435a0`.

| ID | Finding | Resolution |
|---|---|---|
| F1 High | Windows CLI CSV stdout used text-mode write → CRLF and mutated stored description `\n` to `\r\n` | `_write_csv_stdout` writes raw UTF-8 bytes to `sys.stdout.buffer` (text fallback only for StringIO); subprocess output LF/no-BOM/byte-identical to service |
| F2 Medium | CLI stdout test/gate used `StringIO`, blind to OS translation; docs overclaimed LF | Real-subprocess raw-byte test added (red on old code with `b"\r"`, green after fix; 60 tests); Gate F6 rewritten with subprocess raw bytes; docs updated after true |
| F3 Medium | Verification row U6 claimed unperformed human manual visual/mobile inspection | Scripted 390×844 headless Chrome CDP check run; real overflow found and fixed (`.layout` `minmax(0, 1fr)`); U6 now scripted verified with human manual explicitly parked/not performed |
| F4 Medium | Kit exercise accounting missing for several skills/commands/playbooks | `evidence/kit-exercise-2026-12-23.md` maps all 17 skills, 10 commands, both playbooks with explicit skips/not-applicable |
| F5 Low | Stale closure records (master-plan, plan, risks, FEATURE_REQUEST, verification) | Updated closure records; re-review markers updated in closure commit |
| F6 Low | Generated `verify-ledgerly/SKILL.md` had blank template fields | Filled concrete commands, feature map, evidence pointers, scripted-vs-manual split |
| F7 Low | Ignored `__pycache__` directories in working tree | Removed; final checks run with `PYTHONDONTWRITEBYTECODE=1`; no tracked caches |
| N1 Low | `docs/SECTIONS.md` CLI test-ownership wording said no subprocess | Updated in closure commit `49435a0` to describe in-process tests plus the real-subprocess raw-byte regression test |

## Pack contents

- `ledgerly-plans/`: `discovery.md`, `spec.md`, `tickets.md`, `plan.md`, `principles.md`, `risks.md`, `tdd.md`, `verification.md`, `convergence.md`, `review.md`, `review-fresh.md`, `handoff.md`, `retro.md`, `features.json`, `verify_gates.py`, `research/*.md`, `evidence/*.md|json` (7 files).
- `ledgerly-docs/`: `FEATURE_REQUEST.md`, `adr/0001-*`, `adr/0002-*`.
- `ledgerly-skill/SKILL.md`: generated project-local `verify-ledgerly` skill.
- `ledgerly-summary.md`: this file.

## Kit evidence index

Paths are relative to `memory-bank/plans/2026-12-23-real-project-a-grade/`:

- `evidence/kit-fixes-2026-12-23.md` — kit stale-doc fixes, behavioral/consistency checks in `scripts/verify.py`, installer/payload wrapper-pollution defect and generated `verify-*` exclusion in `scripts/eval_skills.py`, with red-before/green-after outputs.
- `evidence/runtime-2026-12-23.md` — historical snapshot: Windows PowerShell 5.1/pwsh/Git Bash, WSL Ubuntu, installer targets/flags/guards, fake-`omp` live-runner mechanics, Codex/AntiGravity/Docker/macOS parked statuses; real GNU Bash 3.2.57 Linux proof is recorded separately in `evidence/bash32-2026-12-23.md`.
- `evidence/live-probe-2026-12-23.md` — live trigger eval feasibility probe (harness, auth, pinned model, smoke run, cost/time estimate).
- `evals/results-live-2026-12-23.md` (kit repo) + `evidence/live/{summary.md,results-live-2026-12-23.md}` — full 68×3 live trigger eval (`omp/19.8.9`, `opencode-go/deepseek-v4.1-flash`, 2026-12-23T03:29:43→03:41:10+08:00, 686.89s, exit 0, 68/68 cases ≥0.5, every case 3/3 = 204/204 trials, all 17 skills avg 1.00, sha256 `6db28b4a6bf4d31deaf4c98e9639dda155fec334280cb13c68a4a30be5e13bdb`); `evidence/live-probe-2026-12-23.md` holds feasibility/smoke/raw summary.
- `evidence/e2e/` — this self-contained Ledgerly pack.

## Not claimed

- External fresh-context kit rating: current recorded **86.0/100 (B)** at frozen commit W `8b0644e4c36b2bbd1e4df3b60e2322a7278adbc4` (rater-9, 2026-12-23; raw report `evidence/rater/raw-report-2026-12-23-final-verdict-4.md`, 25,711 B sha256 `d1f5da11...`, prompt/metadata `prompt-2026-12-23-final-verdict-4.md`/`metadata-2026-12-23-final-verdict-4.md`; W14.0/I13.5/V17.0/S13.5/C8.0/Cont8.5/Docs8.0/Eval3.5; no P0; no Grade A claim). W is the rated tree; next external rating follows the final frozen commit. Historical ratings: 88.5/B at T `00655c0`, 87.0/B at R `cd6f05b`, 85.0/B at P `aa19cf3`, 87.0/B at M `45fe1bc`, 85.5/B at K `ecff964`, 88.0/B, 86.5/B, 84.0/B, plain-agent 85/B — all historical (`docs/rating-history.md`). Current provenance: **17/17 commits/folder trees verified online** (16 `mattpocock/skills` + private `wedsamuel1230/hook` via authenticated `gh`); **16/17 upstream-identical bodies**; `memory-bank-management` is an intentional local fork (6 shared content diffs, 17 CRLF/LF-only, local preserved `LICENSE`/`agents/openai.yaml`, upstream 4 `.pyc`, both absent `templates.obsidian/`; `body_sha256` local snapshot; `sync-skills.py --check` offline/local-only); no full provider-independent body claim (`evidence/{provenance,hook-upstream-diff}-2026-12-23.md`). Archive exact metadata lives only in external sidecar `D:/Github/skills-2026-12-23.zip.sha256`; older archives historical/superseded.
- Human manual visual/mobile and spreadsheet-open checks on Ledgerly: parked/not performed.
- Task-level outcome A/B was subsequently recorded (12 runs, 6/6 vs 6/6, **0.0 pp lift** ceiling, no skill reads in kit runs; hidden tests, raw per-run outputs and harness JSONL are preserved under `evidence/live/artifacts/` — 194 files, manifest/sha256, secret scan clean; limits recorded); harness `skill://grilling` session, official raw-answer-backed trigger rerun (203/204 trials, raw JSONL preserved, no cherry-pick), real GNU Bash 3.2.57 Linux proof and Docker Linux proof (Debian 13, bash 5.2.37, Python 3.11.14; installer 53/0, verification 50/0, static 66/66, bash -n 6/6) were also recorded. Codex live skill load in temp home, AntiGravity live runtime, macOS runtime and remote CI/push remain parked as recorded in the kit plan verification/risks.
