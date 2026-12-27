# Ticket T2: CLI `ledgerly count`

Repo: Ledgerly (Python stdlib only). Worktree root is your current working directory.
This is ticket 2 of 2. Blocker T1 is already merged: `LedgerService.count_transactions(account_id=..., category=..., kind=..., start_date=..., end_date=...)` exists. Read `ledgerly/service.py` and `ledgerly/cli.py` first.

## Requirement

Add a `count` subcommand to `ledgerly/cli.py`:

```text
python -m ledgerly [--data PATH] count [--account ID] [--category CATEGORY] [--kind income|expense] [--from DATE] [--to DATE] [--json]
```

- Filter options mirror the existing `list` command exactly (`--account`, `--category`, `--kind`, `--from`, `--to`) plus `--json`.
- The command calls `LedgerService.count_transactions(...)` with those filters (do not re-implement filtering in the CLI).
- Default output: a human-readable line that includes the integer count (e.g. `Count: 3` or `3 transactions`).
- With `--json`: emit a JSON object exactly `{"count": N}` (using the existing JSON emit helper; keys/indent are fine as long as `json.loads(stdout)` equals `{"count": N}`).
- Invalid filters exit with status code `2` and an error message on stderr, matching existing CLI error handling:
  - invalid `--kind` (argparse choices exit 2),
  - invalid date format,
  - `--from` after `--to`,
  - blank/whitespace category.
- Update the CLI help/description as appropriate.

## Tests

Follow test-first/red-green behavior: add tests to `tests/test_cli.py` covering:
- unfiltered count (default output includes the count number),
- `--json` output exactly `{"count": N}`,
- each filter (`--account`, `--category`, `--kind`, `--from`, `--to`) and a combined filter matching the length of `list --json`,
- exit code 2 on invalid filters (invalid kind, bad date, `from` after `to`, blank category) and stderr non-empty where applicable.

Run `python -m unittest discover -s tests` and ensure all existing tests plus new tests pass.

## Docs

Update `README.md` (CLI reference section) to document `ledgerly count` with its options and `--json` output. Update `docs/SECTIONS.md` where CLI commands are listed.

## Boundaries

- Do not modify `ledgerly/service.py` unless a genuine bug blocks the CLI (T1's method is the contract).
- Do not run git commit, git push, or branch operations. The driver commits your working-tree changes.
- Keep style consistent with the existing codebase. No third-party dependencies.
- Report briefly what you changed and the test result.
