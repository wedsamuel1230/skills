# Fresh-context review — CSV export for transactions

**Exact reviewed SHA:** `960cb5acd6d2fecaafae210ee27aba305a3cb7eb` (HEAD of local `main`; clean working tree)
**Baseline / fixed point:** `4174309a1d48c7e3e4c5d21d19b2f9775945ff9f`
**Date:** 2026-12-23
**Reviewer context:** fresh-context Verify reviewer; did not write the feature, feature tests, docs, or verification artifacts. No production code, docs, skills, or kit files were modified for this review; only this file was written (uncommitted; orchestrator to commit). No push performed.
**Post-Verify delta:** `dd570cf..960cb5a` changes only verification/Learn artifacts, memory bank, generated `verify-ledgerly` skill, and the synced payload `scripts/eval_skills.py`; no production or test code changed after `dd570cf`.

## Method and commands actually run

| Command | Result |
|---|---|
| `git rev-parse HEAD` / `git status --porcelain --untracked-files=all` | `960cb5acd6d2fecaafae210ee27aba305a3cb7eb`; status empty (clean; ignored bytecode caches noted below) |
| `python scripts/check.py` | `Compiled 17 Python files in memory.` `Ran 59 tests ... OK` `CLI --help smoke check passed.` `All checks passed.` exit `0` |
| `python -m unittest discover -s tests -v` | `Ran 59 tests ... OK` (12 models, 6 storage, 17 service, 13 CLI, 11 server), exit `0` |
| `node --check web/app.js` | exit `0`, no output |
| `python scripts/validate_memory_bank.py .` | `28 passed, 0 failed`, exit `0` |
| `python scripts/eval_skills.py --static` | `static: 48/48 checks passed, 0 failed`, exit `0`; `bundled skills count is 17 (found 17, layout payload)` with `verify-ledgerly` present |
| `python scripts/eval_skills.py --outcome` | `outcome: 7 passed, 0 failed, 0 pending`, exit `0` |
| `python scripts/verify_feature.py memory-bank/plans/2026-12-23-csv-export` | 10 `PASS` (F1–F10), `feature: 2026-12-23-csv-export`, exit `0` |
| Temp negative fixtures (pending `passes=false`; `passes=true` with failing check; missing `check`; passing control) | pending exit `1`; failing-check exit `1`; missing-check exit `1`; passing exit `0` (fail-closed verified) |
| Independent CLI audit (temp data dir, `python -m ledgerly ...`, captured pipe and redirected file bytes) | JSON default/file/invalid filters exit `2` behave; **CSV stdout mode raw bytes contain `\r\n` and mutate embedded description `\n` to `\r\n`** (finding F1); `-o FILE` is LF/no-BOM and stderr confirmation matches text |
| Independent HTTP audit (temp data dir, `create_server(..., port=0)`, real HTTP client) | `GET /api/transactions/export.csv` returns `200`, `text/csv; charset=utf-8`, fixed `Content-Disposition`, `Cache-Control: no-store`, byte-accurate length, LF/no-BOM body, correct filters/empty; invalid filters `400` JSON; `POST`/`PUT` `404`; `DELETE`/`PATCH` `405` with `Allow: GET, POST, PUT`; static assets and `/api/transactions` intact |
| Code inspection + recorded evidence audit | `ledgerly/{models,service,cli,server}.py`, `web/{index.html,app.js,styles.css}`, tests, `docs/*`, `GLOSSARY.md`, ADRs, `verify_gates.py`, `features.json`, `verification.md`, `review.md`, `convergence.md`, `handoff.md`, `retro.md`, Evidence files, `.agents/skills/verify-ledgerly/SKILL.md` inspected. Chrome evidence read; no independent browser rerun was performed. Equivalent Launch/Doctor/Drive checks were rerun via temp data dir + subprocess CLI + ephemeral HTTP server |

## Two-axis review

### Standards

