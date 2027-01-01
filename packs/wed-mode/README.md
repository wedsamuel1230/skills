# wed-mode pack

A local, MIT-licensed skill pack for Wed. It adds a lightweight manual router
(`wed-mode`), a one-file repo setup skill, supporting discipline skills, an
evidence-labeled explain skill and a promotion-gated Jev decision gate.

- Pack version: `0.1.0` (`VERSION`)
- License: MIT (`LICENSE`)
- Entry skill: `wed-mode` (manual)
- Config file: `docs/agents/wed-config.json`
- Python: `>=3.9` for the stdlib-only support scripts
- Source kind: `local` (`sources.lock.json`; no upstream commit pins)

## Skills

| Skill | Invocation | Purpose |
|---|---|---|
| `wed-mode` | manual | Read principles, match one of seven playbooks, classify L1/L2/L3, route to existing skills, gate dangerous operations |
| `setup-wed-skills` | manual | Inspect the repo, confirm with Wed, write and validate one `docs/agents/wed-config.json` |
| `reflect-wed-skills` | manual | Turn a correction into a regression case with a catching test |
| `meditate-wed-skills` | manual | Weekly audit of skills, memory, contradictions and approval gates |
| `diagnosing-wed-skills` | manual | Diagnose skill misfires from transcript line evidence and output a regression case |
| `explain-wed-skills` | model-invoked | Explain `how` with parallel explorers and `why` with labeled evidence; never invents evidence |
| `jev-decision-gate` | model-invoked | Typed closed decisions through OpenCode Go; advice only, never authorization |

Run `/setup-wed-skills` once per repo, then invoke `/wed-mode` when starting a
task. `wed-mode` is a router, not a mandatory full workflow; the root pipeline
and its stages remain optional.

## Copy-only install

Installation is copy-only. Copy the skill folders under `packs/wed-mode/skills/`
into the target skills directory (or copy the whole pack when you want the
metadata). Do not run `npx`, `skills.sh`, or skill-provided scripts during
install, and do not edit root manifests or root skill folders. Installed
copies are editable copy-first; nothing auto-overwrites local changes and there is no
telemetry.

Copy `pack.json`, `README.md`, `VERSION`, `SCOPE.md`, `.out-of-scope`,
`LICENSE`, `CHANGELOG.md`, `changeset/` and `sources.lock.json` alongside the
skills if the host expects pack metadata.

## Configure once

1. Inspect the repo with `setup-wed-skills`.
2. Confirm the proposed values with Wed: tracker (`version` is `1`), labels
   mapping, docs paths (`adr`, `glossary`, `domain`), model roles (`code`,
   `judgment`, `review` slugs) and dangerous boundaries.
3. Write one file: `docs/agents/wed-config.json`, starting from the canonical
   repo template `templates/wed-config.json`.
4. Validate it with the canonical repo validator:

```bash
python scripts/wed_config.py --validate docs/agents/wed-config.json
```

`setup-wed-skills` is idempotent: an existing config is edited in place with a
diff, not duplicated. Never write a model slug Wed has not confirmed (the
validator rejects `<model>`, `TBD`, `todo`, `placeholder` and blank slugs) and
never store secrets, API keys, tokens or passwords in the config. Other skills
read only this config; they do not create a second one.

## Jev shadow policy

Jev live measurement on 2027-01-01 (`jev-1.16`, OpenCode Go) passed the
promotion gate: **20/20 correct, 0 errors, p95 728 ms, avg cost $0.00001927**;
recorded summary is `evals/results-jev-shadow-2027-01-01.json`. **Auto mode
was enabled on 2027-01-01 by explicit Wed approval**, recorded in
`docs/agents/wed-config.json` `jev_auto` (`enabled: true`, scope
`playbook_pick` + `level_classify`, `approved_by` Wed, `approved_at`
2027-01-01, evidence path above). When enabled, accepted `choice` decisions
for those two points may be applied automatically and reported in one line;
when config is missing/disabled, Jev stays shadow-only and is advice only.
`wed-mode` may use Jev via OpenCode Go only for playbook selection and
L1/L2/L3 classification. Low confidence still goes to Wed; L3 is never
downgraded. Jev never authorizes dangerous operations (install, delete,
purchase, login, publish, register, order, push, remote writes); those
require exact-item confirmation from Wed. Missing, unavailable or ambiguous
Jev output falls back to Wed.

## Validator and eval usage

Shared kit support (repo root):

- Validate a repo config:
  `python scripts/wed_config.py --validate docs/agents/wed-config.json`
- Validate the starter template:
  `python scripts/wed_config.py --validate templates/wed-config.json`
- Show defaults / write a starter:
  `python scripts/wed_config.py --show-defaults`
  and `python scripts/wed_config.py --write-template PATH` (`--force` only
  after Wed confirms replacing an existing file).
- Check the lightweight bootstrap block and index:
  `python scripts/wed_bootstrap.py --check`
- Check regression cases (and run them):
  `python scripts/eval_regressions.py --check`,
  `python scripts/eval_regressions.py --run`
- Check Jev shadow cases (offline):
  `python scripts/eval_jev_shadow.py --check`; `--live` requires a key (PENDING
  without one) and never enables auto mode.
- Repo validator (from the repo root):
  `python scripts/verify.py`
- Static skill eval: `python scripts/eval_skills.py --static`

Jev shadow cases in `evals/jev_shadow_cases.json` are for shadow comparison
only and must not drive automatic actions or authorize anything. These
commands are usage documentation; this pack does not claim they were run as
part of authoring it.

## Layout

```text
packs/wed-mode/
  pack.json, README.md, CHANGELOG.md, VERSION, SCOPE.md, .out-of-scope,
  LICENSE, changeset/0001-initial.md, sources.lock.json
  skills/wed-mode/                  manual entry router
    LICENSE, agents/openai.yaml
    references/principles/index.md
    references/playbooks/*.md       seven playbooks
    references/contracts/*.md       five contracts
    references/bootstrap.md         lightweight session-start block
  skills/setup-wed-skills/          manual config writer
    LICENSE, agents/openai.yaml
  skills/explain-wed-skills/        model-invoked how/why explainer
    LICENSE, agents/openai.yaml
    references/how.md, references/why.md
  skills/reflect-wed-skills/
  skills/meditate-wed-skills/
  skills/diagnosing-wed-skills/
  skills/jev-decision-gate/
```

The config schema/validator (`scripts/wed_config.py`, `templates/wed-config.json`),
the bootstrap printer (`scripts/wed_bootstrap.py`) and the eval helpers live at
the repo root as shared kit support, not inside skill folders.

## Attribution

The principles in this pack are original local writing inspired by MIT-licensed
work in:

- https://github.com/poteto/plugins
- https://github.com/poteto/brainmaxxing
- https://github.com/mattpocock/skills
- https://github.com/obra/superpowers
- https://github.com/addyosmani/agent-skills

This is principles-only inspiration; no upstream files, text or commit pins are
copied. Each skill folder carries its own MIT `LICENSE`.
