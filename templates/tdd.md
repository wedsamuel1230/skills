# TDD card

## Seam

The highest existing boundary that observes the behaviour. One seam is ideal.

## Cycle

1. **Red**: write one failing test. Run the narrow command. Confirm the expected failure.
2. **Green**: write the smallest code that passes. Run the same command.
3. **Refactor**: remove duplication and improve names. Run the command again.
4. **Commit**: one behaviour per commit.

Run the broader suite once at the end.

## Evidence

Copy the command and result into the SESSION `Verified` field, or write `Manual: <check>`.

## Anti-patterns

- A test that passes before the code change.
- A test that asserts a private name or call count.
- A suite run instead of the narrow test in the loop.
- `done` with no command and no output.
