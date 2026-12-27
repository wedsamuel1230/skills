# Tickets: CSV export for transactions

Work the frontier: any ticket whose blockers are done.

## 01 Description line breaks and shared CSV service formatter

**Blocked by:** None (can start immediately)
**Status:** done

**What to build:** A **Transaction Snapshot** can be rendered as a **CSV Export** through one service operation, and descriptions can store line breaks so CSV newline round-trips work. Descriptions accept `\n`; `\r\n` and `\r` normalize to `\n`; all other control characters remain rejected; categories and account names are unchanged. `LedgerService.export_transactions_csv(...) -> str` accepts the same optional filters as `list_transactions`, reuses it for **Filter Parity**, and returns the exact CSV contract: header `id,date,account_id,kind,category,description,amount`; ISO dates; unsigned two-decimal major-unit amounts; standard-library `csv` quoting; `\n` endings; UTF-8 without BOM; trailing newline including header-only output. `export_snapshot()` and default JSON export stay unchanged.

**Red/green test expectations:**
- **Red:** add model/service tests first for newline acceptance and normalization, rejection of other control characters, header/row order, `0.05` and `1234.50` amounts, filter parity, empty header-only output, comma/quote/newline round-trip, and invalid-filter `ValidationError`. Run `python -m unittest tests/test_models.py tests/test_service.py -v` and confirm the new tests fail for the missing behavior.
- **Green:** implement the narrow validation change and the service formatter; run the same narrow command until green, then run `python scripts/check.py`.

**Demo:** A service call with a filtered transaction set returns parseable CSV whose rows match `list_transactions`, including a description with a comma, quote, and newline.

- [x] Descriptions accept `\n`; `\r\n` and `\r` normalize to `\n`; `\x00`, `\t`, `\x1f` and other control characters are still rejected; category and account name validation is unchanged; stored JSON round-trips the description.
- [x] `export_transactions_csv` returns the exact header, newest-first `(date, id)` rows, ISO dates, kind, category, stored description, and unsigned two-decimal major-unit amounts (for example `0.05` and `1234.50`) with no currency symbol or grouping.
- [x] Output uses `\n` line endings, has no BOM, ends with a newline, and returns exactly the header row plus newline for zero matching transactions.
- [x] A description containing a comma, a double quote, and a newline is quoted by the standard-library `csv` module and round-trips through `csv.reader`; the stored description is not mutated.
- [x] Filters (`account_id`, case-insensitive `category`, `kind`, inclusive `start_date`/`end_date`) select and order identically to `list_transactions`; invalid kind, bad dates, inverted range, and blank category raise `ValidationError`.
- [x] `export_snapshot()` and all existing tests remain unchanged and green; `python scripts/check.py` passes.

## 02 CLI CSV export

**Blocked by:** 01
**Status:** done

**What to build:** The existing `export` command gains `--format {json,csv}` defaulting to `json` and CSV filter options `--account`, `--category`, `--kind`, `--from`, `--to`. CSV mode writes pure CSV to stdout when `-o/--output` is omitted. With `-o FILE`, CSV mode writes UTF-8 with `\n` newlines, leaves stdout empty, and prints exactly `Exported CSV to FILE` to stderr. JSON mode keeps its current stdout/file output and wording. Invalid filters return exit code `2` with an `error:` message on stderr; storage/IO errors keep exit code `1`.

**Red/green test expectations:**
- **Red:** add CLI tests first for CSV stdout purity, CSV file write and filters, stderr confirmation, empty result, invalid kind/date/range exit code `2`, and JSON regressions. Run `python -m unittest tests/test_cli.py -v` and confirm the new tests fail.
- **Green:** wire `--format` and CSV filters to the service formatter; validate `--kind` through the service so invalid kind returns `2` with `error:`; run the narrow command until green, then run `python scripts/check.py`.

**Demo:** `python -m ledgerly export --format csv --category Food --kind expense > food.csv` produces only CSV on stdout, and `python -m ledgerly export --format csv -o december.csv --from 2026-12-01 --to 2026-12-31` writes a parseable UTF-8 LF file with the confirmation on stderr.

- [x] `export --format csv` to stdout writes parseable CSV with the exact header and rows, and nothing else on stdout or stderr.
- [x] `export --format csv -o FILE` writes UTF-8 LF CSV with filters applied, leaves stdout empty, and prints exactly `Exported CSV to FILE` to stderr.
- [x] `export` and `export --format json` still emit the same JSON snapshot, and JSON file mode keeps its existing stdout confirmation.
- [x] Invalid `--kind`, bad `--from`/`--to` date, or inverted range returns exit code `2` with an `error:` message on stderr; storage errors keep exit code `1`.
- [x] Zero matching transactions writes the header row plus newline; `python scripts/check.py` passes.

