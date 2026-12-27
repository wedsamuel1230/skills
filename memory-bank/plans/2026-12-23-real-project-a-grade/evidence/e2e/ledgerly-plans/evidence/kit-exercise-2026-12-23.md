# Kit exercise accounting — CSV export for transactions

**Project:** `D:/Github/skills-e2e-project-2026-12-23` (Ledgerly; local `main`, never pushed; kit repo `D:/Github/skills` not modified)
**Date:** 2026-12-23
**Purpose:** Account for all 17 bundled skills, all 10 installed commands, and both playbooks as exercised with evidence or explicitly `not-applicable`/skipped with owner and reason. This file was added to resolve fresh-review finding F4.
**Scope note:** These are agent-run exercises (the build worker, Verify worker, and this remediation worker are autonomous agents); no claim is made that a separate human operator performed manual browser/spreadsheet checks.
**Remediation fix commit:** `0595a50a62f5c1f956768d395839244cc26e0b24` (`fix: remediate fresh-review findings F1-F7 for CSV export`). **Fresh re-review:** `review-fresh.md` appended "Re-review after remediation" at `17f63080cf5c95095d804899edc101161dc7ee25`, verdict `ready for kit closure` (all F1–F7 resolved; N1 Low docs nit fixed in the closure commit). External kit rating/closure remains pending with kit owners and is not claimed here.

## Fresh-context review findings and resolutions (F1–F7)

Source: `memory-bank/plans/2026-12-23-csv-export/review-fresh.md` at exact SHA `960cb5acd6d2fecaafae210ee27aba305a3cb7eb` (verdict `blocked`). All fixes are local on `main`; the fresh re-review at `17f63080cf5c95095d804899edc101161dc7ee25` returned `ready for kit closure` with all F1–F7 resolved and N1 (Low docs nit) fixed in the closure commit.

| ID | Severity | Finding | Resolution | Evidence |
|---|---|---|---|---|
| F1 | High | Windows CLI CSV stdout used `sys.stdout.write` in text mode → CRLF and stored description `\n` mutated to `\r\n` | Added `_write_csv_stdout` writing `rendered.encode("utf-8")` to `sys.stdout.buffer` with flush; text fallback only when no `.buffer` (in-process StringIO). File mode/JSON unchanged. | `ledgerly/cli.py`; red/green record below and in `evidence/build-2026-12-23.md` |
| F2 | Medium | CLI stdout test and Gate F6 used `StringIO` and could not see OS translation; docs claimed LF without byte evidence | Added real-subprocess raw-byte test `test_export_csv_stdout_raw_bytes_are_lf_with_stored_description` (red on old code: `FAILED (failures=1)`, `b'\r'` found; green after fix; 60 tests). Rewrote Gate F6 to invoke `python -m ledgerly` via subprocess with raw bytes. Updated README/ARCHITECTURE/SECTIONS/verification claims only after true. | `tests/test_cli.py`; `verify_gates.py` F6; `features.json`; docs; verification evidence |
| F3 | Medium | Verification row U6 claimed human manual visual/mobile inspection that was not performed | Ran scripted headless Chrome CDP at 390x844. First run found real horizontal overflow (doc scrollWidth 632 vs viewport 390); fixed `web/styles.css` `.layout` with `grid-template-columns: minmax(0, 1fr)`. Final run: viewport 390, doc/body scrollWidth 375, no horizontal overflow, Export CSV visible (301x44) and enabled, filters single column. U6 now `verified (scripted); manual parked` and explicitly `Manual: not performed (parked; no human operator)`. | `evidence/mobile-390-2026-12-23.json`; Gate F8 layout check; `verification.md` U6 |
| F4 | Medium | Kit-exercise accounting missing for several skills/commands/playbooks | Added this file mapping all 17 skills, 10 commands, and both playbooks, including explicit `implement-spec`, `writing-for-agents`, `/pipeline`/step-copying, `implement`, `tdd`, and per-ticket `code-review` entries. | This file |
| F5 | Low | Stale closure records | Updated `memory-bank/master-plan.md`, `plan.md` checkboxes/status, `risks.md` statuses plus residual/parked checks and R10, `docs/FEATURE_REQUEST.md` outcome/clauses, `verification.md` fresh-review section/checklist, `convergence.md`, and appended remediation gaps to `tickets.md`. | Those files |
| F6 | Low | Generated `.agents/skills/verify-ledgerly/SKILL.md` had blank template fields | Filled concrete Launch/Doctor/Drive/Evidence/Cleanup commands, scripted-vs-manual split (manual parked), evidence pointers, and feature-map rows; kept valid frontmatter and sections. | `.agents/skills/verify-ledgerly/SKILL.md` |
| F7 | Low | Ignored `__pycache__` directories in working tree | Removed ignored caches; all final checks run with `PYTHONDONTWRITEBYTECODE=1`; no tracked or untracked caches remain. | Final hygiene check in `evidence/verify-2026-12-23.md` |

