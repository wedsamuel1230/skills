# Discovery

**Feature:** CSV export for transactions
**Date:** 2026-12-23
**Owner:** Wed (repository owner); executed autonomously in a fresh-context worker for this run

## Problem

Ledgerly can export the whole ledger only as JSON through `LedgerService.export_snapshot()`, CLI `export [-o FILE]`, and the JSON snapshot file. Spreadsheet users cannot open a filtered, human-readable transaction table in Excel, LibreOffice, or Google Sheets without writing their own conversion. The seeded request `docs/FEATURE_REQUEST.md` asks for a filtered CSV export that is byte-for-byte consistent across the CLI, HTTP API, and web UI and that honors the same filters and ordering as the transaction list.

Evidence: the baseline has no `csv` import, no CSV endpoint, no CSV button, and no CSV tests (`ledgerly/`, `web/`, `tests/` inspected 2026-12-23). `python scripts/check.py` runs 39 tests, all passing.

## Users

- **CLI user:** exports filtered expenses (for example December 2026 food) to a CSV file or stdout for a spreadsheet.
- **API consumer:** downloads a filtered CSV with the correct content type and attachment filename.
- **Web UI user:** clicks **Export CSV** and receives a CSV matching the category and kind filters visible in the Transactions filter form, without losing page state.
- **User with punctuation in descriptions:** has commas, double quotes, or line breaks in a description and still gets a valid CSV that parses back without broken columns.
- **Accountant or spreadsheet workflow:** sorts, pivots, and shares the exported rows without JSON metadata, budgets, opening balances, or currency symbols.

## Constraints

- Python 3.11+ and the standard library only; no new runtime or test dependencies.
- Existing `export_snapshot()` behavior and the default JSON export must not change.
- No on-disk ledger schema change or version bump.
- Filter validation, case-insensitive category matching, inclusive date bounds, ordering by `(date, id)` newest first, and error types must match `list_transactions`.
- CSV contract from `docs/FEATURE_REQUEST.md`: exact header `id,date,account_id,kind,category,description,amount`; ISO dates; `kind`; unsigned two-decimal major-unit amounts; `\n` line endings; UTF-8 without BOM; trailing newline even for zero rows; standard-library `csv` quoting; descriptions preserved as stored.
- CLI default stays JSON; stdout must remain pure CSV in CSV stdout mode; invalid filters return exit code `2` with `error:` on stderr.
- HTTP response is `text/csv; charset=utf-8` with an attachment filename; invalid filters return `400` JSON; storage errors return `500`; no sensitive cache headers.
- Web UI stays dependency-free, accessible, and visually consistent with the existing design.
- Do not push; commits are local only.
- Local-markdown issue tracker lives in `.scratch/<feature-slug>/` per `docs/agents/issue-tracker.md`.

## Current state

- **Domain (`ledgerly/models.py`):** `Transaction` validates description, category, kind, amount, date, and ids. `_clean_text` trims text, enforces max length, and rejects every character with `ord(char) < 32`, which currently rejects `\n` and `\r`. `MAX_DESCRIPTION_LENGTH` is 160. `format_money` emits `$` and grouping separators, so it cannot be used for CSV amounts.
- **Persistence (`ledgerly/storage.py`):** JSON load/save validates through `Transaction.from_dict`, which calls the same constructor validation. JSON encoding already preserves newlines if they are allowed. Atomic writes use `newline="\n"`.
- **Service (`ledgerly/service.py`):** `list_transactions(account_id, category, kind, start_date, end_date)` validates kind, normalizes category case-insensitively, parses dates, rejects inverted ranges, reads the store once under `RLock`, filters, and sorts `(date, id)` descending. `export_snapshot()` returns a validated copy of the full ledger document. There is no CSV method.
- **CLI (`ledgerly/cli.py`):** `export [-o/--output PATH]` always writes JSON (`json.dumps(..., indent=2, sort_keys=True, ensure_ascii=False) + "\n"`). File mode writes UTF-8 with `newline="\n"` and prints `Exported ledger to {path}` to stdout. `main` maps `ValidationError`/`NotFoundError` to exit `2` with `error:` on stderr and `StorageError`/`OSError` to exit `1`. `list --kind` uses argparse `choices`; `add --kind` also uses `choices`.
- **HTTP (`ledgerly/server.py`):** `GET /api/transactions` maps query params `account_id`, `category`, `kind`, `start`, `end` to `list_transactions`. `_send_json` sets `Content-Type: application/json; charset=utf-8`, `Content-Length`, and `Cache-Control: no-store`. `_run` maps `ValidationError` to `400`, `NotFoundError` to `404`, `StorageError` to `500`, `DELETE`/`PATCH` to `405` with `Allow: GET, POST, PUT`, and unknown `POST`/`PUT` routes to `404` JSON. Non-API GETs serve static files from `web/`. No CSV route exists.
- **Web (`web/index.html`, `web/app.js`, `web/styles.css`):** Transactions section has a filter form with category text input and kind select, Apply and Clear buttons, an error paragraph with `role="alert"`, and a table. `loadTransactions()` builds query params from `filterCategory.value.trim()` and `filterKind.value`; kind change and form submit reload the table. There is no export control and no download code.
- **Tests (`tests/`):** 39 unittest tests across models, storage, service, CLI, and HTTP. CLI tests call `main()` with redirected streams; server tests use a real `ThreadingHTTPServer` on an ephemeral port; service tests use temporary `JsonStore` paths. No browser automation.
- **Docs:** `README.md`, `docs/ARCHITECTURE.md`, and `docs/SECTIONS.md` describe the JSON export and the 39-test baseline; `docs/FEATURE_REQUEST.md` is the proposed request. `GLOSSARY.md` and `docs/adr/` did not exist before this discovery.

