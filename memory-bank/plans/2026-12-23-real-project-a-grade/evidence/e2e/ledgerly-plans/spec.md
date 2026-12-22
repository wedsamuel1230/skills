# Spec: CSV export for transactions

**Date:** 2026-12-23
**Status:** ready-for-agent
**Owner:** Wed (repository owner)

## Problem Statement

Ledgerly users can export the whole ledger only as JSON. Spreadsheet users who want to sort, pivot, or share a filtered transaction list must convert the JSON themselves. The web UI shows a filtered transaction table but offers no download, the CLI has no CSV mode, and the HTTP API has no CSV endpoint. Without one shared contract, adding CSV in three places would risk different quoting, amounts, ordering, and filter behavior.

## Solution

Add one shared **CSV Export** operation to the service that renders a **Transaction Snapshot** as UTF-8 CSV with a fixed header, ISO dates, unsigned two-decimal **Major-Unit Decimal String** amounts, standard-library quoting, `\n` line endings, no BOM, and a trailing newline. Expose it through:

- CLI `ledgerly export --format csv` with the existing transaction list filters, writing pure CSV to stdout or to a file.
- HTTP `GET /api/transactions/export.csv` with the same query filters and attachment headers.
- A web UI **Export CSV** button in the Transactions section that downloads a CSV for the **Visible Filters** and surfaces errors accessibly.

Descriptions gain support for `\n` (with CRLF/CR normalized to LF) so line breaks round-trip through CSV; all other control characters remain rejected. The default JSON export and `export_snapshot()` behavior are unchanged.

## User Stories

1. As a CLI user, I want `ledgerly export --format csv --from 2026-12-01 --to 2026-12-31` to write pure CSV to stdout, so that I can redirect it to a spreadsheet file without log noise.
2. As a CLI user, I want `ledgerly export --format csv -o december.csv --category Food --kind expense` to write UTF-8 LF CSV to a file, so that I can open my food expenses in a spreadsheet.
3. As a CLI user, I want `ledgerly export` and `ledgerly export --format json` to keep emitting the same JSON snapshot, so that existing scripts do not break.
4. As a CLI user, I want invalid filter values (bad date, bad kind, inverted date range) to exit with code `2` and an `error:` message on stderr, so that automation can detect bad input.
5. As an API consumer, I want `GET /api/transactions/export.csv?kind=expense&category=food` to return `200` with `Content-Type: text/csv; charset=utf-8`, an attachment filename, and filtered CSV rows, so that I can download the export programmatically.
6. As an API consumer, I want invalid query filters to return `400` with the existing JSON error shape, and storage errors to return `500`, so that error handling matches the rest of the API.
7. As an API consumer, I want an empty filtered result to still return the header row and newline, so that parsers can rely on a stable shape.
8. As a web UI user, I want an **Export CSV** control near the transaction filters, so that I can download the table without leaving the page.
9. As a web UI user, I want the download to reflect the category and kind filters currently visible in the filter form, even if I typed a category without pressing Apply, so that the export matches what I see.
10. As a web UI user, I want the download to preserve my filters and page state, so that exporting does not reset or navigate the page.
11. As a web UI user, I want the button disabled while the download is being prepared, so that I do not trigger duplicate requests.
12. As a web UI user, I want failures to appear as an accessible error message in the Transactions error area, so that I know why no CSV downloaded.
13. As a user with commas, double quotes, or line breaks in a description, I want the CSV to quote fields correctly so that spreadsheet software opens it without breaking columns.
14. As a user with line breaks in a description, I want those line breaks stored and exported unchanged (with CRLF/CR normalized to LF), so that the exported text matches what was stored.
15. As a user, I want the exported rows ordered newest first by `(date, id)` and filtered by account, category (case-insensitive), kind, and inclusive dates exactly like the transaction list, so that the export and table agree.
16. As a user, I want the export to contain only transactions and the fixed header, without budgets, opening balances, summaries, or JSON metadata, so that the file is spreadsheet-friendly.
17. As a user, I want amounts in the CSV as unsigned major-unit decimals with two places and no currency symbol, so that spreadsheets recognize them as numbers.
18. As a maintainer, I want one service formatter shared by all surfaces, so that a quoting or ordering fix lands once.
19. As a maintainer, I want behavioral tests at the service, CLI, and HTTP seams plus documented manual UI checks, so that regressions are caught without adding dependencies.
20. As a maintainer, I want docs and test counts updated, so that the repository describes the implemented behavior accurately.

## Implementation Decisions