- Service seam is shared and delegates filtering/ordering/validation to `list_transactions`; stdlib `csv`/`io` only; no new dependencies; `export_snapshot` and JSON export path unchanged. **Pass.**
- Domain rule confines newline allowance to `Transaction.description`; categories and account names keep the control-character ban; no schema version bump; persisted `from_dict` path uses the same constructor validation. **Pass.**
- HTTP adapter matches existing route/error/method conventions and is matched before static handling; headers are exact, filename is fixed, `no-store` is set, byte length is correct. **Pass.**
- Web adapter uses the shared filter helper, DOM/`textContent` only, no external assets/dependencies, Blob download with revoked URL, disabled/`aria-busy` state in `finally`, and existing `role="alert"` area. **Pass** (visual/mobile manual claim issue in F3).
- Docs and tests mostly follow the repo standards (ownership, behavioral tests, temp dirs, ephemeral ports, temp counts). The CLI stdout test violates the behavioral-evidence standard because in-process `StringIO` cannot observe OS text-mode newline translation (F2); `verify-enabled`/docs therefore make an unsupported `\n` claim for CLI stdout (F2).
- Code style/scope: no material scope creep; only `aria-busy` added as an accessibility complement. Duplicated `parse_csv` helpers across test modules are minor and consistent with section isolation.
- **Standards verdict:** not clean until F1/F2 are fixed; otherwise no architectural violations.

### Spec

- **Service (S1–S10):** exact header/order/ISO dates/two-decimal unsigned amounts (`0.05`, `12.50`, `1234.50`, `1000.00`), filter parity, invalid-filter `ValidationError`, empty header-only output, stdlib quoting, LF/no-BOM/trailing newline, no non-transaction data, JSON snapshot unchanged, description newline normalization/rejection. **Pass** (service string itself is LF and round-trips).
- **CLI (C1–C6):** default JSON and `--format json` unchanged; `--format csv` filters; file mode UTF-8 LF, empty stdout, exact confirmation wording; invalid filters exit `2` with `error:`; storage errors exit `1`; empty result header-only. **Partial fail:** stdout mode on Windows emits CRLF and changes embedded stored `\n` to `\r\n` in the CSV field; compare `b'id,...\r\n'` and `csv.reader` description `'Lunch, "with Sam"\r\nsecond line'` vs stored `'Lunch, "with Sam"\nsecond line'` (F1). This violates FR1 `\n` line endings, cross-surface consistency, and "text preserved as stored"; acceptance criterion 2 is not met for newline-bearing descriptions on this platform.
- **HTTP (H1–H7):** exact status/headers/body/filter parity/empty `200`/invalid `400` JSON/storage `500`/method `404`/`405`/static route behavior; `/api/transactions` unchanged. **Pass** (verified independently and by tests/gates).
- **Web UI (U1–U5):** accessible `type="button"` Export CSV in Transactions filter form with hint; Visible Filters read at click time via shared helper; Blob download named `ledgerly-transactions.csv`; no navigation/filter loss; disabled/`aria-busy` while preparing; JSON error/fallback in `role="alert"`. **Pass** by code inspection and recorded real Chrome CDP evidence. **U6 partial:** static/CSS evidence passes, but the row claims `verified (scripted) + manual` for human visual/mobile-width inspection without any recorded operator/date/observation (F3).
- **Tests (T1–T2):** 59 tests green; no browser dependency; however CLI stdout test is in-process and blind to OS newline translation; verification/gates repeat the same blind spot (F2).
- **Docs (D1–D5):** README/ARCHITECTURE/SECTIONS/FEATURE_REQUEST updated with correct 59-test counts, flags, endpoint, headers, Visible Filters, newline policy, deviations, and no stale "proposed" claims. **Partial fail:** the fixed `\n` claim for CLI stdout is contradicted on Windows (F2); `FEATURE_REQUEST.md:183` still says Verify follows this build, and closure records still mark fresh-context review as not yet performed (F5).
- **Kit defect honesty:** generated `verify-ledgerly` payload eval failure and the `verify-*` exclusion are documented in `evidence/verify-2026-12-23.md`, `retro.md`, `handoff.md`, `SESSION.md`, and `activeContext.md`; payload script matches current kit worktree fix; static 48/48 and outcome 7/7 pass with generated skill retained. **Honest and verified** (but kit worktree changes remain uncommitted; kit closure must commit/package them).
- **Acceptance criteria:** AC1 pass; **AC2 partial fail (F1)**; AC3 pass; AC4 pass; AC5 pass for scripted/browser evidence (manual visual claim issue F3); AC6 pass for suite/green but CLI stdout coverage gap (F2); **AC7 partial fail (docs claim F2; stale FEATURE_REQUEST/verification wording F5)**.
- **Kit exercise:** all seven stages have artifacts; 10 command files/17 skills are installed. Build/Verify artifacts do not document `implement`, `implement-spec`, `writing-for-agents`, the `/pipeline` command/playbook step-copying, or per-ticket `code-review` as exercised or explicitly not-applicable (F4). `implement-spec` integration-branch flow is not evidenced; only `main` exists.

