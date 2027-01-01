# `why` explanation template

Use for cause, rationale and history questions ("why does X exist?", "why did
this break?"). Evidence comes from git, issues, docs, memory and code, with
each claim labeled `VERIFIED`, `INFERENCE` or `UNKNOWN` and each source dated.

## Evidence gathering

- **git**: `git log --follow`, `git blame`, commit diffs/messages, tags,
  branches. Cite the observed commit hash and commit/author date.
- **issues**: issue/PR body, comments, linked spec/design. Cite URL or `#id`
  and date observed.
- **docs**: ADRs, specs, README, glossary, design notes. Cite `path:line` and
  file/observed date.
- **memory**: memory-bank or session notes. Cite `path` and date; memory is
  not proof of current code behavior without code evidence.
- **code**: current behavior evidence. Cite `path:line` read in this task.
- If a command or source is unavailable, record `UNKNOWN` and what was tried.

## Output

```text
# Why: <question / claim>

## Answer
<3-6 sentence direct answer, with labels>

## Evidence
| # | Claim | Label | Source | Locator | Date |
|---|---|---|---|---|---|
| 1 | <claim> | VERIFIED / INFERENCE / UNKNOWN | git / issue / doc / memory / code | `<path:line>` / commit / URL | <YYYY-MM-DD> |

## Timeline / context
- <date or commit>: <what happened> [VERIFIED; source]

## Conflicts and limits
- <source A says X, source B says Y> -> <how resolved or why unknown>

## Unknowns
- UNKNOWN: <gap>; resolve by: <check>

## Sources consulted
- <source + locator + date>
```

## Labels

- `VERIFIED`: directly observed in a file, command, commit, issue or doc read
  in this task; locator is real and checked.
- `INFERENCE`: reasoned from verified facts; state the basis explicitly.
- `UNKNOWN`: evidence not found or unreachable; never present as fact.

## Rules

- Cite source and date on every row. Do not invent commit IDs, issue numbers,
  dates, URLs or quotes.
- Prefer primary sources (git history, issue text, ADR) over summary memory.
- Note conflicts instead of silently choosing one.
- This mode is read-only. Do not edit unless the router explicitly says edit
  after how -> why; the router rule is `how -> why -> edit`.