- **Shared seam (ADR-0002):** `LedgerService.export_transactions_csv(*, account_id=None, category=None, kind=None, start_date=None, end_date=None) -> str`. It calls `list_transactions` with the same filters so validation, case-insensitive category matching, inclusive date bounds, newest-first `(date, id)` ordering, and one-load snapshot semantics have **Filter Parity**. Formatting then happens outside the lock on immutable `Transaction` values.
- **CSV contract:** header exactly `id,date,account_id,kind,category,description,amount`. Rows emit `id`, `date.isoformat()`, `account_id`, `kind`, `category`, stored `description`, and an unsigned major-unit decimal string with two fraction digits (`amount_cents // 100` and `amount_cents % 100` formatted with two digits), no currency symbol or grouping. Use `io.StringIO(newline="")` with `csv.writer(buffer, lineterminator="\n", quoting=csv.QUOTE_MINIMAL)` and write the header row followed by data rows. Return `buffer.getvalue()`, which ends with `\n` even when there are zero rows. No BOM, no JSON wrapper, no budgets/opening balances/summaries/metadata. `export_snapshot()` and default JSON export are unchanged. No new dependencies.
- **Description validation (ADR-0001):** descriptions accept `\n`; `\r\n` and lone `\r` normalize to `\n`; all other characters with `ord(char) < 32` remain rejected; trimming and the 160-character limit remain. Categories and account names keep the existing control-character ban. `Transaction.from_dict` uses the same constructor path, so persisted data gets the same rules. No `STATE_VERSION` bump.
- **CLI:** extend `export` with `--format {json,csv}` default `json` and filters `--account`, `--category`, `--kind`, `--from`, `--to`. JSON mode (default) keeps current stdout/file behavior and wording `Exported ledger to PATH`. CSV stdout mode writes only the CSV string to stdout with no confirmation. CSV file mode writes UTF-8 with `newline="\n"`, leaves stdout empty, and prints exactly `Exported CSV to PATH` to stderr. Export `--kind` is validated by the service rather than argparse `choices`, so an invalid kind returns exit code `2` with `error:` on stderr through `main`. Invalid dates and inverted ranges follow the same path. Storage/IO errors keep exit code `1`.
- **HTTP:** add exact route `GET /api/transactions/export.csv` under `/api/` (before static handling) with query params `account_id`, `category`, `kind`, `start`, `end`. Return `200` with `Content-Type: text/csv; charset=utf-8`, `Content-Disposition: attachment; filename="ledgerly-transactions.csv"`, `Cache-Control: no-store`, and byte-accurate `Content-Length`. Body is the service string encoded as UTF-8. Invalid filters raise `ValidationError` and return `400` `{ "error": "..." }`; storage errors return `500` under the existing mapping. Unknown methods follow existing handling: `POST`/`PUT` on the path return the unknown-route `404` JSON error, and `DELETE`/`PATCH` return `405` with `Allow: GET, POST, PUT`. `GET /api/transactions` is unchanged.
- **Web UI:** add a `type="button"` **Export CSV** control in the Transactions filter form near Apply/Clear, with a short muted hint that it uses the category and kind shown above. On click, read the **Visible Filters** (trimmed category input and kind select) using the same query-building helper as `loadTransactions`, request `/api/transactions/export.csv` with `Accept: text/csv`, and download the response as `ledgerly-transactions.csv` using `Blob` and a temporary object URL that is revoked. Do not navigate the page or clear filters. Disable the button while preparing and re-enable it in `finally`. On failure, parse JSON `{ "error": "..." }` when available and show the message in the existing Transactions error area (`role="alert"`), falling back to a generic message. No external libraries; use existing button and muted styles.
- **Docs:** update `README.md` (CLI export options and example, API endpoint table, web UI section, test count), `docs/ARCHITECTURE.md` (CSV data flow, formatter ownership, content type/headers, description newline invariant), `docs/SECTIONS.md` (ownership, endpoint table, test counts, recipe), and `docs/FEATURE_REQUEST.md` (status only after implementation; preserve original requirements and record approved deviations: fixed filename, stderr confirmation wording, Visible Filters, newline allowance).
- **Tracker:** canonical detailed spec lives in `memory-bank/plans/2026-12-23-csv-export/spec.md`; `.scratch/csv-export/spec.md` is a published mirror. Tickets are published under `.scratch/csv-export/issues/` in dependency order with `Status: ready-for-agent` and `Blocked by:` edges.

## Testing Decisions