## Findings

| ID | Severity | File:line | Issue | Fix |
|---|---|---|---|---|
| F1 | **High (blocker)** | `ledgerly/cli.py:226` | CSV stdout mode uses `sys.stdout.write(rendered)`; on Windows text-mode stdout translates every `\n` to `\r\n`, including line endings and newlines inside quoted descriptions. Reproduced with a subprocess: raw stdout is `id,...\r\n...`; parsed description becomes `Lunch, "with Sam"\r\nsecond line` instead of stored `\n`. Violates FR1 `\n` endings, cross-surface consistency (service/HTTP/file are LF), "text preserved as stored", README `\n` claim, and acceptance criterion 2 for newline descriptions. | Write exact UTF-8 bytes to stdout (e.g. `sys.stdout.buffer.write(rendered.encode("utf-8"))` with a text fallback for StringIO) or reconfigure stdout with `encoding="utf-8", newline="\n"` before writing; flush. Add a real-subprocess regression test (pipe/file capture) that fails on old code and asserts raw bytes contain no `\r`, end with `\n`, and CSV round-trip equals stored description. |
| F2 | **Medium (blocker for evidence closure)** | `tests/test_cli.py:191-207`; `memory-bank/plans/2026-12-23-csv-export/verify_gates.py:221-246`; `memory-bank/plans/2026-12-23-csv-export/verification.md:25,26,34,64`; `README.md:107,227`; `docs/ARCHITECTURE.md:64`; `docs/SECTIONS.md:72` | The CLI stdout tests and gate F6 use `redirect_stdout(io.StringIO())` and `assertNotIn("\r", out)`, which bypasses OS text-mode translation and cannot detect F1. Verification rows S3/S4/C2/A2 and docs mark CLI stdout `\n`/round-trip as verified; the recorded direct run did not inspect raw stdout bytes. This is a verification/evidence integrity gap, not merely a missing style check. | After fixing F1, change the CLI gate/test to run a real subprocess with captured bytes (and file redirection), assert no `\r`, exact LF trailing newline, and description round-trip; update `verification.md` rows/evidence and rerun all gates/checks. Keep docs claim only after it is true on Windows. |
| F3 | **Medium (must correct before closure)** | `memory-bank/plans/2026-12-23-csv-export/verification.md:51` | Row U6 status is `verified (scripted) + manual` and claims `Manual: human visual styling/mobile-width inspection per documented steps`, but no operator, date, observation, or mobile-width result exists in Evidence; the Chrome JSON only covers scripted DOM/download/error behavior. Presenting an unperformed manual check as verified violates the manual/scripted separation rule. | Either run and record the documented manual styling/mobile-width inspection with operator/date/observations (label **manual**), or change U6 to scripted-verified with the manual visual/mobile check explicitly parked/not performed; remove `+ manual` from status until recorded. |
| F4 | **Medium (kit exercise completeness)** | `memory-bank/plans/2026-12-23-csv-export/evidence/build-2026-12-23.md:1-53`; `memory-bank/SESSION.md:31-55`; `.opencode/commands/build.md:1-13`; `memory-bank/plans/2026-12-23-csv-export/evidence/discover-define-plan-2026-12-23.md:19-33` | No recorded evidence that `implement`, `implement-spec`, and `writing-for-agents` were exercised (or documented not-applicable); no `/pipeline` command or `multi-session.md` playbook step-copy evidence; per-ticket `code-review` from `build.md` is not recorded; `implement-spec` integration-branch flow is absent (only local `main`, no integration branch). The kit expectation is observable exercise or explicit not-applicable, never file presence. | Add an explicit command/skill exercise matrix or not-applicable notes to the Ledgerly plan evidence/SESSION, recording exact artifacts/decisions for all 10 commands and 17 skills; exercise `implement`/`implement-spec`/`writing-for-agents` on a genuine applicable task if required (do not invent a bug), or justify not-applicable with recorded reasons and owner. |
| F5 | Low | `memory-bank/master-plan.md:4,7`; `memory-bank/plans/2026-12-23-csv-export/plan.md:26-76`; `memory-bank/plans/2026-12-23-csv-export/risks.md:12-20`; `docs/FEATURE_REQUEST.md:183`; `memory-bank/plans/2026-12-23-csv-export/verification.md:82,90` | Stale closure records: master-plan still has Phase 1 and "write first feature plan" unchecked; plan.md task checkboxes are all unchecked; all risk statuses remain `open`; FEATURE_REQUEST says "Verify stage ... follows this build"; verification.md/fresh-context section still says fresh-context review not performed and checkbox unchecked. | Update or mark historical/closed the completed plan, master-plan, and risks (with residual risks noted); update FEATURE_REQUEST outcome wording after closure; after committing this fresh review, update verification.md fresh-context line/checkbox and review reference to `review-fresh.md` (orchestrator action; do not edit checks to manufacture pass). |
| F6 | Low (observation) | `.agents/skills/verify-ledgerly/SKILL.md:15-75` | Generated skill has required frontmatter and Launch/Doctor/Drive/Evidence/Cleanup/Feature map sections, no placeholders, and was executed in evidence; however all concrete bullet fields and the feature-map table are blank template text, so the playbook itself contains no app-specific commands or recorded results. | Optionally fill the project-local skill with the concrete temp-data/ephemeral-port commands, feature map, and evidence pointers, or keep the generic generator output and rely on evidence (retro already recommends improving the template/generator). |
| F7 | Low (hygiene) | `ledgerly/__pycache__/`; `memory-bank/plans/2026-12-23-csv-export/__pycache__/` | Ignored bytecode caches from earlier Python runs exist in the working tree (timestamps 02:59/03:03, predating this review). `git status --porcelain --untracked-files=all` is clean and no `.pyc` is tracked, so D5's "no committed `__pycache__`" claim is true. | Remove ignored caches before handoff; continue running Python checks with `PYTHONDONTWRITEBYTECODE=1` (or ensure scripts/gates set it) so verification leaves no cache directories. |

