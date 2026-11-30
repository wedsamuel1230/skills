# Spec: Portable Skills Kit

**Date:** 2026-11-30
**Status:** ready-for-agent
**Owner:** Wed

## Problem Statement

Wed's engineering workflow is spread across 18 installed skills, memory-bank rules, and decisions made in earlier sessions. Another AI cannot tell which skills to install, what order to run them in, how single-session work differs from multi-session work, or where plans, specs, tickets, risks, verification and research notes belong.

## Solution

A git repo named `skills` at `project/ai-related/skills`. It contains:

- a snapshot of the core skill set;
- one fixed pipeline: recover -> discover -> define -> plan -> build -> verify -> learn;
- a single-session and a multi-session playbook;
- an install script for omp, Claude Code and project-local agents;
- spec, ticket, plan, discovery, principles, risks, verification and TDD templates under `memory-bank/plans/`;
- research findings under `memory-bank/plans/.../research/`, every claim with a URL;
- a zip for handover.

## User Stories

1. As Wed, I want one repo that holds the core skill set, so that another machine or agent can install it without hunting through sessions.
2. As another AI, I want an `AGENTS.md` bootstrap, so that I know what to read and install first.
3. As another AI, I want one pipeline with named stages and gates, so that I do not invent a different order.
4. As Wed, I want a single-session playbook, so that small changes do not carry multi-session ceremony.
5. As Wed, I want a multi-session playbook, so that a long build survives context loss.
6. As another AI, I want spec, ticket, plan and TDD templates in `memory-bank/plans/`, so that every long task starts from the same shape.
7. As another AI, I want an install script that targets omp, Claude Code or a project-local skills directory, so that one repo serves several harnesses.
8. As Wed, I want the memory bank initialized in the repo, so that the next session can resume from `activeContext.md`.
9. As Wed, I want a rating of the workflow in single-session and multi-session contexts, so that I know where it is weak.
10. As Wed, I want a zip of the repo, so that I can hand it over without a git remote.

## Implementation Decisions

- Repo location: `project/ai-related/skills` under the owner's home.
- Repo name: `skills`; skill folders live at the repo root.
- Core set (18): grilling, grill-with-docs, domain-modeling, to-spec, to-tickets, implement, implement-spec, tdd, code-review, retro, handoff, memory-bank-management, setup-matt-pocock-skills, writing-plans, research, triage, codebase-design, writing-for-agents.
- Skill folders are copies, not symlinks. The repo is a snapshot.
- `install.sh` supports `--target omp|claude|project|all`, `--dest`, `--dry-run`.
- `memory-bank/plans/2026-11-30-skill-pipeline/` holds this spec, tickets, plan, TDD card, both playbooks, `discovery.md`, `principles.md`, `risks.md`, `verification.md` and `research/`.
- Stage names are Recover -> Discover -> Define -> Plan -> Build -> Verify -> Learn; `PIPELINE.md` keeps a one-line mapping from the old names.
- The memory bank is initialized with `memory-bank-management/scripts/init_memory_bank.py`.
- Upstream skills are not edited.
- A private GitHub remote is created only after a second confirmation.
- The zip sits beside the repo, not inside it.

## Testing Decisions

- `bash -n install.sh` passes.
- A dry-run install lists 18 skill directories.
- A real install into a temp `HOME` creates 18 directories, each with `SKILL.md`.
- `uv run memory-bank-management/scripts/validate_memory_bank.py .` passes.
- `unzip -t` reports no errors, and `unzip -l` shows the docs, skills, memory bank and page.
- The rating is checked by an independent fresh-context pass against `RATING-EVIDENCE.md`.
- No test asserts prose or file counts that do not affect use.

## Out of Scope

- Bundling all 388 installed skills.
- Pushing to GitHub without explicit confirmation.
- Editing upstream skill sources.
- Auto-installing Node, uv or agent harnesses.
- A web service, database or embeddings.

## Further Notes

- Matt Pocock skills are MIT; keep their frontmatter and source notices.
- `memory-bank-management` is bundled as installed from `wedsamuel1230/hook`.
- The rendered explainer is `pages/skills-pipeline.html`.
