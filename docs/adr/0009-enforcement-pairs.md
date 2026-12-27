# ADR 0009: Each mistake class gets a gate, or a recorded reason for having none

**Status:** Accepted (2026-12-05)

## Context

A pstack-derived practice (`/correct`) turns a recurring mistake into a deterministic check at the
highest level that works: architecture, then types, then a lint whose error names the fix, then a test,
and documentation last. The rule only pays off if the gate is proven against a real past mistake;
otherwise it becomes another rule nobody can falsify.

This kit already carries one computational sensor, `scripts/verify.sh` (ADR 0003). Its commit history
holds three candidate mistake classes. Each was swept on 2026-12-05, and only observed classes are
listed.

## Decision

| Class | Dated instance | Gate | Proven? |
|---|---|---|---|
| Verification not reproducible for a fresh consumer | `d803df2` (2026-11-30): `memory-bank/archive/.gitkeep` and a per-skill `LICENSE` were missing until this commit | `scripts/verify.sh` check 4 (memory-bank validation) and the temp-HOME install probe | Yes: at `d803df2^` the gate reports `37 passed, 1 failed` (`memory bank validation`); at HEAD `66 passed, 0 failed` |
| A hand-written count drifts from the artifact | `98d240e` (2026-11-30): artifact size `223 KB`, `9 templates`, `9 commands` became `238 KB`, `11`, `10` | Three-way count parity: `install.sh` `SKILLS` array, on-disk `SKILL.md` count, `MANIFEST.md` rows; plus `features.json` F4 | Yes at the parity level; the KB and template numbers inside dated `SESSION` entries are historical record and deliberately ungated |
| A doc names a path the tree does not have | none found: all 18 commits swept for concrete `.md`/`.sh`/`.py`/`.json` claims in backticks; every one resolves, allowing `memory-bank/`-relative resolution | — | Not added. A check written for it (`NOTICE` backtick paths must exist) was tested against `d803df2^`, where it passed, so it was removed rather than shipped unproven |

Rules that follow:

- The second occurrence of a class becomes a check in the same change, not another note.
- A new check must be demonstrated failing on the real past mistake before it lands.
- A class with no check carries a written reason here; silence is not a decision.
- Fix at the highest level that works: architecture, types, lint, test, then docs. Docs come last
  because nothing fails when they are skipped.

## Consequences

- The gate earns its runtime instead of accumulating speculative checks.
- Review output changes shape: "find the check we can ratchet" replaces "add a note".
- A class that recurs after this ADR requires a new ADR entry and a new gate, or an explicit exception.
- The `SESSION` prose numbers stay honest by discipline, not by automation; a reviewer who spots
  drift fixes the entry and supersedes it.

## Links

- `scripts/verify.py` (formerly `scripts/verify.sh`)
- `RULES.md` (review by artifact; a repeat becomes a check)
- `.omp/skills/verify-skills-kit/SKILL.md`
- pstack `/correct`: <https://github.com/cursor/plugins/blob/main/pstack/skills/correct/SKILL.md>