## Red-before / green-after for F1/F2

- **Red (old `sys.stdout.write` code):** `PYTHONDONTWRITEBYTECODE=1 python -m unittest tests/test_cli.py -v` → `Ran 14 tests ... FAILED (failures=1)`, `AssertionError: b'\r' unexpectedly found in b'id,date,...\r\n...'` in `test_export_csv_stdout_raw_bytes_are_lf_with_stored_description`, exit `1`.
- **Green (after `_write_csv_stdout` raw bytes):** same command → `Ran 14 tests ... OK`, exit `0`.
- **Gate:** `PYTHONDONTWRITEBYTECODE=1 python memory-bank/plans/2026-12-23-csv-export/verify_gates.py F6` → `F6 PASS`, exit `0` (subprocess raw bytes, no `b"\r"`, ends `b"\n"`, equals service UTF-8 bytes, file mode and errors intact).

## `/pipeline` command body and playbook step copying

- **Read in a fresh read:** `.opencode/commands/pipeline.md` was read directly (`cat` output, exit 0) in the remediation context; no slash-command autoload exists in this harness.
- **Body applied:** Read `RULES.kit.md` (repo uses `RULES.md` name from the kit), `AGENTS.kit.md`, `memory-bank/activeContext.md`, `memory-bank/SESSION.md`, and `PIPELINE.md` where gates needed clarity. Multi-session was selected because the task spans tickets/layers. Start point this pass: review remediation (earliest unfinished stage = Verify/follow-up). Current stage reported: **Verify remediation after fresh review**; artifact written: `verification.md`, `review-fresh.md` resolutions, `evidence/kit-exercise-2026-12-23.md`, `evidence/mobile-390-2026-12-23.json`; gate: re-run full checks + 10 feature gates at the remediation commit, then a fresh-context re-review (orchestrator to send; not claimed).
- `Skipped in this harness: slash-command autoload for /pipeline; this worker harness has no interactive slash-command loader. The .opencode/commands/pipeline.md body was read directly and followed.`
- `Skipped in this harness: copying selected multi-session.md playbook steps verbatim into a todo tool; this worker harness has no todo tool. Steps were read from multi-session.md and followed; this file and the plan evidence record the mapping.`
- `Skipped in this harness: fresh context window per ticket and implement-spec integration branch/worktrees; a single Build worker executed tickets 01-05 sequentially on local main (no remote), with one fresh-context reviewer at Verify.`
- `Skipped in this harness: interactive owner approval rounds; the harness is autonomous. Decisions were taken from docs/FEATURE_REQUEST.md, assignment constraints, and existing code, with owners recorded in discovery.md and activeContext.md.`

## Playbooks

