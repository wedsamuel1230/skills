# Project Brief

## Goal

Ship a portable `skills` repo that lets another AI install the core engineering skill set and run one fixed pipeline: recover -> discover -> define -> plan -> build -> verify -> learn.

## Constraints

- Platform: omp, Claude Code, and project-local agents.
- Languages: Markdown docs plus one bash install script.
- Dependencies: `uv` for memory-bank scripts; no runtime service.
- Repo is local first. A private remote needs a second confirmation.
- Skill folders are snapshots. Do not edit upstream sources in place.

## Stakeholders

- Wed: owner and operator.
- Another AI or machine: consumer of the kit.

Optional context: `systemPatterns.md` and `techContext.md`. Read them when changing the pipeline or tooling.

## Definition of Done

- [x] 18 core and dependency skill folders are present, each with `SKILL.md`.
- [x] `install.sh` works for omp, Claude Code and project-local targets, including `--payload`.
- [x] `PIPELINE.md` and both playbooks describe the full flow.
- [x] Spec, tickets, plan and TDD card live under `memory-bank/plans/2026-11-30-skill-pipeline/`.
- [x] Memory bank validates and has a SESSION entry with `Verified` evidence.
- [x] `RATING.md` carries the plain-agent rating with the structured pass as an appendix.
- [x] Zip passes `unzip -t` and is handed to Wed.
- [x] Review found no remaining blocker after the fixes.

---
## Lessons Learned
<!-- Append lessons here with format: [P0][LESSON] Description -->

---
*Created: 2026-11-30 | Last Updated: 2026-11-30*