## Unknowns and research questions

| # | Question | Owner | Status |
|---|---|---|---|
| 1 | How does Python's `csv` module quote commas, double quotes, and newlines, and how are line endings controlled? | discovery agent | answered in `research/python-csv-format-2026-12-23.md` |
| 2 | What does RFC 4180 require for line breaks, quoting, and the `text/csv` media type, and how do we reconcile its CRLF convention with the requested `\n`? | discovery agent | answered in `research/python-csv-format-2026-12-23.md` |
| 3 | Which HTTP headers and error/method behavior apply to a CSV download? | discovery agent | answered in `research/http-csv-delivery-2026-12-23.md` |
| 4 | Does allowing `\n` in descriptions break existing validation invariants, storage, or tests? | discovery agent | answered: no schema change; JSON already round-trips newlines; only description validation needs a narrow exception; existing tests do not assert newline rejection; docs must be updated |
| 5 | Should `Content-Disposition` use a fixed filename or a client-supplied suffix? | Wed (delegated decision) | answered: fixed `ledgerly-transactions.csv`; no requirement for dynamic names; avoids header injection |
| 6 | Should CSV `-o FILE` confirmation go to stdout or stderr, and what exact wording should tests assert? | Wed (delegated decision) | answered: stderr `Exported CSV to PATH`; stdout stays empty in CSV file mode; CSV stdout mode prints no confirmation |
| 7 | Should the web export use typed filter inputs or only last-applied filters? | Wed (delegated decision) | answered: Visible Filters (category input trimmed and kind select at click time); documented in UI hint and docs |
| 8 | Should extra filters (for example amount range) be added before implementing CSV? | Wed (delegated decision) | answered: out of scope; keep the existing list filter surface |

No blocking unknowns remain. Parked non-goals are listed under Alternatives and in the spec's Out of Scope section; each stays parked with owner Wed.

## Desk-research plan

1. Python standard library `csv` documentation — confirm quoting, `QUOTE_MINIMAL`, `lineterminator`, `newline=''`, reader line-ending behavior, and string conversion of non-string values.
2. RFC 4180 — confirm CSV field quoting, embedded newlines and quotes, header convention, and `text/csv` registration with optional `charset`.
3. RFC 6266 — confirm `Content-Disposition: attachment` and `filename` semantics and header-injection caution.
4. Local codebase inspection — confirm current validation, filter/ordering behavior, error mapping, CLI stream/exit behavior, UI filter flow, and test patterns.

## Alternatives considered

