# implement-spec exercise pre-registration (2026-12-23)

Baseline: Ledgerly commit `4174309` (Initial Ledgerly baseline), 39 passing unittest tests.
Temp clone: `C:/Users/samue/AppData/Local/Temp/implement-spec-exercise-2026-12-23-a/repo`.
Integration branch: `exercise/implement-spec` created at `4174309`.

## Ticket graph

- **T1** (`ticket/1-count-service`): Add `LedgerService.count_transactions(filter kwargs)`.
  - Blocker: none.
- **T2** (`ticket/2-cli-count`): Add CLI `ledgerly count` command using the service method.
  - Blocker: T1.

Frontier order: T1, then T2 (1 -> 2).

## T1 contract

`LedgerService.count_transactions(*, account_id=None, category=None, kind=None, start_date=None, end_date=None) -> int`

- Accepts the same keyword filters and uses the same validation/semantics as `list_transactions`:
  - invalid `kind`, blank/invalid `category`, invalid dates, or `start_date > end_date` raise `ValidationError`;
  - unknown `account_id` returns `0` (same as list);
  - result equals `len(self.list_transactions(...))` for all filter combinations.
- Unit tests in `tests/test_service.py` cover unfiltered, each filter, combined filters, and validation errors.
- Existing 39 tests remain green. No CLI changes in T1.

## T2 contract

`python -m ledgerly [--data PATH] count [--account ID] [--category CATEGORY] [--kind income|expense] [--from DATE] [--to DATE] [--json]`

- Uses `LedgerService.count_transactions` with the same filter options as `list`.
- Default (non-JSON): human-readable output that includes the integer count.
- `--json`: stdout is a JSON object `{"count": N}` (sort keys/indent acceptable; must parse to exactly that mapping).
- Invalid filters exit with status `2` and an error on stderr:
  - invalid `--kind` value (argparse choice -> 2),
  - invalid date format,
  - `--from` after `--to`,
  - blank/whitespace category.
- Tests in `tests/test_cli.py`. Update `README.md` CLI reference and `docs/SECTIONS.md` where CLI commands are documented.
- Existing 39 tests plus T1/T2 tests remain green.

## Pre-registered gates

- **G1**: `python -m unittest discover -s tests` in the ticket worktree / integration branch after each ticket and at the end. Expected: all tests pass (39 baseline + new T1 + new T2 tests).
- **G2**: Independent contract script outside the repo (`contract_test.py`, authored by the exercise driver, not modified by ticket agents) exercising:
  - service `count_transactions` against unfiltered, account/category/kind/date-range/combined filters, unknown account, and invalid-filter `ValidationError`s;
  - CLI `count` default output count, `--json` exact `{"count": N}`, filtered counts matching `list --json` length, and exit `2` for invalid kind, invalid date, `--from > --to`, and blank category.
- **G3**: Ticket commits merged into integration branch with `--no-ff`; final integration branch clean and `git log` / `git diff --stat 4174309..HEAD` recorded.

## Harness setup (pre-registered)

- Fresh `omp` process per ticket, non-interactive `omp -p --auto-approve --model opencode-go/deepseek-v4.1-flash`, cwd = ticket worktree created fresh from integration branch tip on a ticket branch.
- Temp `HOME`/`USERPROFILE` with `~/.omp/agent/{config.yml,agent.db*,models.db*}` copied from the documented `opencode-go/deepseek-v4.1-flash` omp setup. `--session-dir` under the temp root captures each session JSONL.
- Each ticket agent is told: implement only its ticket, read its brief, do not commit/push, run tests. Driver commits ticket work on the ticket branch, merges into the integration branch, and runs G1/G2.
- Skipped/adapted harness steps (to be recorded honestly): no issue tracker (local brief files), no draft PR/remote push, no separate exploration/merger subagents, no in-session `/tdd` skill invocation guarantee (prompt requires test-first behavior), code-review handled by driver diff review rather than a fresh review session.
