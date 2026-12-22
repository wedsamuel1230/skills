# TDD card

## Seam

The highest shared seam is `LedgerService.export_transactions_csv(...) -> str`, which owns CSV formatting, quoting, amounts, ordering, and filter parity. CLI behavior is observed through `main()` with redirected streams; HTTP behavior through a real `ThreadingHTTPServer` on an ephemeral port. The web UI has no browser test harness in the baseline, so ticket 04 uses documented manual checks and `node --check` when Node is available.

## Cycle

1. **Red**: write one failing test. Run the narrow command. Confirm the expected failure.
2. **Green**: write the smallest code that passes. Run the same command.
3. **Refactor**: remove duplication and improve names. Run the command again.
4. **Commit**: one behaviour per commit.

Run the broader suite once at the end.

## Narrow commands

- Service and models: `python -m unittest tests/test_models.py tests/test_service.py -v`
- CLI: `python -m unittest tests/test_cli.py -v`
- HTTP: `python -m unittest tests/test_server.py -v`
- Full gate: `python scripts/check.py`
- JavaScript syntax check when available: `node --check web/app.js`

## Red/green expectations

- **Ticket 01:** new tests fail before the newline relaxation and formatter exist (missing `\n` acceptance, missing `export_transactions_csv`); pass after the narrow implementation. Existing 39 tests stay green.
- **Ticket 02:** new CLI tests fail before `--format csv` and CSV filters exist; pass after wiring; JSON regression tests stay green.
- **Ticket 03:** new server tests fail with `404` before the route exists; pass after adding the route and response helper.
- **Ticket 04:** manual red check shows no Export CSV control; manual green check shows a download matching Visible Filters, preserved page state, disabled state, and an accessible error on failure.
- **Ticket 05:** doc mismatches are listed first; after updates, the full check passes and claims match behavior.

## Evidence

Copy the command and result into the SESSION `Verified` field, or write `Manual: <check>`.

## Anti-patterns

- A test that passes before the code change.
- A test that asserts a private name or call count.
- A suite run instead of the narrow test in the loop.
- `done` with no command and no output.
- Asserting implementation details instead of parsed CSV rows, headers, status codes, exit codes, and stream contents.