- **Highest seams:** test the shared behavior at `LedgerService.export_transactions_csv` (one seam for formatting, quoting, filtering, ordering, and empty results); test CLI behavior through `main()` with redirected stdout/stderr and temporary data files; test HTTP behavior against a real `ThreadingHTTPServer` on port `0`; verify the UI through documented manual browser steps because the baseline has no browser automation and adding a dependency is out of scope.
- **Behavioral tests only:** parse CSV output back with `csv.reader(io.StringIO(text, newline=""))` and compare rows/fields; assert headers, status codes, exit codes, and stream contents. Do not assert private helper names or call counts.
- **Prior art:** `tests/test_service.py` (temp store, filter/validation assertions), `tests/test_cli.py` (captured streams and exit codes), `tests/test_server.py` (real HTTP requests, ephemeral port, header assertions), `tests/test_models.py` (constructor validation and normalization).
- **Required service coverage:** exact header and row order; amounts below and above one dollar (`0.05`, `1234.50`); filter parity for account, case-insensitive category, kind, and inclusive dates; empty result header-only; description with comma, double quote, and newline round-trips; invalid filters raise `ValidationError`; `export_snapshot()` unchanged; newline acceptance, CRLF/CR normalization, and continued rejection of other control characters.
- **Required CLI coverage:** CSV stdout is parseable with no extra stdout/stderr; CSV `-o FILE` writes UTF-8 LF and supports filters with the exact stderr confirmation; default `export` and `--format json` remain valid JSON with the same snapshot; invalid filters exit `2`; empty result writes header only.
- **Required HTTP coverage:** `200`, `Content-Type`, `Content-Disposition`, `Cache-Control: no-store`, parseable CSV body, query filters, empty result header, invalid query `400` JSON, storage error `500`, method behavior, and existing endpoints/static tests unchanged.
- **UI coverage:** manual browser verification steps are documented; no browser test dependency is added.

## Out of Scope

- Excel `.xlsx`, PDF, OFX, or QIF formats; CSV import.
- Scheduled or email exports.
- Downloading budgets, opening balances, summaries, or metadata-only CSV files.
- Changing the on-disk ledger schema or version.
- Adding third-party dependencies or browser-automation tooling.
- Authentication or multi-user access controls.
- Amount-range, text-search, or other new filters beyond `account_id`, `category`, `kind`, `start`, `end`.
- Dynamic `Content-Disposition` filenames or client-supplied filename suffixes.
- Changing the web add-transaction form to a multi-line description input.
- Changing `export_snapshot()` or the default JSON export output.

## Further Notes

- Discovery: `memory-bank/plans/2026-12-23-csv-export/discovery.md`
- Research: `memory-bank/plans/2026-12-23-csv-export/research/python-csv-format-2026-12-23.md`, `research/http-csv-delivery-2026-12-23.md`
- Decisions: `docs/adr/0001-descriptions-allow-line-breaks.md`, `docs/adr/0002-csv-export-shared-service-formatter.md`
- Vocabulary: `GLOSSARY.md`
- Tickets: `memory-bank/plans/2026-12-23-csv-export/tickets.md` and `.scratch/csv-export/issues/`

### Traceability to `docs/FEATURE_REQUEST.md`

| Request requirement | Spec location | Ticket |
|---|---|---|
| FR 1 Service method, filters, ordering, header, amounts, line endings, quoting, no extra data, JSON unchanged | Implementation Decisions: Shared seam, CSV contract; Testing Decisions | 01 |
| FR 2 CLI format flag, filters, stdout/file behavior, confirmation, invalid filter exit `2`, JSON regression | Implementation Decisions: CLI | 02 |
| FR 3 HTTP endpoint, query params, headers, error mapping, method handling, cache control | Implementation Decisions: HTTP | 03 |
| FR 4 Web UI button, filter source, download, accessible error, disabled state, styling | Implementation Decisions: Web UI | 04 |
| FR 5 Tests in service, CLI, HTTP, UI | Testing Decisions | 01, 02, 03, 04, 05 |
| FR 6 Documentation updates | Implementation Decisions: Docs | 05 |
| Acceptance criteria 1-7 | Testing Decisions, tickets 01-05 acceptance checks | 01, 02, 03, 04, 05 |
| Design questions (CLI confirmation, UI filter source, fixed filename, extra filters) | Implementation Decisions; discovery Decision log | 02, 03, 04; spec Out of Scope |
| Description newline requirement vs baseline validation | ADR-0001; Implementation Decisions: Description validation | 01, 05 |