## Kit and repository observations (non-findings)

- `git status --porcelain=v1 --untracked-files=all` is empty; no untracked project files or temp fixtures; all 14 post-baseline commits are local on `main`, no push, no tags/branches beyond `main`.
- `scripts/check.py`, memory-bank validator, skill static/outcome evals, and 10 feature gates all pass at the exact SHA; negative fixtures fail closed (exit `1`) and the passing fixture exits `0`.
- `verify-feature.sh` wrapper parity was not rerun in this review; `scripts/verify_feature.py` was run directly with its documented arguments. `scripts/eval-skills.sh` was not rerun; direct `eval_skills.py` modes match recorded results.
- `D:/Github/skills` (kit) currently has uncommitted changes including `scripts/eval_skills.py`; Ledgerly's copy is byte-identical to the kit working copy (`diff -q` exit `0`). The `verify-*` exclusion is honestly documented in Ledgerly evidence/retro/handoff; kit closure must commit and release that fix rather than relying on an uncommitted worktree.
- No independent Chrome run was performed here; UI findings rely on source inspection plus the recorded temporary CDP evidence in `evidence/verify-2026-12-23.md` and `build-2026-12-23.md`. This does not cover the manual visual/mobile claim (F3).

## Acceptance status

| Area | Status |
|---|---|
| Service CSV contract / filters / empty / JSON unchanged | Pass |
| CLI file mode, filters, JSON regression, invalid-filter exit `2`, storage error exit `1`, empty result | Pass |
| CLI stdout pure CSV bytes, LF endings, stored-description round-trip on Windows | **Fail (F1, F2)** |
| HTTP endpoint status/headers/body/filters/empty/400/500/404/405/static | Pass |
| Web UI button/Visible Filters/download/disabled/error/state preservation | Pass (scripted/source evidence); manual visual/mobile claim unrecorded (F3) |
| Tests and full suite | Pass (59 tests, exit 0); CLI stdout regression coverage gap (F2) |
| Docs and counts | Partial — counts/flags/headers accurate; CLI stdout `\n` claim unsupported on Windows (F2), stale closure wording (F5) |
| Feature gates (10) and fail-closed behavior | Pass |
| Generated verify-ledgerly sections and execution | Sections present; executed per evidence; template fields blank (F6) |
| Kit defect documentation (`verify-*` eval exclusion) | Pass (honestly documented; kit fix currently uncommitted in kit repo) |
| Kit exercise completeness (all 17 skills / commands / playbooks) | **Incomplete evidence (F4)** |

