# One service formatter owns CSV export

CLI, HTTP, and web UI must produce identical CSV bytes for the same filters. This decision puts the entire CSV contract behind one service interface so callers stay thin and consistency has a single owner.

## Decision

`LedgerService.export_transactions_csv(...) -> str` is the single seam for CSV export. It accepts the same optional filters as `list_transactions` (`account_id`, `category`, `kind`, `start_date`, `end_date`), reuses `list_transactions` for filter validation, case-insensitive category matching, inclusive date bounds, newest-first `(date, id)` ordering, and one-load snapshot semantics, then renders the fixed header, ISO dates, unsigned two-decimal major-unit amounts, standard-library `csv` quoting, `\n` line endings, UTF-8 without BOM, and a trailing newline. CLI, HTTP, and web are adapters that pass filters and deliver the returned string. `export_snapshot()` and the default JSON export are unchanged.

## Rejected

- Separate CSV formatters in the CLI, HTTP handler, and browser code. Rejected because three implementations drift on quoting, amounts, ordering, and filter validation.
- Generating CSV in the browser from `GET /api/transactions` JSON. Rejected because it duplicates formatting and quoting in JavaScript and leaves the CLI and HTTP surfaces without a shared contract; the request also requires an HTTP CSV endpoint.
- Implementing filtering inside the CSV method. Rejected because filter semantics already live in `list_transactions`; duplicating them risks filter drift.

## Why

The feature request's motivation is consistency across surfaces and one service function instead of three subtly different CSV implementations. Reusing `list_transactions` makes filter parity automatic and gives tests one highest seam for formatting, quoting, ordering, and validation.

## Consequences

- CSV formatting and filter parity are tested once at the service seam, then observed through thin CLI and HTTP tests.
- The HTTP `Content-Disposition` filename is fixed to `ledgerly-transactions.csv`; no client input reaches the header.
- Extra filters such as amount range or text search are out of scope and must be added to the transaction list filter surface first if requested later.
- The web UI reads its visible category and kind filters at click time and calls the same endpoint; it does not format CSV itself.
