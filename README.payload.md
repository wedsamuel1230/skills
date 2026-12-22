# skills payload

This repo was scaffolded by the `skills` kit. It contains the pipeline, commands, templates, cross-platform scripts and a working memory bank.

Python >= 3.9 is required for the scripts. They use only the standard library; no `uv` and no network access are required for local checks.

## What is here

| Path | What it is |
|---|---|
| `PIPELINE.md` | Seven stages and gates |
| `RULES.kit.md` | Hard-rule layer to merge into your `RULES.md` |
| `AGENTS.kit.md` | Slim bootstrap to merge into your `AGENTS.md` |
| `templates/` | Blank discovery, spec, tickets, plan, principles, risks, verification, convergence, features, TDD, AGENTS and `verify-app.md` files |
| `scripts/verify_feature.py` | Runs a feature's `features.json` gates; fails closed on pending, missing or blank gates |
| `scripts/verify-feature.sh` | Compatibility wrapper around `verify_feature.py` |
| `scripts/eval_skills.py` | Static coverage, deterministic outcome and opt-in live eval runner |
| `scripts/eval-skills.sh` | Compatibility wrapper around `eval_skills.py` |
| `scripts/new_verification_skill.py` | Generates `verify-<app>/SKILL.md` from `templates/verify-app.md` |
| `evals/` | Trigger cases (17 skills), outcome cases and recorded results |
| `memory-bank/` | Valid bank skeleton: projectbrief, activeContext, SESSION, master-plan, logs, archive, plans |
| `.agents/skills/` | The 17 bundled skill folders used by this payload |
| `.opencode/commands/` | Ten commands: pipeline, setup, recover, discover, define, plan, build, verify, converge, learn |
| `MANIFEST.md` | Skill inventory |

The payload's checks cover the feature gate, the static/outcome evals and the verification-skill generator. The repository-wide single sensor (`scripts/verify.py`) lives in the kit repo; copy it or run it from the kit checkout if you want the full kit check list.

## Use

```bash
python scripts/verify_feature.py memory-bank/plans/<feature>
python scripts/eval_skills.py --static
python scripts/eval_skills.py --outcome
python scripts/new_verification_skill.py --help
```

Inside your agent:

```text
/pipeline
/setup
```

Optional commands:

```bash
python scripts/eval_skills.py --live   # opt-in paid 3-trial run; parked by default
```

The static and outcome evals need no network. The live run is not part of this payload's verification and was not performed in this increment.
