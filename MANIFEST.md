# Skill manifest

Snapshot date: 2026-11-30; EasyEDA skills added 2026-12-26. Source: `~/.omp/agent/skills` unless noted. 22 skills.

Stages: 0 Recover, 1 Discover, 2 Define, 3 Plan, 4 Build, 5 Verify, 6 Learn. Cross-stage roles: Setup, Intake, Boundary, Cross-stage.

| Skill | Stage | Source | Purpose |
|---|---|---|---|
| `grilling` | 1 Discover | Matt Pocock, MIT | Relentless decision-frontier interview |
| `grill-with-docs` | 1 Discover | Matt Pocock, MIT | Grilling plus glossary and ADR trail |
| `domain-modeling` | 1 Discover | Matt Pocock, MIT | Sharpen terms, write GLOSSARY and ADRs |
| `research` | 1 Discover | Upstream per `SKILL.md` | Desk research from primary sources, cited findings |
| `to-spec` | 2 Define | Matt Pocock, MIT | Synthesize the conversation into a spec |
| `writing-plans` | 2 Define (optional) | Superpowers, MIT | Exact implementation plan for an executor |
| `to-tickets` | 3 Plan | Matt Pocock, MIT | Vertical slices with blocking edges |
| `implement` | 4 Build | Matt Pocock, MIT | One ticket, TDD, review, commit |
| `implement-spec` | 4 Build | Matt Pocock, MIT | Whole ticket graph on an integration branch |
| `tdd` | 4 Build | Matt Pocock, MIT | Red-green-refactor at a seam |
| `code-review` | 5 Verify | Matt Pocock, MIT | Standards + Spec, parallel subagents |
| `retro` | 6 Learn | Matt Pocock, MIT | Improve the agent environment |
| `handoff` | Boundary | Matt Pocock, MIT | Portable handoff to a fresh agent |
| `memory-bank-management` | 0 and 6 | `wedsamuel1230/hook` | Cross-session memory bank |
| `setup-matt-pocock-skills` | Setup | Matt Pocock, MIT | Per-repo tracker, labels, domain docs |
| `triage` | Intake | Upstream per `SKILL.md` | Categorize incoming bugs and requests into agent-ready briefs |
| `codebase-design` | Cross-stage | Upstream per `SKILL.md` | Module interfaces, seams, deep modules |
| `writing-for-agents` | Cross-stage | Upstream per `SKILL.md` | Write skills and agent instructions that hold up |
| `easyeda-api` | Reference | easyeda/easyeda-api-skill v2.0.1, MIT | EasyEDA Pro extension API reference and API knowledge |
| `easyeda-format` | Reference | easyeda/easyeda-format-skill v2026-12-24, Apache-2.0 | Offline EasyEDA format generation, schemas and validator |
| `easyeda-agent` | Reference | zhoushoujianwork/easyeda-agent v1.27.0, MIT | EasyEDA Pro decision layer: requirements, rules, verification |
| `pcb-layout-design` | Reference | zhbi98/pcb-layout-design, main | PCB placement, routing and review rules |

Old stage names (Memory load, Grill, Spec, Tickets, Implement, Review, Memory write-back) map one-to-one onto the new names; see `PIPELINE.md`.

`writing-plans` is optional: it requires the unbundled `superpowers:*` skills and writes `docs/superpowers/plans/`. The kit's `/plan` command writes the authoritative copy to `memory-bank/plans/`.

## Not bundled

| Skill | Why |
|---|---|
| `answer-me-with-html` | Presentation layer, not part of the engineering chain |
| `ask-matt` | Router; useful as a reference, but the pipeline is fixed here |
| `wayfinder` | The foggy-effort router; install it separately when one session cannot hold the map |

## Refresh

Run `python3 scripts/sync-skills.py`, then `./scripts/verify.sh`. The weekly `sync-skills` workflow does both and commits when the tree changed. Do not edit a bundled skill in place; update `sources.json` when a skill moves upstream.
