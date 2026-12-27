# Notices and provenance

This repo bundles unmodified skill snapshots. The root `LICENSE` covers the original documentation and scripts only; each bundled skill keeps its upstream terms.

## Bundled skills

| Skill | Source | Licence |
|---|---|---|
| grilling, grill-with-docs, domain-modeling, to-spec, to-tickets, implement, implement-spec, tdd, code-review, retro, handoff, setup-matt-pocock-skills | https://github.com/mattpocock/skills | MIT |
| research, triage, codebase-design, writing-for-agents | https://github.com/mattpocock/skills | MIT |
| writing-plans | https://github.com/obra/superpowers | MIT |
| memory-bank-management | https://github.com/wedsamuel1230/hook (`.agents/skills/memory-bank-management`) | MIT; see `memory-bank-management/LICENSE` |
| easyeda-api | https://github.com/easyeda/easyeda-api-skill (`v2.0.1` release zip) | MIT |
| easyeda-format | https://github.com/easyeda/easyeda-format-skill (`v2026-12-24` release zip, `skill_en`) | Apache-2.0; see `easyeda-format/LICENSE` |
| easyeda-agent | https://github.com/zhoushoujianwork/easyeda-agent (`.agents/skills/easyeda-agent`, `v1.27.0`) | MIT; see `easyeda-agent/LICENSE` |
| pcb-layout-design | https://github.com/zhbi98/pcb-layout-design (repo root) | per upstream repo |

## Upstream licences

- Matt Pocock skills: MIT, https://github.com/mattpocock/skills/blob/main/LICENSE
- Anthropic Agent Skills format and examples: Apache 2.0 (many), https://github.com/anthropics/skills
- Superpowers: MIT, https://github.com/obra/superpowers

## Changes

The snapshots are copied as installed at `~/.omp/agent/skills` on 2026-11-30. No upstream skill body was edited. The kit adds its own docs, commands, ADRs, memory bank, scripts and templates.

If you redistribute this repo, keep this file and the upstream notices with the skills.