## 03 HTTP CSV endpoint

**Blocked by:** 01
**Status:** done

**What to build:** `GET /api/transactions/export.csv` accepts the same query parameters as `GET /api/transactions` (`account_id`, `category`, `kind`, `start`, `end`) and returns `200` with `Content-Type: text/csv; charset=utf-8`, `Content-Disposition: attachment; filename="ledgerly-transactions.csv"`, `Cache-Control: no-store`, and the service-rendered UTF-8 CSV body with no BOM or JSON wrapper. Invalid filters return `400` with `{ "error": "..." }`; storage errors return `500` under the existing mapping. Unknown methods follow existing handling (`POST`/`PUT` return the unknown-route `404` JSON error; `DELETE`/`PATCH` return `405` with `Allow`). The route is matched under `/api/` before static handling, and `GET /api/transactions` is unchanged.

**Red/green test expectations:**
- **Red:** add server tests first for status, headers, body, query filters, empty result, invalid query `400`, storage error `500`, unsupported methods, and route/static non-interference. Run `python -m unittest tests/test_server.py -v` and confirm the new tests fail.
- **Green:** add the route and response helper; run the narrow command until green, then run `python scripts/check.py`.

**Demo:** `curl -i 'http://127.0.0.1:8765/api/transactions/export.csv?kind=expense&category=food'` returns `200`, CSV headers, and only matching rows; an empty filter result still contains the header line.

- [x] `GET /api/transactions/export.csv` returns `200`, `Content-Type: text/csv; charset=utf-8`, `Content-Disposition: attachment; filename="ledgerly-transactions.csv"`, and `Cache-Control: no-store`.
- [x] Body parses as CSV with the exact header and filtered rows matching `GET /api/transactions`; empty results return header plus newline; body has no BOM.
- [x] Invalid query filters return `400` JSON `{ "error": "..." }`; storage failures return `500` JSON; `POST`/`PUT` return `404` JSON and `DELETE`/`PATCH` return `405` with `Allow: GET, POST, PUT`.
- [x] Existing transaction endpoints, static serving, traversal checks, and method tests remain green; `python scripts/check.py` passes.

## 04 Web UI Export CSV

**Blocked by:** 03
**Status:** done

**What to build:** An accessible **Export CSV** button in the Transactions filter area downloads `/api/transactions/export.csv` using the **Visible Filters** (trimmed category input and kind select) at click time. The download uses `Blob` plus a temporary object URL and does not reload the page or clear filters. The button is disabled while preparing. Failures show an accessible message in the existing Transactions error area, parsing the JSON `error` when available. A short muted hint states that the export uses the category and kind shown above. Styling matches the existing visual system with no external libraries.

**Red/green test expectations:**
- **Red (manual):** with the server running and transactions seeded, confirm the current page has no Export CSV control and no CSV download; record the manual check in the ticket evidence. Run `node --check web/app.js` if Node is available; the baseline has no browser test harness and adding one is out of scope.
- **Green (manual):** repeat the manual steps: type a category without pressing Apply, choose a kind, click **Export CSV**, confirm the downloaded file name and contents match the visible filters, confirm filters and table remain, and confirm an induced error appears in the Transactions error area and re-enables the button. Run `python scripts/check.py`.

**Demo:** In the browser, filter by category `Food` and kind `expense`, click **Export CSV**, and open the downloaded `ledgerly-transactions.csv` with only matching rows.

- [x] **Export CSV** control appears in the Transactions section near the filters, has an explicit accessible label, and is `type="button"`.
- [x] Clicking requests `/api/transactions/export.csv` with the category and kind currently visible in the filter form (trimmed category, kind select), even if Apply was not pressed.
- [x] The response downloads as `ledgerly-transactions.csv` via `Blob` and a temporary object URL that is revoked; the page does not navigate, reload, or lose filters.
- [x] The button is disabled while the request is in flight and re-enabled afterward; failures show the JSON `error` (or a fallback) in the existing Transactions error area with `role="alert"`.
- [x] A short hint documents the visible-filter behavior; styles fit the existing system; no external libraries or browser-automation dependencies are added; manual browser verification is recorded; `python scripts/check.py` passes.

## 05 Documentation and cross-surface verification

**Blocked by:** 02, 03, 04
**Status:** done

**What to build:** Update the repository documentation to describe the implemented CSV export accurately, refresh test counts, and record a cross-surface acceptance sweep. Update `README.md` (CLI export options and example, API endpoint table, web UI section, test count), `docs/ARCHITECTURE.md` (CSV data flow, formatter ownership, content type and headers, description newline invariant), `docs/SECTIONS.md` (ownership, endpoint table, test counts, common change recipe), and `docs/FEATURE_REQUEST.md` (status only after implementation, preserving original requirements and recording approved deviations: fixed filename, stderr confirmation wording, Visible Filters, newline allowance).

