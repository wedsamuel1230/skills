# Review — CSV export for transactions (2026-12-23)

**Reviewed commit (exact SHA):** `dd570cfd841af27cae1e4d895c97e5adc2ce1259`
**Fixed point / baseline:** `4174309a1d48c7e3e4c5d21d19b2f9775945ff9f` (`Initial Ledgerly baseline`)
**Build commits reviewed:** `c4c0640` (01 service/models), `5ef558f` (02 CLI), `caf0762` (03 HTTP), `ab02976` (04 web UI), `3cddd4c` (05 docs/evidence), plus `dd570cf` (build closeout).
**Spec sources:** `docs/FEATURE_REQUEST.md`, `memory-bank/plans/2026-12-23-csv-export/spec.md`, `GLOSSARY.md`, `docs/adr/0001-descriptions-allow-line-breaks.md`, `docs/adr/0002-csv-export-shared-service-formatter.md`.
**Standards sources inspected:** `README.md`, `docs/ARCHITECTURE.md`, `docs/SECTIONS.md`, `docs/agents/*.md`, `RULES.kit.md`, `PIPELINE.md`. No `CODING_STANDARDS.md` or `CONTRIBUTING.md` exists in this repo.

> Scope note: this is an independent local two-axis review recorded against the exact SHA above. It is **not** the later fresh-context reviewer; a separate fresh context must re-review after this Verify commit. Self-review is not treated as sole evidence.

## Standards

Reported per file/hunk where relevant. Documented repo standards: the section ownership/dependency rules and invariants in `docs/SECTIONS.md` and `docs/ARCHITECTURE.md`, plus behavioral-test rules in `docs/SECTIONS.md` ("Tests — `tests/`"). Baseline smells are judgement calls only.

- **No documented-standard violations found.**
  - `ledgerly/models.py`: the newline relaxation is confined to `_clean_text(..., allow_newlines=True)` used only by `Transaction.description`; `category` and `Account.name` call sites keep the default ban. Matches `docs/SECTIONS.md` Domain invariant and ADR-0001.
  - `ledgerly/service.py`: `export_transactions_csv` reuses `list_transactions` for validation, filtering, ordering, and snapshot reads, then renders CSV outside the lock. No dependency inversion; stdlib `csv`/`io` only. Matches Service invariant and ADR-0002.
  - `ledgerly/cli.py`: `--format` defaults to `json`; JSON path unchanged. CSV stdout writes only the service string; CSV file mode writes UTF-8 newline `\n`, leaves stdout empty, and prints `Exported CSV to PATH` to stderr. Invalid filters flow through `main`'s existing `ValidationError` → exit `2` mapping. Matches CLI invariants.
  - `ledgerly/server.py`: route matched under `/api/` before static handling; `_send_csv` sets exact content type, fixed attachment filename, byte-accurate length, and `no-store`. Errors use existing `_run` mapping. Matches HTTP invariants.
  - `web/app.js`, `web/index.html`, `web/styles.css`: uses shared `transactionFilterParams()` for table and export (Visible Filters), DOM APIs/textContent only, no external libraries or network calls, Blob + revoked object URL, disabled/`aria-busy` state in `finally`, errors in existing `role="alert"` node. Matches Web UI invariants.
  - `tests/test_*.py`: behavioral assertions through public seams, temp directories and ephemeral ports; new tests cover models, service, CLI, and HTTP. Existing 39 tests remain unchanged and green (59 total). Matches Tests rules.
  - `README.md`, `docs/ARCHITECTURE.md`, `docs/SECTIONS.md`, `docs/FEATURE_REQUEST.md`: claims checked against code, including test counts (12+6+17+13+11 = 59), CLI flags/wording, endpoint headers, UI Visible Filters hint, and description newline invariant. No stale 39-test claims or pending-CSV claims remain.