| Playbook | Disposition | Evidence / reason |
|---|---|---|
| `multi-session.md` | Used for the feature (phases 0–3 followed; phase 2 executed by a single build worker sequentially on main instead of one fresh context per ticket; step-copying into todo skipped — see above) | `plan.md`, `tickets.md`, `discovery.md`, `spec.md`, `verification.md`, `convergence.md`, build/verify evidence; owner `csv-builder`/`ledgerly-verifier`; limitation single-worker harness. |
| `single-session.md` | Not applicable | Feature spans 5 tickets and multiple layers (domain/service/CLI/HTTP/web/docs), so the multi-session path was chosen at planning; owner `csv-builder` (planning worker). No single-session artifact expected. |

## The 17 bundled skills (`.agents/skills/*`, excluding generated `verify-ledgerly`)

| # | Skill | Disposition | Actual evidence or owner/reason |
|---|---|---|---|
| 1 | `code-review` | Exercised at Verify/seams; per-ticket use skipped and compensated | Local two-axis review `review.md` at `dd570cf`; fresh-context two-axis review `review-fresh.md` at `960cb5a` (F1–F7 recorded) and fresh re-review at `17f6308` (all resolved, verdict `ready for kit closure`; N1 fixed). `Skipped in this harness: per-ticket code-review before each of the five Build commits from .opencode/commands/build.md; single build worker executed tickets sequentially without separate reviewer contexts; covered by Verify review.md and the fresh-context reviews.` Owner: `csv-builder`/`ledgerly-verifier`. |
| 2 | `codebase-design` | Exercised in Discover/Define | Read in planning (`evidence/discover-define-plan-2026-12-23.md`); shaped the single shared seam `LedgerService.export_transactions_csv` and ADR-0002 (`docs/adr/0002-csv-export-shared-service-formatter.md`), highest-seam testing in `tdd.md`. |
| 3 | `domain-modeling` | Exercised in Discover/Define | Terms recorded in `GLOSSARY.md` (**CSV Export**, **Filter Parity**, **Major-Unit Decimal String**, **Visible Filters**, **Transaction Snapshot**); decisions captured as ADR-0001 and ADR-0002; referenced in discovery evidence. |
| 4 | `grill-with-docs` | Exercised in Discover with non-interactive decision frontier | `discovery.md` decision frontier/questions/alternatives/decision log; `GLOSSARY.md` and ADRs written as decisions settled; evidence `evidence/discover-define-plan-2026-12-23.md`. Live owner interview skipped (autonomous harness; decisions from FEATURE_REQUEST/assignment; owner Wed). |
| 5 | `grilling` | Exercised in Discover in written rounds | `discovery.md` unknown/research table, decision log, alternatives, and parked non-goals with owner Wed; no interactive chat rounds available (recorded skip in `evidence/discover-define-plan-2026-12-23.md`). |
| 6 | `handoff` | Exercised in Learn with documented path deviation | `memory-bank/plans/2026-12-23-csv-export/handoff.md` written with state, next steps, suggested skills, and harness notes. `Skipped in this harness: save handoff to OS temp dir; assignment requires committed plan-folder handoff.md.` Owner `ledgerly-verifier`. |
| 7 | `implement` | Exercised in Build (tickets 01–05) and this F1/F2 remediation cycle | Ticket-by-ticket implementation with TDD at agreed seams recorded in `evidence/build-2026-12-23.md` (red-before/green-after commands and commit SHAs); remediation F1/F2 red/green recorded in `evidence/build-2026-12-23.md` and this file. Skill file read directly; no interactive skill-tool autoload. |
| 8 | `implement-spec` | **Not used / skipped** | Single Build worker executed tickets 01–05 sequentially on local `main`; no integration branch, worktree graph, or per-ticket background implementers existed. Owner: `csv-builder` (assignment limitation). Ticket-driven TDD (`implement` + `tdd`) was used instead; `implement-spec` flow is not claimed. |
| 9 | `memory-bank-management` | Exercised in Recover/Build/Verify/Learn and remediation | `memory-bank/activeContext.md`, `SESSION.md`, `logs/2026-12-23.md`, `projectbrief.md`, `master-plan.md` read/updated; `scripts/validate_memory_bank.py .` passes; archive threshold tested in a temp copy (22 entries → 12 archived, 10 kept) recorded in `evidence/verify-2026-12-23.md`. |
| 10 | `research` | Exercised in Discover (direct worker, no background subagent) | `research/python-csv-format-2026-12-23.md` and `research/http-csv-delivery-2026-12-23.md` cite primary sources (Python csv docs, RFC 4180, RFC 6266); `Skipped in this harness: spawning a separate background research agent; the single discovery worker researched directly and cited sources.` Owner `csv-discovery`. |
| 11 | `retro` | Exercised in Learn | `memory-bank/plans/2026-12-23-csv-export/retro.md` (environment observations, kit payload defect, generated skill improvement, lessons). `Skipped in this harness: interactive user confirmation in retro; autonomous run from recorded evidence.` Owner `ledgerly-verifier`. |
| 12 | `setup-matt-pocock-skills` | Exercised in Setup/adoption | `evidence/adoption-2026-12-23.md` section `/setup execution`; `docs/agents/issue-tracker.md` (local markdown `.scratch/`), `triage-labels.md` (canonical five labels), `domain.md` (single-context `GLOSSARY.md` + `docs/adr/`); commit `16c0d67`; `AGENTS.md` block skipped because neither file existed and owner choice was unavailable. |
| 13 | `tdd` | Exercised in Build and F1/F2 remediation | Build `evidence/build-2026-12-23.md` records red-before/green-after for tickets 01–05; this remediation records red-before (`FAILED (failures=1)` with `b'\r'`) then green (`Ran 14 tests ... OK`) for the real-subprocess CLI test; Gate F6 subprocess raw-byte check. Owner `csv-builder`. |
| 14 | `to-spec` | Exercised in Define | `spec.md` + `.scratch/csv-export/spec.md` mirror with implementation/testing decisions, out-of-scope, traceability; `evidence/discover-define-plan-2026-12-23.md`. Live owner seam confirmation skipped (autonomous; recorded). |
| 15 | `to-tickets` | Exercised in Plan | `tickets.md` and `.scratch/csv-export/issues/01-05*.md` with blocking edges, red/green expectations, acceptance criteria; later appended F1–F7 remediation section in `tickets.md`. |
| 16 | `triage` | Exercised in Triage | `.scratch/csv-export/triage.md`, classification enhancement → ready-for-agent, routed to multi-session pipeline; recorded in `evidence/discover-define-plan-2026-12-23.md`. |
| 17 | `writing-for-agents` | **Not applicable** for this feature exercise | No `AGENTS.md`/`CLAUDE.md`, skill authoring, or steering-doc redesign was part of the feature scope. The generated `verify-ledgerly` skill came from `scripts/new_verification_skill.py` template and was filled mechanically with app-specific commands in remediation (F6); it was not authored through this skill. Owner: `csv-builder`/remediation worker. |