**Red/green test expectations:**
- **Red:** compare each documented claim against the implemented CLI, HTTP, and UI behavior and list any mismatch or stale test count; run `python scripts/check.py` to capture the pre-doc state.
- **Green:** update docs and counts; rerun `python scripts/check.py` and the manual UI steps; confirm no unsupported claims and no `__pycache__` tracked.

**Demo:** A reader can follow `README.md` to run the CLI example, call the API endpoint, and use the web button; `docs/ARCHITECTURE.md` and `docs/SECTIONS.md` match the code and test counts.

- [x] `README.md` documents `export --format csv` and its filters, the CSV HTTP endpoint and headers, the web **Export CSV** behavior including Visible Filters, and the updated test count.
- [x] `docs/ARCHITECTURE.md` documents the shared service formatter, CSV data flow, `text/csv; charset=utf-8`, fixed `Content-Disposition`, `Cache-Control: no-store`, and the description newline invariant.
- [x] `docs/SECTIONS.md` updates section ownership, endpoint table, test counts, and the common change recipe for export formats.
- [x] `docs/FEATURE_REQUEST.md` status is updated only after implementation is complete; original requirements remain and approved deviations are recorded.
- [x] `python scripts/check.py` passes the full suite; scripted browser verification is recorded (human manual inspection parked/not performed); no `__pycache__` files are committed.

## Frontier

Start with 01. After 01 completes, 02 and 03 are unblocked and can run in parallel. After 03 completes, 04 is unblocked. After 02, 03, and 04 complete, 05 is unblocked.

## Fresh-review remediation (2026-12-23)

Source: fresh-context review of `960cb5acd6d2fecaafae210ee27aba305a3cb7eb` in `review-fresh.md` (verdict `blocked`, F1–F7). Gaps were appended here rather than waived or deleted. All fixes are local on `main`. Fresh re-review completed at `17f63080cf5c95095d804899edc101161dc7ee25` (`review-fresh.md` appended re-review): verdict `ready for kit closure`, all F1–F7 resolved, one new Low docs nit N1 fixed in the closure commit; external kit rating/closure remains pending with kit owners.

| Gap | Severity | Resolution | Status |
|---|---|---|---|
| F1 Windows CLI CSV stdout text-mode newline translation | High | `_write_csv_stdout` writes raw UTF-8 bytes to `sys.stdout.buffer` with flush; text fallback only for in-process StringIO; file mode/JSON unchanged. | done (verified by subprocess test and Gate F6) |
| F2 CLI raw-byte regression and gate/docs evidence gap | Medium | Added real-subprocess raw-byte test (red on old code with `b"\r"`, green after fix; 60 tests); Gate F6 now uses subprocess raw bytes; README/ARCHITECTURE/SECTIONS/verification claims updated after true. | done (verified) |
| F3 Unperformed manual visual/mobile claim in U6 | Medium | Scripted 390px headless Chrome check run (viewport 390, scrollWidth 375, no horizontal overflow, button visible/enabled, single-column filters; `.layout` gains `minmax(0, 1fr)`); U6 changed to scripted verified with human manual visual/mobile `Manual: not performed (parked; no human operator)`. | done (verified scripted; manual parked) |
| F4 Kit exercise accounting gaps | Medium | Added `evidence/kit-exercise-2026-12-23.md` mapping all 17 bundled skills, 10 commands, single/multi-session playbooks, implement/implement-spec/writing-for-agents, `/pipeline`/step-copying, per-ticket code-review, and review F1–F7 resolutions. | done |
| F5 Stale closure records | Low | Updated master-plan, plan, risks (closed/residual), FEATURE_REQUEST outcome, verification fresh-review section/checklist, convergence, and this remediation section. | done |
| F6 Blank generated verify-ledgerly template | Low | Filled `.agents/skills/verify-ledgerly/SKILL.md` with concrete launch/doctor/drive commands, evidence pointers, scripted-vs-manual split, and feature map. | done |
| F7 Ignored bytecode caches | Low | Removed ignored `__pycache__` directories; final checks run with `PYTHONDONTWRITEBYTECODE=1`; no tracked caches. | done (verified at final hygiene check) |
| N1 Docs CLI test ownership said no subprocess (fresh re-review at `17f6308`) | Low | Updated `docs/SECTIONS.md` to describe mostly in-process captured-stream tests plus one real-subprocess raw-byte stdout regression test and why; re-review verdict `ready for kit closure`. | done |
