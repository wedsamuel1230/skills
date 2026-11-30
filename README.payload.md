# skills payload

This repo was scaffolded by the `skills` kit. It contains the pipeline, commands, templates, scripts and a working memory bank.

## What is here

| Path | What it is |
|---|---|
| `PIPELINE.md` | Seven stages and gates |
| `AGENTS.kit.md` | Bootstrap to merge into your `AGENTS.md` |
| `templates/` | Blank discovery, spec, tickets, plan, principles, risks, verification, convergence, features, TDD and AGENTS files |
| `scripts/verify-feature.sh` | Runs a feature's `features.json` gates |
| `scripts/eval-skills.sh` | Static trigger matrix |
| `evals/` | Cases and the recorded behavioural result |
| `memory-bank/` | Valid bank skeleton: projectbrief, activeContext, SESSION, master-plan, logs, archive, plans |
| `.agents/skills/` | The 18 skill folders used by this payload |
| `.opencode/commands/` | Ten commands: pipeline, setup, recover, discover, define, plan, build, verify, converge, learn |
| `MANIFEST.md` | Skill inventory |

## Use

```bash
/pipeline
/setup
./scripts/verify-feature.sh memory-bank/plans/<feature>
./scripts/eval-skills.sh
```

The kit repo also ships `install.sh`, CI and the full `verify.sh`; those are not part of this payload.