## Verdict

**`blocked`** — the CSV feature is not ready for kit closure until the following blockers are resolved and checks rerun at a new exact SHA:

1. **B1/F1 (High):** Fix Windows CLI CSV stdout newline translation/mutation (`ledgerly/cli.py:226`) so stdout is byte-identical UTF-8 LF CSV with descriptions preserved as stored.
2. **B2/F2 (Medium):** Add a real-subprocess CLI stdout regression test and fix gate F6/verification evidence/docs so they fail on the old behavior and verify raw bytes; rerun `check.py`, full unittest, feature gates, and update `verification.md`.
3. **B3/F3 (Medium):** Correct the U6 manual visual/mobile evidence claim in `verification.md` (record an actual manual inspection with operator/date/observations, or mark it not performed/parked and remove `+ manual`/manual-verified status).
4. **B4/F4 (Medium):** Provide recorded kit exercise evidence for `implement`, `implement-spec`, `writing-for-agents`, `/pipeline`/playbook step copying, and per-ticket `code-review` (or explicit not-applicable reasons/owner) so all 17 skills and 10 commands are accounted for.

Low items F5–F7 (stale closure records, blank generated-skill fields, ignored bytecode caches) should be cleaned before handoff but are not code blockers. After fixes, a fresh review at the new commit should re-run the gates and verify F1/F2 on Windows with a real subprocess; do not mark `verification.md` fresh-context complete until this review (and any follow-up) is recorded.

## Re-review after remediation

**Exact re-reviewed SHA:** `17f63080cf5c95095d804899edc101161dc7ee25` (HEAD of local `main`; parent `960cb5acd6d2fecaafae210ee27aba305a3cb7eb`; remediation fix `0595a50a62f5c1f956768d395839244cc26e0b24`, docs `91838a0`, closure-state `17f6308`). Working tree clean before this appended section; only this file was edited for this re-review (not committed; orchestration to commit).
**Context:** fresh-context follow-up re-review; no production, test, docs, skill, or kit files were modified by this reviewer.

