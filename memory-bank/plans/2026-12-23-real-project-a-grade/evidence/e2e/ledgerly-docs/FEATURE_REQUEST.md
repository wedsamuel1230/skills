# Feature Request: CSV export for transactions

**Status:** Implemented — 2026-12-23. The original requirements below are preserved; approved deviations and verification evidence are recorded at the end of this document.
**Requested:** 2026-12-18
**Area:** Service, CLI, HTTP API, Web UI, tests, documentation
**Priority:** Medium

## Summary

Users can export the whole ledger as JSON (`ledgerly export` / `export_snapshot`), but spreadsheet users need a filtered, human-friendly CSV of transactions. Add CSV export as one shared service operation and expose it through the CLI, the HTTP API, and a button in the web UI. CSV must be consistent across all three surfaces and must honor the same filters as the transaction list.

When this request was filed (2026-12-18), the baseline repository contained no CSV code, no CSV endpoint, no CSV button, and no `csv` imports. This document was the starting point for the discovery-and-implementation pass.

## Motivation

- Users want to open expenses in spreadsheet software for sorting, pivot tables, or sharing with an accountant.
- JSON snapshots are complete but unsuitable for quick spreadsheet workflows.
- Building the feature in one service function avoids three subtly different CSV implementations in the CLI, API, and browser.

## User stories

1. As a CLI user, I can export my food expenses for December 2026 to a CSV file so I can review them in a spreadsheet.
2. As an API consumer, I can request a CSV download for a filtered transaction set with the correct content type and filename.
3. As a web UI user, I can click **Export CSV** and receive a CSV that respects the category and kind filters currently applied to the table.
4. As a user with commas, quotes, or line breaks in a description, I get a valid CSV that spreadsheet software opens without breaking columns.

## Functional requirements

### 1. Service layer (`ledgerly/service.py`)

Add a service method, for example:

```python
def export_transactions_csv(
    self,
    *,
    account_id: str | None = None,
    category: str | None = None,
    kind: str | None = None,
    start_date: str | date | None = None,
    end_date: str | date | None = None,
) -> str:
    ...
```

Requirements:

- Reuse the existing filtering rules and ordering of `list_transactions` (newest first by `(date, id)`). Filters invalid for `list_transactions` must fail the same way.
- Use the standard-library `csv` module; no new dependencies.
- Emit exactly this header row, in this order:

  ```text
  id,date,account_id,kind,category,description,amount
  ```

- Each row contains: transaction id, ISO date (`YYYY-MM-DD`), account id, kind (`income` or `expense`), category, description, and the **major-unit decimal string** with two decimal places and no currency symbol (for example `1250` cents becomes `12.50`, `1000` cents becomes `10.00`). Do not emit cents in the CSV.
- Use `\n` line endings and UTF-8 text without a BOM. The returned string ends with a newline, including when there are zero matching transactions (header only).
- Properly quote fields containing commas, double quotes, or line breaks via the `csv` module. Text is preserved as stored; do not mutate descriptions.
- Do not include budgets, opening balances, summaries, or JSON metadata.
- Do not change the existing `export_snapshot()` behavior or the default JSON export.

### 2. CLI (`ledgerly/cli.py`)

Extend the existing `export` command while preserving its current default behavior:

- `ledgerly export` and `ledgerly export -o FILE` continue to emit JSON, unchanged.
- Add `--format {json,csv}` defaulting to `json`.
- CSV mode supports the list filters: `--account`, `--category`, `--kind`, `--from`, `--to`.
- CSV mode writes to stdout when `-o/--output` is omitted and to the given file when provided. File writes use UTF-8 with `\n` newlines. The human confirmation on file output must go to stderr or be avoided when CSV is written to stdout; stdout must remain pure CSV in stdout mode. (Exact confirmation wording is an implementation choice; document it.)
- Invalid filter values (bad date, bad kind, inverted date range) return exit code `2` with an `error:` message on stderr, matching existing validation behavior.
- Test JSON mode for regressions.

Suggested invocations:

```bash
python -m ledgerly export --format csv -o december.csv --from 2026-12-01 --to 2026-12-31
python -m ledgerly export --format csv --category Food --kind expense > food.csv
```

### 3. HTTP API (`ledgerly/server.py`)

Add an endpoint:

```text
GET /api/transactions/export.csv
```

Requirements:

