# Ticket T1: LedgerService.count_transactions

Repo: Ledgerly (Python stdlib only). Worktree root is your current working directory.
This is ticket 1 of 2 (no blockers). Ticket 2 will add a CLI `count` command on top of your service method. Do not implement the CLI command here.

## Requirement

Add a method to `LedgerService` in `ledgerly/service.py`:

```python
def count_transactions(
    self,
    *,
    account_id: str | None = None,
    category: str | None = None,
    kind: str | None = None,
    start_date: str | date | None = None,
    end_date: str | date | None = None,
) -> int:
```

It returns the number of transactions matching the optional filters, with exactly the same filter semantics and validation as `list_transactions` in the same class:
- `category` normalization/case-insensitivity, `kind` validation, date parsing, `start_date > end_date` rejection, blank/invalid category rejection;
- unknown `account_id` yields 0;
- invalid filters raise `ValidationError`;
- counts match `len(list_transactions(...))` for every filter combination.

Keep the implementation small and avoid duplicating filter logic if practical while preserving both public method signatures and behavior. Do not change existing `list_transactions` behavior.

## Tests

Follow test-first/red-green behavior: add unit tests to `tests/test_service.py` covering unfiltered count, each filter, combined filters, unknown account returning 0, and invalid filters raising `ValidationError` (`kind`, date range, blank category). Then implement until tests pass.

Run `python -m unittest discover -s tests` and ensure all existing tests plus new tests pass.

## Boundaries

- Do not modify tests outside `tests/test_service.py` and source outside `ledgerly/service.py` unless strictly required; do not implement a CLI command.
- Do not run git commit, git push, or branch operations. The driver commits your working-tree changes.
- Keep style consistent with the existing codebase (typing, docstrings). No third-party dependencies.
- Report briefly what you changed and the test result.