- **Judgement-call observations (no fix required):**
  - *Duplicated Code (test helper):* `CSV_HEADER`/`parse_csv` is repeated in `tests/test_cli.py`, `tests/test_server.py`, and `tests/test_service.py`. Judgement call: test modules are isolated by `docs/SECTIONS.md`, and the duplicated helper is two lines; extracting a shared test util would add cross-module coupling for no behavioral gain.
  - *Docstring wording:* `export_transactions_csv` says "UTF-8-style CSV text"; the method returns `str`, and UTF-8 encoding happens at CLI file / HTTP boundary. Cosmetic only; no behavior mismatch.
  - *Speculative Generality:* `aria-busy` toggling is not explicitly named in the request but supports the required disabled/accessibility behavior; not scope creep.
- **Tooling-enforced items skipped:** bytecode cache checks (`scripts/check.py` compiles in memory and tests avoid writing caches; `git ls-files` confirms no tracked `__pycache__`).

## Spec

Reported as missing/partial, unrequested behavior, and wrong-looking implementations. Quoted spec lines are from `docs/FEATURE_REQUEST.md` / `spec.md` unless noted.

- **Missing or partial requirements: none found.**
  - Service seam: `LedgerService.export_transactions_csv` exists with the requested keyword filters, reuses `list_transactions`, emits the exact header, ISO dates, unsigned two-decimal major-unit amounts, stdlib quoting, `\n` endings, no BOM, trailing newline including header-only. Verified by `tests/test_service.py` (17 tests) and direct CLI/HTTP/browser checks.
  - CLI: `--format {json,csv}` default `json`, filters `--account/--category/--kind/--from/--to`, pure CSV stdout, UTF-8 LF file with stderr confirmation, exit `2` with `error:` for bad filters, JSON unchanged. Verified by `tests/test_cli.py` (13 tests) and direct CLI runs.
  - HTTP: `GET /api/transactions/export.csv`, same query params, `200` headers (`text/csv; charset=utf-8`, fixed attachment `ledgerly-transactions.csv`, `no-store`, byte length), `400` JSON validation, `500` storage, `POST`/`PUT` unknown-route `404`, `DELETE`/`PATCH` `405` with `Allow: GET, POST, PUT`, static routing intact. Verified by `tests/test_server.py` (11 tests) and live server smoke.
  - Web UI: **Export CSV** `type="button"` button in the Transactions filter form with accessible label/hint; reads Visible Filters at click time (trimmed category + kind), downloads byte-identical CSV via Blob/temporary revoked object URL as `ledgerly-transactions.csv`, preserves URL/filters/table state, disables while preparing, re-enables, and shows JSON/fallback errors in `#transactions-error` (`role="alert"`). Verified by independent headless Chrome CDP run (success download byte-identical to endpoint, state preserved, corrupt-ledger 500 error shown, button re-enabled).
  - Description newlines: `\n` accepted; `\r\n` and lone `\r` normalized to `\n`; all other `ord < 32` rejected; category/account validation unchanged; no schema version bump. Verified by `tests/test_models.py` (12 tests) and storage round-trip through existing suite.
  - Docs: all four requested documents updated; FEATURE_REQUEST retains original requirements and records approved deviations; no unsupported claims found.
- **Behavior not asked for (scope creep): none material.** Only `aria-busy` was added as an accessibility complement to the required disabled state. No new dependencies, filters, formats, schema changes, or endpoints were introduced.
- **Implemented-looking-but-wrong behavior: none found.**
  - Amount rendering uses integer cents split (`// 100`, `% 100:02d`) rather than `format_money`, avoiding `$` and grouping; `0.05` and `1234.50` cases pass.
  - CSV route is after exact `/api/transactions` equality check inside `/api/` dispatch and before static fallback; no static shadowing or `/api/transactions` change.
  - CLI CSV file write uses `write_text(..., newline="\n")` on Windows and tests assert raw bytes contain no `\r` and no BOM.
  - Web UI does not format CSV client-side; it downloads the HTTP response unchanged, so single-formatter ownership holds.

## Findings summary

- Standards: 0 violations, 0 blocking findings; 3 non-blocking judgement-call observations recorded above.
- Spec: 0 gaps, 0 scope-creep items, 0 wrong-behavior findings.
- **No code changes were required for this review.**
- Fresh-context re-review remains required after this Verify commit; this document does not substitute for it.
