# TDD card

Use for any ticket that changes behaviour. For documentation and packaging tickets, replace the test with a command check.

## Seam first

- Pick the highest existing seam that can observe the behaviour.
- Prefer one seam across the feature over many.
- If a new seam is needed, put it at the boundary a user or caller can see.
- Do not test private helpers or file layout.

## Cycle

1. **Red**: write one failing test for one behaviour.
   - Run the narrow command.
   - Confirm it fails for the expected reason.
2. **Green**: write the smallest code that passes.
   - Run the same narrow command.
   - Confirm it passes.
3. **Refactor**: remove duplication and improve names.
   - Run the narrow command again.
4. **Commit**: one behaviour per commit.

Run the broader suite once at the end, not between every edit.

## Evidence

Copy the command and its result into the SESSION entry's `Verified` field, or write `Manual: <check>`.

```text
Verified: `pytest tests/test_parser.py::test_empty_input -q` -> 1 passed
```

## Anti-patterns

- A test that passes before the code change.
- A test that asserts a private function name or call count.
- A suite run used instead of the narrow test during the loop.
- `done` with no command and no output.
- A regression test that does not fail on the old code.

## Ticket template

```markdown
### Task N: <behaviour>

**Seam:** <public boundary>
**Red:** `<command>` -> <expected failure>
**Green:** `<command>` -> <expected pass>
**Evidence:** <result pasted into SESSION Verified>
```
