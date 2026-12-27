# CSV export for transactions: Implementation Plan

**Goal:** Add one shared filtered CSV export to the service and expose it consistently through the CLI, HTTP API, and web UI without changing the default JSON export.

**Architecture:** `LedgerService.export_transactions_csv` reuses `list_transactions` for filter parity, ordering, and validation, then renders the fixed CSV contract with the standard-library `csv` module. CLI, HTTP, and web are thin adapters; descriptions gain narrow newline support so the CSV newline round-trip requirement holds. See ADR-0001 and ADR-0002.

**Spec:** `spec.md`
**Status:** Complete (2026-12-23). Tickets 01–05 implemented; Verify/Converge/Learn completed; fresh-context review at `960cb5a` (F1–F7) remediated, fresh re-review at `17f6308` completed with verdict `ready for kit closure`, N1 fixed at `49435a0`, final closure record at `43c208c`. Human manual visual/mobile inspection remains parked/not performed (see `verification.md` U6). External kit rating/release is handled by the kit owners and is not claimed here.

## Global Constraints

- Python 3.11+ standard library only; no new runtime or test dependencies.
- Exact header `id,date,account_id,kind,category,description,amount`; `\n` line endings; UTF-8 without BOM; trailing newline always.
- Unsigned two-decimal major-unit amounts; no currency symbol or grouping.
- `export_snapshot()` and default JSON export output must not change.
- No on-disk schema version change; existing ledgers remain valid.
- Fixed HTTP filename `ledgerly-transactions.csv`; no client input in headers.
- Existing 39 tests remain green; new tests are behavioral and use temporary paths and ephemeral ports.
- No `__pycache__` committed; no push.

## Task 1: Description line breaks and shared CSV service formatter

**Files:** `ledgerly/models.py`, `ledgerly/service.py`, `tests/test_models.py`, `tests/test_service.py`.

**Interfaces:** `Transaction` description validation accepts `\n` and normalizes CRLF/CR to LF while rejecting other control characters; categories and account names unchanged. `LedgerService.export_transactions_csv(*, account_id=None, category=None, kind=None, start_date=None, end_date=None) -> str` reuses `list_transactions` and returns the exact CSV string.

- [x] Write failing tests for newline acceptance/normalization/rejection, CSV header/rows/amounts/ordering/empty/quoting/filter parity/invalid filters, and `export_snapshot()` isolation.
- [x] Run `python -m unittest tests/test_models.py tests/test_service.py -v` and confirm the expected failures.
- [x] Implement the narrow validation change and the service formatter using `io.StringIO(newline="")` and `csv.writer(..., lineterminator="\n")`.
- [x] Run the same narrow command and confirm it passes.
- [x] Commit.

## Task 2: CLI CSV export

**Files:** `ledgerly/cli.py`, `tests/test_cli.py`.

**Interfaces:** `export` accepts `--format {json,csv}` default `json`, filters `--account`, `--category`, `--kind`, `--from`, `--to`; CSV stdout is pure CSV; CSV `-o FILE` writes UTF-8 LF and prints `Exported CSV to FILE` to stderr; invalid filters return exit `2` with `error:` on stderr.

- [x] Write failing CLI tests for CSV stdout purity, file mode and stderr confirmation, filters, empty result, invalid filters, and JSON regressions.
- [x] Run `python -m unittest tests/test_cli.py -v` and confirm the expected failures.
- [x] Implement the format switch and CSV delivery without changing JSON mode.
- [x] Run the same narrow command and confirm it passes.
- [x] Commit.

## Task 3: HTTP CSV endpoint

**Files:** `ledgerly/server.py`, `tests/test_server.py`.

**Interfaces:** `GET /api/transactions/export.csv` maps `account_id`, `category`, `kind`, `start`, `end` to the service formatter; returns `200` with `Content-Type: text/csv; charset=utf-8`, `Content-Disposition: attachment; filename="ledgerly-transactions.csv"`, `Cache-Control: no-store`, and UTF-8 body; invalid filters `400` JSON; storage `500`; method behavior follows existing handling.

- [x] Write failing server tests for headers, body, filters, empty result, invalid query, storage error, methods, and route/static non-interference.
- [x] Run `python -m unittest tests/test_server.py -v` and confirm the expected failures.
- [x] Add the route and CSV response helper under `/api/` handling.
- [x] Run the same narrow command and confirm it passes.
- [x] Commit.

## Task 4: Web UI Export CSV

**Files:** `web/index.html`, `web/app.js`, `web/styles.css`.

**Interfaces:** Transactions filter area gains a `type="button"` **Export CSV** control and visible-filter hint; click fetches `/api/transactions/export.csv` with Visible Filters, downloads via `Blob` and temporary object URL, disables while preparing, and reports failures in `#transactions-error`.

- [x] Record the failing check (no control or download; source grep before edit) with the server running.
- [x] Implement the control, shared query builder, download flow, disabled state, error handling, and hint styling.
- [x] Run `node --check web/app.js` if Node is available and repeat browser steps via scripted headless Chrome CDP (human manual inspection parked/not performed).
- [x] Commit.

## Task 5: Documentation and cross-surface verification

**Files:** `README.md`, `docs/ARCHITECTURE.md`, `docs/SECTIONS.md`, `docs/FEATURE_REQUEST.md`.

**Interfaces:** Documentation matches the implemented CLI flags, HTTP endpoint/headers, UI behavior, description invariant, and test counts; FEATURE_REQUEST status changes only after implementation.

- [x] Compare docs against implemented behavior and list mismatches; run `python scripts/check.py`.
- [x] Update all four documents and record approved deviations in FEATURE_REQUEST.
- [x] Run `python scripts/check.py`, `python scripts/validate_memory_bank.py .`, and scripted UI checks (human manual inspection parked/not performed); confirm no `__pycache__` tracked.
- [x] Commit.

## Self-review

- Spec coverage: every functional requirement, acceptance criterion, and design question maps to Tasks 1-5 and tickets 01-05.
- Types and names match across tasks: one `export_transactions_csv` interface, one fixed filename, one header, one amount format, one confirmation wording.
- The plan is shorter than the code it describes and keeps each ticket within one fresh context.
- UI verification in Tasks 4–5 was performed with a temporary scripted headless Chrome CDP harness (download/Visible Filters/error plus 390px layout); human manual visual/mobile inspection was not performed and is parked.

## Closure status correction (2026-12-23)

The earlier "follow-up fresh-context re-review is pending" status was stale. Fresh-context review completed at `960cb5a` (`review-fresh.md` F1–F7); fresh re-review completed at `17f6308` (`review-fresh.md` appended re-review, verdict `ready for kit closure`); the re-review's Low docs nit N1 was fixed at `49435a0`; final Ledgerly closure record is `43c208c`. External kit rating/release is handled by the kit owners and is not claimed here.
