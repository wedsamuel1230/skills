# Portable Skills Kit: Implementation Plan

> **For agentic workers:** use `tdd` for behaviour changes and the ticket frontier for order. This plan is documentation and handover work; the checks are commands, not unit tests.

**Goal:** Ship a self-contained `skills` repo and zip that another AI can install and run without replaying this session.

**Architecture:** Skill snapshots at the repo root, one pipeline document, two playbooks, an install script, and a real memory bank whose `plans/` folder holds the spec, tickets, plan and TDD card.

**Spec:** `memory-bank/plans/2026-11-30-skill-pipeline/spec.md`

**Redesign (2026-11-30):** stages renamed to Recover -> Discover -> Define -> Plan -> Build -> Verify -> Learn; the plan folder also carries `discovery.md`, `principles.md`, `risks.md`, `verification.md` and `research/`. See tickets 07-10 in `tickets.md`; done is checked in `verification.md`.

## Global Constraints

- Repo path: `project/ai-related/skills` under the owner's home.
- Core set: 18 skills, no upstream edits.
- No push without a second confirmation.
- Every completion claim names a command and its result.

## Task 1: Repo and snapshot

**Files:** `grilling/`, `grill-with-docs/`, `domain-modeling/`, `to-spec/`, `to-tickets/`, `implement/`, `implement-spec/`, `tdd/`, `code-review/`, `retro/`, `handoff/`, `memory-bank-management/`, `setup-matt-pocock-skills/`, `writing-plans/`, `research/`, `triage/`, `codebase-design/`, `writing-for-agents/`

- [x] Copy the 18 skill folders from `~/.omp/agent/skills/`.
- [x] Check each folder has `SKILL.md`: `find . -maxdepth 2 -name SKILL.md | wc -l` returns 18.
- [x] Write `MANIFEST.md`.

## Task 2: Install script and bootstrap

**Files:** `install.sh`, `README.md`, `AGENTS.md`

- [x] Implement `--target omp|claude|project|all`, `--dest`, `--dry-run`, `--force`.
- [x] Run `bash -n install.sh`.
- [x] Run a dry-run and confirm 18 names.
- [x] Run a real install into `$(mktemp -d)` and count 18 `SKILL.md` files.

## Task 3: Pipeline and playbooks

**Files:** `PIPELINE.md`, `memory-bank/plans/2026-11-30-skill-pipeline/single-session.md`, `multi-session.md`

- [x] Stage table covers 0-6, each with skill, artifact and gate.
- [x] Single-session playbook skips spec/tickets unless the change needs them.
- [x] Multi-session playbook covers Recover, Discover, Define, Plan, fresh-context Build, Verify and Learn.
- [x] Both point to `memory-bank/plans/<feature>/` for artifacts.

## Task 4: Memory bank

**Files:** `memory-bank/*`

- [x] Fill `projectbrief.md`, `activeContext.md`, `SESSION.md`, `master-plan.md`.
- [x] Run `uv run memory-bank-management/scripts/validate_memory_bank.py .`.
- [x] On-end: write `logs/2026-11-30.md` and a SESSION entry with `Verified`.

## Task 5: Rating

**Files:** `RATING-EVIDENCE.md`, `RATING.md`

- [x] Collect evidence with paths and claims.
- [x] Score single-session and multi-session contexts separately.
- [x] Run one independent fresh-context rescore.
- [x] Report grade, confidence, deciding dimension and one risk per context.

## Task 6: Package and review

**Files:** `../skills-2026-11-30.zip`

- [ ] `git init`, add, commit.
- [ ] `ditto -c -k --keepParent skills skills-2026-11-30.zip` from the parent.
- [ ] `unzip -t` passes.
- [ ] Review the install path, links and claims.
- [ ] Ask before creating a private remote.

## Self-review

- Spec coverage: stories 1-10 map to tasks 1-6.
- Type consistency: paths in README, AGENTS, PIPELINE and install script match.
- Proportion: the plan stays shorter than the artifacts it builds.
