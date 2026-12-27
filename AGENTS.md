# Agent bootstrap

This repo is a portable skill kit, not an application.

`RULES.md` is the always-on hard-rule layer. `PIPELINE.md` holds stage procedure.

## Default on open

Read `RULES.md`. Fast path: read `memory-bank/activeContext.md` and `memory-bank/SESSION-INDEX.md`, then only the latest `SESSION.md` entry. Full Recover order is in `PIPELINE.md` (projectbrief -> activeContext -> SESSION-INDEX -> latest SESSION entry -> master-plan). Read `PIPELINE.md` only when a stage gate is unclear. Read plan artifacts only for the active feature.

## Install in three steps

1. Copy the skills and commands with the copy-only installer:
   - `python install.py --target omp|claude|codex|antigravity|project|all`
   - `./install.sh --target ...` (bash wrapper)
   - `.\install.ps1 --target ...` (PowerShell wrapper)
   - `--payload DIR` copies the kit (PIPELINE, templates, scripts, evals, commands, bank); `--dry-run` previews.
2. In the target repo, run `/setup` once.
3. Initialize `memory-bank/` or copy the plan folder from this repo.

## Route

| Situation | Flow |
|---|---|
| Start or resume | `/pipeline` |
| One context, closes today | [single-session.md](single-session.md) |
| Many tickets or sessions | [multi-session.md](multi-session.md) |
| Too foggy to scope | `grilling` -> `to-spec` -> `/pipeline` |
| Incoming bug or request | `triage` -> `implement` |

Commands: `/pipeline`, `/recover`, `/discover`, `/define`, `/plan`, `/build`, `/verify`, `/converge`, `/learn`, `/setup`. Playbooks at repo root: `single-session.md` and `multi-session.md`.

## Boundaries

- Copy-only installs; never run skill-provided scripts or `npx`/`skills.sh`.
- Do not edit root skill folders in place; local descriptions only via `overrides/descriptions.json`.
- No remote push without Wed's confirmation.
- Non-negotiables, done criteria and artifact paths: see `RULES.md`.