- **Do nothing (JSON only).** Lost because spreadsheet users still cannot open a filtered table and the seeded request is explicitly proposed for implementation.
- **Three separate CSV implementations in CLI, HTTP, and browser.** Lost because quoting, amount formatting, ordering, and filter validation would drift; the request's motivation is one shared service function.
- **Generate CSV in the browser from `GET /api/transactions` JSON.** Lost because it duplicates formatting and quoting in JavaScript, leaves CLI/HTTP without a shared contract, and does not satisfy the required HTTP CSV endpoint.
- **Use `format_money` for CSV amounts.** Lost because it emits `$` and grouping separators; the contract requires an unsigned major-unit decimal string with two decimals and no currency symbol.
- **Keep rejecting newlines in descriptions and document a deviation.** Lost because it contradicts user story 4 and the explicit requirement that a description with a comma, a double quote, and a newline round-trip through `csv.reader`.
- **Allow every control character in descriptions.** Lost because it weakens validation beyond the requirement; only `\n` (with CRLF/CR normalization) is needed.
- **Store escaped `\n` literals and decode on export.** Lost because it mutates stored text and creates two representations of the same description.
- **Dynamic `Content-Disposition` filename from a query suffix.** Lost because no requirement exists for dynamic names and a fixed filename removes header-injection risk.
- **Print CSV file confirmation on stdout.** Lost because CSV mode should keep stdout clean and predictable; confirmation goes to stderr only when `-o` is used.
- **Auto-apply UI filters on every input change so table and export always agree.** Lost because it changes existing table behavior; exporting Visible Filters is explicitly allowed by the request and is less surprising for typed-but-not-applied values.
- **Add amount-range or text-search filters first.** Lost because the request keeps the existing filter surface and asks to implement CSV; extra filters remain parked with owner Wed.

## Decision log

| Date | Decision | Reason | Where recorded |
|---|---|---|---|
| 2026-12-23 | Allow `\n` in descriptions; normalize `\r\n` and `\r` to `\n`; keep rejecting other control characters; categories and account names unchanged; no schema bump | Satisfies the CSV newline round-trip requirement with the smallest validation relaxation; JSON storage already supports newlines | ADR-0001, `GLOSSARY.md`, spec, tickets 01 and 05 |
| 2026-12-23 | One shared service seam `LedgerService.export_transactions_csv(...) -> str` reusing `list_transactions` | Guarantees Filter Parity, ordering, validation, and one formatter across surfaces | ADR-0002, spec, ticket 01 |
| 2026-12-23 | CSV contract: exact header, ISO dates, unsigned two-decimal major-unit amounts, `csv` module quoting, `\n` endings, UTF-8 without BOM, trailing newline always | Directly from `docs/FEATURE_REQUEST.md` and Python/RFC research | spec, ticket 01, research notes |
| 2026-12-23 | CLI `--format {json,csv}` default `json`; CSV stdout is pure CSV; CSV `-o FILE` writes UTF-8 LF and prints `Exported CSV to PATH` to stderr; invalid filters exit `2` with `error:` on stderr | Preserves JSON behavior and keeps CSV stdout script-safe; matches existing error model | spec, ticket 02 |
| 2026-12-23 | CLI export `--kind` is validated by the service rather than argparse `choices` | Ensures invalid kind returns exit code `2` with an `error:` message on stderr instead of argparse's `SystemExit` usage path | spec, ticket 02 |
| 2026-12-23 | HTTP `GET /api/transactions/export.csv` with `text/csv; charset=utf-8`, fixed `Content-Disposition: attachment; filename="ledgerly-transactions.csv"`, `Cache-Control: no-store` | Matches RFC 4180/6266 and the request; fixed filename avoids header injection | spec, ticket 03, research note |
| 2026-12-23 | Web export uses Visible Filters and a Blob download; shows errors in the existing Transactions error area; disables the button while preparing | Least surprising behavior, preserves page state, accessible, no new dependency | spec, ticket 04, `GLOSSARY.md` |
| 2026-12-23 | Extra filters (amount range, text search) are out of scope | Keeps scope to the seeded request; would change the shared list filter surface | spec Out of Scope, parked with owner Wed |
| 2026-12-23 | Canonical plan artifacts live in `memory-bank/plans/2026-12-23-csv-export/`; `.scratch/csv-export/spec.md` and issues are tracker mirrors | Matches `PIPELINE.md` and `docs/agents/issue-tracker.md` | evidence note |

## Frontier

**Empty.** Every decision on the frontier has an answer, and every research question is answered or parked as a non-goal with owner Wed. Parked items: Excel/PDF/OFX/QIF formats, CSV import, scheduled/email export, amount-range or text-search filters, dynamic export filenames, browser-automation test dependency, multi-line UI entry. These are non-goals and do not block Define or Plan.

## Exit checklist

- [x] Every unknown is answered or parked with an owner.
- [x] Findings cite primary sources in `research/` (URLs or `[INFERENCE]`).
- [x] Decisions are written down in this log and in ADRs/glossary.
- [x] Shared understanding recorded: this harness ran non-interactively, so the owner's decisions were taken from `docs/FEATURE_REQUEST.md` and the assignment scope; no live interview was possible. Owner sign-off remains the human approval gate before Build.