- Supports the same query parameters as `GET /api/transactions`: `account_id`, `category`, `kind`, `start`, `end`.
- Returns `200` with `Content-Type: text/csv; charset=utf-8` and a `Content-Disposition` attachment filename such as `ledgerly-transactions.csv`.
- Response is UTF-8 CSV text using the service formatter, with no JSON wrapper and no BOM.
- Invalid filters return `400` with the existing JSON error shape `{ "error": "..." }`; storage errors return `500` under the existing mapping.
- Unknown method on this path follows existing method handling (`405` for unsupported methods such as `POST`/`PUT` or a clear JSON error).
- Keep `GET /api/transactions` unchanged.
- Ensure the endpoint is routed before any catch-all static behavior and that no cache headers leak sensitive data inadvertently; `Cache-Control: no-store` is appropriate.

### 4. Web UI (`web/`)

- Add an **Export CSV** control in the Transactions section near the filters.
- The button requests `/api/transactions/export.csv` with the category and kind filters currently applied to the table (even if the user changed inputs without pressing Apply, the export should reflect the inputs currently visible in the filter form, or the UI should clearly keep them in sync; pick one and document it).
- Trigger a browser download of the returned CSV (for example via `Blob` + temporary object URL, or a direct navigation to the URL with query parameters). Do not lose the current filters or reload the page into raw CSV.
- Show an accessible error message in the existing transactions error area if the request fails.
- Disable the button while a download is being prepared to prevent duplicate clicks.
- Styling should fit the existing visual system; no external libraries.

### 5. Tests (`tests/`)

Add behavioral tests in every affected layer. At minimum:

**Service**

- Header and row order/format for multiple transactions (including amounts below and above one dollar, e.g. `0.05` → `0.05` and `1234.50`).
- Filters match `list_transactions` results (category case-insensitivity, kind, date range, account).
- Empty result returns only the header row plus newline.
- Quoting: a description containing a comma, a double quote, and a newline round-trips when parsed back with `csv.reader`.
- Invalid filters raise `ValidationError`.
- JSON snapshot export behavior is unchanged.

**CLI**

- `export --format csv` to stdout writes parseable CSV and no extra stdout noise.
- `export --format csv -o FILE` writes UTF-8 LF CSV and supports filters.
- Default `export` and `--format json` remain valid JSON with the same snapshot.
- Invalid filter exit code `2`.

**HTTP**

- `GET /api/transactions/export.csv` returns `200`, correct `Content-Type` and `Content-Disposition`, parseable CSV body, and respects query filters.
- Empty result still returns header row.
- Invalid query returns `400` JSON.
- Existing transaction endpoints and static tests still pass.

**UI**

- If browser/manual checks are the only option, document the manual steps. Otherwise add lightweight DOM or Playwright coverage if the project later adopts that tooling; do not add a dependency solely for this feature without explicit approval.

### 6. Documentation

Update at least:

- `README.md`: CLI export options and example, API endpoint table, web UI section, test count if it changes.
- `docs/ARCHITECTURE.md`: CSV data flow, formatter ownership, content type rules.
- `docs/SECTIONS.md`: ownership and test counts; add CSV to the "common change recipes" documentation if needed.
- This file: change status only after implementation is complete; preserve the original requirements or record approved deviations.

## Non-goals

- Excel `.xlsx`, PDF, or OFX/QIF formats.
- Scheduled or email exports.
- Downloading account opening balances, budgets, or summary-only CSV files.
- Changing the on-disk ledger schema.
- Adding third-party dependencies.
- CSV **import**.
- Authentication or multi-user access controls.

## Acceptance criteria

1. `python scripts/check.py` passes with the new tests; no `__pycache__` committed.
2. `python -m ledgerly export --format csv --from 2026-12-01 --to 2026-12-31` emits pure CSV with the exact header, two-decimal major-unit amounts, and correctly quoted fields.
3. `python -m ledgerly export` (no format flag) still emits the same JSON snapshot as before.
4. `GET /api/transactions/export.csv?kind=expense&category=food` returns `text/csv; charset=utf-8` with an attachment filename and filtered rows.
5. The web UI button downloads a CSV matching the on-screen category/kind filters and surfaces errors accessibly.
6. New tests cover formatting, quoting, filtering, empty results, CLI streams, and HTTP headers; the full suite remains green.
7. Docs list the new behavior and no unsupported claims.

## Design questions to resolve during discovery

