# Tech Context

Optional context. Read when installing or changing tooling.

## Harnesses

- omp: `~/.omp/agent/skills`, project commands in `.opencode/commands/`.
- Claude Code: `~/.claude/skills`, project commands in `.claude/commands/`.
- Project-local agents: `.agents/skills` via `install.sh --target project`.

## Tooling

- Bash 5 for `install.sh`, `scripts/verify.sh`, `scripts/eval-skills.sh`.
- Python 3 for the feature-gate runner and the trigger matrix.
- `uv` for the memory-bank scripts (`init`, `validate`, `archive`, `sync`, `distill`).
- Node 20+ only for the optional `answer-me-with-html` page.

## Constraints

- No service, database or embeddings.
- Skills are snapshots; refresh from upstream.
- The zip excludes `.git`; the repo keeps history.
- A private remote is created only after the owner confirms.

## Verify

```bash
./scripts/verify.sh
./scripts/eval-skills.sh
```
