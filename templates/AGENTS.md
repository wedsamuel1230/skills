# Agent bootstrap

This project uses the `skills` pipeline. If the kit payload supplied `RULES.kit.md`, read it: it holds the always-on hard rules. Otherwise treat the minimal rules below as binding. Read `PIPELINE.md` for stages.

## Default on open

Fast path: read `RULES.kit.md` (when present), `memory-bank/activeContext.md` and `memory-bank/SESSION-INDEX.md`, then only the latest `memory-bank/SESSION.md` entry. Read plan artifacts only for the active feature. Read `PIPELINE.md` only when a stage gate is unclear.

Light wed-mode bootstrap: on session start and after compaction inject only the wed-mode index and L1/L2/L3 lines (from `.agents/skills/wed-mode/references/principles/index.md` or `packs/wed-mode/skills/wed-mode/references/principles/index.md`); not the full workflow.

## Commands

If `.opencode/commands/` or `.claude/commands/` exists: `/pipeline`, `/recover`, `/discover`, `/define`, `/plan`, `/build`, `/verify`, `/converge`, `/learn`, `/setup`, `/easyeda`, `/wed`. Run `/setup` once before the pipeline and `setup-wed-skills` once for `docs/agents/wed-config.json`.

## Route

- One context, closes today: `single-session.md` at repo root (when present).
- Many tickets or sessions: `multi-session.md` at repo root (when present).
- Otherwise follow `PIPELINE.md`.

## Plan templates

Copy `templates/` into `memory-bank/plans/<date>-<feature>/` and fill only the files the work needs. For apps with a runtime surface, generate `verify-<app>` with `python scripts/new_verification_skill.py <app>`.

## Minimal rules (use when `RULES.kit.md` is absent)

- One stage, one owner, one gate; artifacts under `memory-bank/plans/<date>-<feature>/`; gates fail closed.
- Read `activeContext.md` and `SESSION.md` on open; write `activeContext.md` before compaction.
- Stages 1-3 share one context; Build uses one fresh context per ticket; Verify requires a fresh-context reviewer against an exact commit SHA plus an acceptance audit.
- Never say done without naming the check and its result; never flip a status without recorded output.
- Copy playbook steps verbatim into the todo; record omitted steps as `Skipped in <harness>: <step>. <reason>.`
- Learn ladder: architecture -> types -> lint -> test -> docs; every new check must fail on the old bug; prune stale notes; record `Decision / Rejected / Why`.
- Copy-only installs; never run skill-provided scripts or `npx`/`skills.sh`; parked live questions are not verified.
- No push or publication without the owner's confirmation.
- User-invoked skills never call another user-invoked skill; Jev only advises playbook + L1/L2/L3 and never authorizes dangerous ops; L3 is never downgraded; no evidence = BLOCKED/UNVERIFIED.