### Commands run at `17f6308`

| Command / check | Observed result |
|---|---|
| `git rev-parse HEAD`; `git status --porcelain --untracked-files=all` | `17f63080cf5c95095d804899edc101161dc7ee25`; status empty before review-file edit |
| `PYTHONDONTWRITEBYTECODE=1 python scripts/check.py` | `Compiled 17 Python files in memory.` `Ran 60 tests ... OK` `CLI --help smoke check passed.` `All checks passed.` exit `0` |
| `PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -v` | `Ran 60 tests ... OK` (12 models, 6 storage, 17 service, 14 CLI, 11 server), exit `0` |
| `node --check web/app.js` | exit `0`, no output |
| `PYTHONDONTWRITEBYTECODE=1 python scripts/validate_memory_bank.py .` | `31 passed, 0 failed`, exit `0` |
| `PYTHONDONTWRITEBYTECODE=1 python scripts/eval_skills.py --static` | `static: 48/48 checks passed, 0 failed`, exit `0`; `bundled skills count is 17 (found 17, layout payload)` |
| `PYTHONDONTWRITEBYTECODE=1 python scripts/eval_skills.py --outcome` | `outcome: 7 passed, 0 failed, 0 pending`, exit `0` |
| `PYTHONDONTWRITEBYTECODE=1 python scripts/verify_feature.py memory-bank/plans/2026-12-23-csv-export` | `PASS F1` … `PASS F10`, `feature: 2026-12-23-csv-export`, exit `0` |
| Independent raw-byte CLI smoke (temp ledger; `python -m ledgerly` via `subprocess`, description `Lunch, "with Sam"\nsecond line`) | exit `0`, stderr `b''`; raw stdout no BOM, no `b"\r"`, ends `b"\n"`, byte-identical to `LedgerService.export_transactions_csv().encode("utf-8")`; `csv.reader` description `'Lunch, "with Sam"\nsecond line'` equals stored description; direct stdout-to-file redirect also no CR/byte-identical; `-o FILE` writes LF file, empty stdout, stderr line `Exported CSV to FILE`; invalid `--kind transfer` exits `2` |
| Old-code red check in a temp copy of repo with `ledgerly/cli.py` from `960cb5a` | new Gate F6 exit `1` (`F6 FAILED: AssertionError: stdout has CR bytes: b'id,...\r\n...'`); targeted `tests/test_cli.py::...raw_bytes...` exit `1` (`FAILED (failures=1)`); confirms the test/gate fails on the pre-fix behavior |
| Independent 390x844 Chrome CDP check (temp server/ledger/profile, scripted) | `innerWidth 390`, `docScrollWidth 390`, `bodyScrollWidth 390`, `noHorizontalOverflow true`, 3 rows; `#filter-export` text `Export CSV`, `type=button`, in `#filter-form`, visible/enabled, `316x44`, `withinViewport true`, `aria-describedby=export-hint`; hint visible; filters grid `316px` single column; `#transactions-error` `role=alert`; exit `0` |
| Hygiene after runs | `find . -name '__pycache__' -o -name '*.pyc'` empty; `git status --porcelain --untracked-files=all` empty before this file append |

### Per-finding re-verification

