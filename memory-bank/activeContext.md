# Active Context

## Agent Context

This repo is a portable snapshot of the core engineering skills plus a pipeline. It is not an application. The skill folders at the root are copies from `~/.omp/agent/skills`; treat them as read-only snapshots. Plans, specs, tickets and TDD cards live under `memory-bank/plans/`. The install script targets omp, Claude Code and project-local agents.

## Current Task

Collect the plain-agent rating, reconcile it with the structured pass, update the page, ask the reviewer to re-check F6, then zip and hand over. The first commit is `1c7fbd68224fb6fb6a82cb4096162c6e58206051`.

## Pending

- [x] Run `bash -n install.sh` and a temp-HOME install check.
- [x] Validate the memory bank.
- [x] Collect the structured and verifier ratings; write `RATING.md`.
- [x] `git init` and the first commit.
- [x] Collect two plain-agent ratings and make them the headline.
- [ ] Patch the HTML page with commands, S grade, comparison and the plain rating.
- [ ] Re-run `scripts/verify.sh` after the last edit.
- [ ] Collect the third plain-agent rating and update the headline.
- [ ] Zip and verify with `unzip -t`.
- [ ] Ask the reviewer to re-check F6 and fix any remaining finding.
- [ ] Ask Wed before creating or pushing a private GitHub remote.

## Recovery Instructions

Read `PIPELINE.md`, then `memory-bank/plans/2026-11-30-skill-pipeline/plan.md` and `tickets.md`. Check the frontier in `tickets.md`. Run `./install.sh --target omp --dry-run` to confirm the skill list. Continue from the first unchecked pending item. Do not recreate the memory bank or re-copy the skills.

---
*Last Updated: 2026-11-30*