- Should the CLI confirmation message for `-o FILE` be suppressed in CSV mode or allowed on stderr, and what exact wording should tests assert?
- Should the web export button use filters currently typed in the form or only the last applied filters? Pick the least surprising behavior and note it in the UI or docs.
- Should `Content-Disposition` include a client-supplied suffix? For the baseline, a fixed filename avoids header-injection concerns; confirm no requirement exists for dynamic names.
- Should future filters (for example amount range) be added to the shared list-filter surface before implementing CSV, or kept out of scope for this request?

## Baseline notes (at request time, 2026-12-18)

- Test count then: 39, all passing. Current count after implementation and review remediation: 60, all passing.
- Existing export surface: `LedgerService.export_snapshot()`, CLI `export [-o FILE]`, JSON file snapshot only.
- Existing transaction filters: `account_id`, `category`, `kind`, `start`, `end` (service), mapped to query params `account_id`, `category`, `kind`, `start`, `end` (HTTP).
- Web UI currently filters the table by category and kind and has no download controls.

## Implementation outcome (2026-12-23)

**Status:** Implemented and verified locally across the service, CLI, HTTP API, web UI, tests, and docs. Build tickets 01–05, Verify/Converge/Learn, and a fresh-context review were completed; the review's F1–F7 findings (notably Windows CLI CSV stdout newline translation and missing raw-byte regression coverage) were fixed and re-verified. A follow-up fresh-context re-review at exact SHA `17f63080cf5c95095d804899edc101161dc7ee25` returned `ready for kit closure` with all F1–F7 resolved; its one Low docs nit N1 was fixed in the closure commit. External kit rating/closure remains pending with kit owners and is not claimed here. Human manual visual/mobile and spreadsheet-open checks remain parked/not performed.

Implemented surfaces:

- Service: `LedgerService.export_transactions_csv(...) -> str` reuses `list_transactions` for Filter Parity and renders the fixed CSV contract; `export_snapshot()` and default JSON export are unchanged.
- CLI: `export --format {json,csv}` (default `json`) with `--account`, `--category`, `--kind`, `--from`, `--to`; CSV stdout writes raw UTF-8 LF bytes on every platform.
- HTTP: `GET /api/transactions/export.csv` with the same query filters, CSV headers, and existing error/method mappings.
- Web UI: **Export CSV** button in the Transactions filter form using Visible Filters, `Blob` download, disabled state, and accessible error reporting.
- Tests: 60 `unittest` tests total (12 models, 6 storage, 17 service, 14 CLI, 11 server), including a real-subprocess raw-byte CLI stdout regression test, plus scripted headless Chrome verification of the UI flow and 390px mobile-width layout; no new dependencies.

Current documented test count: 60. Implementation evidence lives in `memory-bank/plans/2026-12-23-csv-export/evidence/build-2026-12-23.md`; fresh review findings and remediation are in `review-fresh.md` and `evidence/build-2026-12-23.md`/`evidence/verify-2026-12-23.md`.

## Approved deviations and clarifications

1. **Fixed HTTP filename.** `Content-Disposition` always uses `attachment; filename="ledgerly-transactions.csv"`; no client-supplied suffix (design question in the original request).
2. **CLI CSV file confirmation.** CSV `-o FILE` writes UTF-8 with `\n` newlines, leaves stdout empty, and prints exactly `Exported CSV to FILE` to stderr. CSV stdout mode prints no confirmation. JSON file mode keeps `Exported ledger to FILE` on stdout.
3. **Web filter source — Visible Filters.** The **Export CSV** button exports the category (trimmed) and kind currently shown in the filter form at click time, even if Apply was not pressed; the UI hint documents this and exporting preserves page state.
4. **Description newlines.** Descriptions accept `\n` with `\r\n` and lone `\r` normalized to `\n` so descriptions with line breaks round-trip through CSV; all other characters with `ord(char) < 32` remain rejected and categories/account names keep the full control-character ban (ADR-0001, no schema version bump).
5. **Extra filters remain out of scope.** No amount-range or text-search filters were added; CSV uses the existing list filter surface.
6. **UI verification without a project dependency.** No browser-automation package was added. The UI was verified with scripted temporary real headless Chrome via CDP (download/Visible Filters/error flow plus a 390px mobile-width no-overflow check) and a non-browser DOM harness for fallback/error paths. Human manual visual/mobile inspection was not performed and is parked (`Manual: not performed`); the repository records browser steps in `docs/SECTIONS.md`.

All original requirements, non-goals, and acceptance criteria above remain the reference for verification and the follow-up fresh-context re-review.