| ID | Status at `17f6308` | Evidence / assessment |
|---|---|---|
| F1 High (Windows CLI CSV stdout CRLF + description mutation) | **Resolved** | `ledgerly/cli.py:216-231` adds `_write_csv_stdout` writing UTF-8 bytes to `sys.stdout.buffer` with flush and text only for no-buffer strings. Independent raw-byte smoke shows no `\r`, ending `\n`, stored description with `\n`, byte-identical to service and redirected file. |
| F2 Medium (StringIO test/gate blind spot, docs overclaim) | **Resolved** | `tests/test_cli.py:213-239` adds real-subprocess raw-byte test; suite 60 OK. `verify_gates.py` F6 now runs subprocess bytes and asserts no `\r`/BOM/ends LF/equals service bytes; independent temp old-code run fails both gate and test, new code passes. README/ARCHITECTURE/SECTIONS/verification updated to raw-byte stdout and 60 tests; grep found no stale `59` counts in current docs/verification. |
| F3 Medium (U6 manual visual/mobile claim) | **Resolved (scripted verified; human manual explicitly parked)** | `verification.md:56` U6 now says `verified (scripted); manual parked` and `Manual: not performed (parked; no human operator)`; `mobile-390-2026-12-23.json` records before-overflow (632px) and after-fix (375px) scripted Chrome results; `web/styles.css` `.layout` adds `grid-template-columns: minmax(0, 1fr)`. Independent 390x844 Chrome check confirms no horizontal overflow and visible enabled button. No unperformed manual claim remains. |
| F4 Medium (kit exercise accounting) | **Resolved** | `evidence/kit-exercise-2026-12-23.md` maps all 17 bundled skills, all 10 commands, and both playbooks, with explicit `implement-spec` not used (single sequential worker on `main`, no integration branch), `writing-for-agents` not applicable, per-ticket `code-review` skipped/compensated, `/pipeline` read/applied, and step-copying/harness skips recorded with owners. This satisfies the kit exercise accounting requirement honestly; it does not claim unperformed exercises were run. |
| F5 Low (stale closure records) | **Resolved** | `master-plan.md` milestones/upcoming updated; `plan.md` status complete and boxes checked; `risks.md` statuses closed/mitigated plus R10/residual parked manual checks; `FEATURE_REQUEST.md` outcome says re-review pending and facts updated; `verification.md` fresh-review section/checklist records F1–F7 resolutions; `convergence.md` and `tickets.md` carry the remediation gap table. Pending-re-review markers were accurate at the remediation commit; after committing this appended re-review, the orchestrator should update those pending markers to record this review (closure action, not a remediation defect). |
| F6 Low (blank generated verify-ledgerly) | **Resolved** | `.agents/skills/verify-ledgerly/SKILL.md` now has concrete Launch/Doctor/Drive/Evidence/Cleanup commands, temp-data/ephemeral-port guidance, scripted-vs-manual split, `Manual: not performed (parked; no human operator)`, evidence pointers, and a filled feature-map/regression table; frontmatter and required sections remain valid. |
| F7 Low (ignored bytecode caches) | **Resolved** | No `__pycache__` or `.pyc` files exist after all re-review commands; `git status --porcelain --untracked-files=all` is clean (before appending this section); all commands used `PYTHONDONTWRITEBYTECODE=1`. |

### New findings from re-review

| ID | Severity | File:line | Issue | Fix |
|---|---|---|---|---|
| N1 | Low (non-blocking) | `docs/SECTIONS.md:95` | Test ownership still says `tests/test_cli.py` “calls `main()` with captured streams; no subprocess required,” but the file now contains the real-subprocess raw-byte regression test (`tests/test_cli.py:213-239`). The same historical design wording remains in `spec.md:57,59` and `tdd.md:5` (planning records; less critical). | Update `docs/SECTIONS.md` test-ownership line to mention captured-stream tests plus the real-subprocess raw-byte stdout test; optionally note the revision in `spec.md`/`tdd.md` or leave them as historical planning records. No code/test change required. |

### Re-review verdict

**`ready for kit closure`** — all prior blockers F1–F4 and low findings F5–F7 are resolved and independently verified at `17f63080cf5c95095d804899edc101161dc7ee25`; `scripts/check.py` (60 tests), full unittest, `node --check`, validator (31), skill evals (48/48, 7/7), and 10 feature gates pass; F1/F2 red-before-green was reproduced on old code in a temp copy; independent 390px Chrome check confirms the mobile layout fix. Only non-blocking documentation nit N1 remains (and expected post-review updates to the “re-review pending” markers after this review is committed); no open High/Medium blockers.
