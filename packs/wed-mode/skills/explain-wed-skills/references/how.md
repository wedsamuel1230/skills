# `how` explanation template

Use for architecture and flow questions ("how does X work?"). Run parallel
read-only explorers for independent areas, then synthesize here. Do not edit.

## Explorer brief (one per independent area)

```text
Area: <subsystem / path / question>
Boundary: <what is in scope, what is out of scope>
Read-only: yes - do not modify files or run mutating commands.
Report:
1. Entry points (path:line)
2. Flow: ordered steps from input to output, with path:line
3. Key data/state and contracts between modules
4. Invariants, failure modes and surprises
5. Unknowns / not verified, with what would verify them
```

Run explorers in parallel if more than one independent area exists. Do not
let one explorer read another's report.

## Output

```text
# How: <question>

## Scope
<repo, components, entry point, commit/branch or snapshot date>

## Summary
<3-6 sentence direct answer>

## Architecture map
- `<component>` (`<path>`): <role>
- ...

## Flow
1. <step> - `<path:line>`
2. ...

## Key decisions / invariants
- <decision or invariant> - source: `<path:line>` [VERIFIED]

## Evidence
| Claim | Label | Source | Date |
|---|---|---|---|
| <claim> | VERIFIED / INFERENCE / UNKNOWN | `<path:line>` or command | <YYYY-MM-DD> |

## Gaps
- UNKNOWN: <what is unknown>; resolve by: <check>

## Sources
- `<path>` read at <date>; <command run> at <date>
```

## Rules

- Every flow step cites a file path and line range that was actually read.
- Parallel explorers are read-only and stay in their assigned area.
- Do not claim runtime behavior from static reading; label it `INFERENCE` or
  run a read-only command and record the output.
- If a component was not examined, list it under Gaps as `UNKNOWN`.
- Stop after explaining; edits wait for the router's `how -> why -> edit`.
