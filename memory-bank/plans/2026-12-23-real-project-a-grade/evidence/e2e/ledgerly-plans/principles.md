# Principles (constitution)

The non-negotiables every stage is evaluated against. Each item names a check.

1. **Evidence before done.** No completion claim without a named command and its output.
   Check: every `Verified` field names a command and a result.
2. **One stage, one owner, one gate.** A stage may write several artifacts.
   Check: the stage table names one owner and one gate per row.
3. **Plans live under `memory-bank/plans/`.**
   Check: no plan artifact sits outside `memory-bank/plans/`.
4. **Research cites primary sources.**
   Check: every finding in `research/` has a URL or `[INFERENCE]`.
5. **No publication without confirmation.**
   Check: no push or send without a recorded OK; commits stay local.
6. **Skills are snapshots.**
   Check: no bundled skill is edited in place.
7. **One repo, one memory bank.**
   Check: one `memory-bank/` at the repo root.
8. **Clean state between sessions.**
   Check: green suite, commit, and `activeContext.md` naming the next action.
9. **One CSV contract seam.**
   Check: `export_transactions_csv` owns header, amounts, quoting, line endings, and filter parity; CLI and HTTP call it; the browser only downloads the HTTP response.
10. **Filter parity is shared, not reimplemented.**
    Check: CSV filters delegate to `list_transactions`; parity tests compare CSV rows with list results across account, category, kind, and dates.
11. **JSON behavior is preserved.**
    Check: default `export`, `--format json`, `export_snapshot()`, and `GET /api/transactions` tests remain unchanged and green.
12. **Output is deterministic and dependency-free.**
    Check: CSV uses `\n`, UTF-8 without BOM, trailing newline, fixed header, and no new packages; tests parse the output with `csv.reader`.
13. **Validation decisions are documented.**
    Check: ADR-0001 records the description newline decision; ADR-0002 records the formatter seam; glossary terms match the artifacts.
14. **Stale docs are not left behind.**
    Check: ticket 05 updates README, ARCHITECTURE, SECTIONS, and FEATURE_REQUEST status, and the full check passes.
