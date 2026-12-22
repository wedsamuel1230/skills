# Risks (RAID-lite)

**Feature:** CSV export for transactions
**Date:** 2026-12-23

A risk with no detection plan is an incident with no warning.

## Risks

| ID | Risk | Likelihood | Impact | Mitigation | Detection | Owner | Status |
|---|---|---|---|---|---|---|---|
| R1 | Relaxing description validation accidentally permits other control characters | Med | Med | Allow only `\n`; normalize `\r\n`/`\r` to `\n`; reject all other characters with `ord < 32`; keep category and account-name validation unchanged | Model/service tests for `\x00`, `\t`, `\x1f`, CRLF/CR, and accepted `\n` | Build ticket 01 | closed (verified, including remediation rerun) |
| R2 | LF line endings conflict with RFC 4180's CRLF convention and a spreadsheet misreads rows | Med | Med | Follow the feature request's explicit `\n` requirement; use `csv.writer` quoting for embedded newlines; document the deliberate deviation | Round-trip tests with `csv.reader`; scripted raw-byte CLI/subprocess checks | Wed / Build ticket 01 | mitigated; manual spreadsheet open parked/not performed |
| R3 | CLI CSV stdout is polluted by confirmation or logging | Med | High | CSV stdout mode writes only the service CSV; file mode sends `Exported CSV to FILE` to stderr and leaves stdout empty | CLI tests assert stdout parses as CSV and stderr is empty in stdout mode; Gate F6 subprocess check | Build ticket 02 | closed (verified via subprocess) |
| R4 | CSV filters or ordering drift from `list_transactions` | Med | High | Delegate all filtering and sorting to `list_transactions`; no duplicate filter code | Parity tests across account, case-insensitive category, kind, and inclusive date ranges; Gate F2 | Build ticket 01 | closed (verified) |
| R5 | HTTP `Content-Disposition` header injection or wrong headers | Low | High | Fixed server-owned filename `ledgerly-transactions.csv`; no client input in headers; explicit `text/csv; charset=utf-8` and `Cache-Control: no-store` | Server tests assert exact headers and body; route test for unsupported methods; Gate F7 | Build ticket 03 | closed (verified) |
| R6 | Web export uses different filters than the visible table controls | Med | Med | Use one query-builder helper reading Visible Filters at click time; show a muted hint; document behavior | Scripted headless Chrome CDP check typing a category without Apply (Visible Filters) | Build ticket 04 | mitigated; scripted verified, human visual/mobile manual parked |
| R7 | Existing JSON export or CLI behavior regresses | Med | High | Keep `--format json` default and existing code path; add regression tests for CLI JSON and `export_snapshot()` | Existing plus new CLI/service tests; Gate F5; `python scripts/check.py` (60 tests) | Build tickets 01, 02 | closed (verified) |
| R8 | Browser download fails silently or duplicate clicks create extra requests | Low | Med | Disable button while preparing, re-enable in `finally`, revoke object URL, surface JSON error in the existing `role="alert"` area | Scripted headless Chrome CDP checks for success, disabled state, download, and induced error | Build ticket 04 | mitigated; scripted verified, human visual manual parked |
| R9 | Documentation drifts from behavior or test counts | Med | Low | README, ARCHITECTURE, SECTIONS, and FEATURE_REQUEST updated after implementation and after fresh review; Gate F9 checks key claims including 60 tests and raw-byte stdout | `python scripts/check.py`, Gate F9, `validate_memory_bank.py` | Build/Verify/remediation | closed (verified) |
| R10 | Windows text-mode stdout translates LF to CRLF and mutates description newlines (found by fresh review F1) | High | High | Write raw UTF-8 bytes to `sys.stdout.buffer` with flush (text fallback only for in-process StringIO); keep file mode UTF-8 LF | Real-subprocess raw-byte test (`tests/test_cli.py`) and Gate F6; red on old code, green after fix | Remediation / fresh review | mitigated (verified; residual fallback path covered by in-process tests) |

## Residual risks and parked manual checks

- **R2 residual:** LF endings are a deliberate deviation from RFC 4180 CRLF. Scripted `csv.reader` round-trips and raw-byte checks pass; opening the CSV in a spreadsheet was **`Manual: not performed (parked; no human operator)`**.
- **R6/R8 residual:** UI behavior is verified by scripted headless Chrome CDP (Visible Filters, download, disabled/error, 390px no-overflow). Human visual styling/mobile-width inspection is **`Manual: not performed (parked; no human operator)`**, owner Wed.
- **R10 residual:** real CLI output always uses `sys.stdout.buffer`; the text fallback applies only to in-process `StringIO` tests and is covered by existing in-process CSV tests. A platform whose `sys.stdout` lacks a binary buffer while redirecting to text could still translate newlines; no such supported surface is known.
- **Kit payload residual:** Ledgerly's `scripts/eval_skills.py` matches the fixed kit worktree copy for `verify-*` exclusion; kit repository closure/commit and the external kit rating remain owned by the kit owners and were not modified here. Ledgerly's fresh re-review at `17f6308` returned `ready for kit closure`; this does not claim the external kit rating.

## Assumptions

- Python 3.11+ is available and the project remains standard-library only.
- The existing `list_transactions` semantics are the authoritative filter/ordering contract.
- The local-markdown tracker under `.scratch/` is the configured issue tracker.
- Descriptions with line breaks arrive through the CLI or HTTP API; the web add form stays single-line.

## Issues

- No open incidents. Fresh-review findings F1–F7 were recorded in `review-fresh.md` and resolved; the fresh re-review at `17f63080cf5c95095d804899edc101161dc7ee25` returned `ready for kit closure`, and its one new Low docs nit N1 (`docs/SECTIONS.md` CLI test-ownership wording) was fixed in the closure commit. See `verification.md`, `convergence.md`, and `evidence/kit-exercise-2026-12-23.md`. External kit rating/closure remains pending with kit owners.

## Dependencies

- Ticket 01 (service + model) blocks tickets 02 and 03.
- Ticket 03 (HTTP endpoint) blocks ticket 04 (web UI).
- Tickets 02, 03, and 04 block ticket 05 (docs and cross-surface verification).
- No external services, packages, or network access are required.