## The 10 installed commands (`.opencode/commands/*.md`)

All command files are installed and were read as text; slash-command autoload is unavailable in this harness, so each body was followed directly (recorded below). `Skipped in this harness: slash-command autoload (/<command>); no interactive slash-command loader; .opencode/commands/<name>.md bodies were read and followed.`

| # | Command | Disposition | Where executed / evidence |
|---|---|---|---|
| 1 | `pipeline` | Read and applied in remediation; full run recorded above | `.opencode/commands/pipeline.md` read directly; multi-session chosen; stage/artifact/gate reported in this file and `verification.md`. Step-copying skip recorded. |
| 2 | `setup` | Executed in adoption/setup | `evidence/adoption-2026-12-23.md` `/setup execution` (read command, `setup-matt-pocock-skills`, configured tracker/labels/domain docs in `docs/agents/`); commit `16c0d67`. |
| 3 | `recover` | Executed in Discover and remediation entry | Recovery note in `evidence/discover-define-plan-2026-12-23.md`; this remediation read `activeContext.md`, `SESSION.md`, `review-fresh.md`, and current plan/test state before edits; next action updated in `activeContext.md`. |
| 4 | `discover` | Executed in Discover | `discovery.md`, `research/*.md`, `GLOSSARY.md`, ADRs; evidence `evidence/discover-define-plan-2026-12-23.md`; non-interactive owner interview skip recorded. |
| 5 | `define` | Executed in Define | `spec.md` and `.scratch/csv-export/spec.md`; seams and decisions recorded in spec/discovery; evidence `evidence/discover-define-plan-2026-12-23.md`. |
| 6 | `plan` | Executed in Plan | `tickets.md` (blocking graph, acceptance criteria), `.scratch/csv-export/issues/01-05`; plan/tdd/principles/risks artifacts; F1–F7 appended to `tickets.md` in remediation. |
| 7 | `build` | Executed for tickets 01–05 and remediation F1/F2/F7 | Build evidence `evidence/build-2026-12-23.md` with per-ticket red/green, narrow tests, `check.py`, and commit SHAs (`c4c0640`, `5ef558f`, `caf0762`, `ab02976`, `3cddd4c`, `dd570cf`); remediation commit SHAs in evidence. Per-ticket `code-review` step skipped as recorded in the code-review row above and in `evidence/build-2026-12-23.md`/this file. |
| 8 | `verify` | Executed at Verify and remediation | `verification.md` acceptance rows, `features.json`/`verify_gates.py` (10 gates, F6 subprocess raw bytes), `evidence/verify-2026-12-23.md`, generated+filled `verify-ledgerly`, fresh review `review-fresh.md` (F1–F7) and fresh re-review at `17f6308` (`ready for kit closure`; N1 fixed); remediation and closure reruns recorded in verify evidence. `scripts/verify_feature.py memory-bank/plans/2026-12-23-csv-export` passes 10/10. |
| 9 | `converge` | Executed at Verify/Converge and updated after fresh review | `convergence.md`: fresh-review gaps F1–F7 plus N1 appended to `tickets.md` and resolved; no open gaps; parked non-goals listed; fresh re-review at `17f6308` completed (`ready for kit closure`); external kit rating pending with kit owners (not claimed). |
| 10 | `learn` | Executed at Learn and remediation closeout | `memory-bank/activeContext.md` (next action), `SESSION.md` appended entries, `logs/2026-12-23.md`, `handoff.md`, `retro.md`, `projectbrief.md`, `master-plan.md` closure; remediation adds a new SESSION/log entry with verified commands and commit SHA. |

## Generated project-local skill (not one of the 17 bundled)

- `.agents/skills/verify-ledgerly/SKILL.md` — generated by `python scripts/new_verification_skill.py ledgerly` during Verify (evidence `evidence/verify-2026-12-23.md`), excluded from bundled count by the fixed payload `eval_skills.py` (`verify-*`), and filled with concrete app-specific commands/feature map/evidence split in remediation F6. It is included in `scripts/eval_skills.py --static`/`--outcome` checks with the generated skill present (48/48 and 7/7 expected).

## Honesty limits

- No human operator performed manual visual styling, mobile-width, or spreadsheet-open inspection; those are marked `Manual: not performed (parked; no human operator)` in `verification.md` U6 and `verify-ledgerly`.
- Real browser evidence is scripted (temporary Chrome/CDP harness outside the repo, not committed as a dependency). It proves DOM/download/error/390px layout behavior, not human aesthetic judgment.
- `implement-spec`, single-session playbook, per-ticket isolated `code-review`, background research agents, and slash-command autoload were not used; each is recorded as skipped/not-applicable with owner/reason above.
- No push was performed; commits are local on `main` in Ledgerly only. The kit repository `D:/Github/skills` was not modified by this remediation.
