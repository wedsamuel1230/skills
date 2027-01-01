# Discovery: wed-mode system (2027-01-01)

**Feature:** 2027-01-01-wed-mode-system
**Date:** 2027-01-01
**Sources:** Wed request (2027-01-01) and issue #1 `wedsamuel1230/skills#1` ("Add Jev decision layer via OpenCode Go (jev-decision-gate skill)").

## Problem

The kit ships 21 bundled skills (12 model-invoked, 9 user-invoked) and 11 commands, but it has:

- no task router that matches a task to a playbook and routes to existing skills without copying upstream workflows;
- no explicit invocation axis enforced across skills (user-invoked vs model-invoked);
- no per-repo setup-once config shared by all skills;
- no typed Jev decision layer for playbook pick or L1/L2/L3 classification (issue #1);
- no reflect/meditate/diagnose loop that turns a correction into a regression case or audits skills against memory;
- no skill contract, completion receipts, anti-rationalization table, two-axis review, or convergence comparison;
- no how/why evidence mode with labeled sources;
- no pack packaging (manifest, version, scope, changeset, local lockfile) for the new skills.

## Scope

Deliverables are additive under `packs/wed-mode/` plus supporting kit scripts, templates and evals:

- **7 pack skills** in `packs/wed-mode/skills/`:
  - manual (`disable-model-invocation: true`): `wed-mode`, `setup-wed-skills`, `reflect-wed-skills`, `meditate-wed-skills`, `diagnosing-wed-skills`;
  - model-invoked: `explain-wed-skills`, `jev-decision-gate`.
- **Scripts:** `scripts/wed_config.py`, `scripts/wed_bootstrap.py`, `scripts/eval_regressions.py`, `scripts/eval_jev_shadow.py`.
- **Templates:** `templates/wed-config.json`, `templates/skill-contract.md`, `templates/receipt.json`, `templates/regression-case.json`.
- **Evals:** `evals/jev_shadow_cases.json` (20 labelled cases), `evals/jev_gate/test_jev_decide.py`, `evals/wed_mode/test_wed_scripts.py`, `evals/regressions.json`.
- **Pack metadata:** `packs/wed-mode/pack.json`, `README.md`, `CHANGELOG.md`, `VERSION` (0.1.0), `SCOPE.md`, `.out-of-scope`, `LICENSE`, `changeset/0001-initial.md`, `sources.lock.json` (local content SHA-256, no fabricated upstream SHAs).
- **Integration:** installer/verifier/eval support for pack skills, count/parity updates, root README index + wed-mode entry + Jev shadow status + validator/eval usage (owned by integration, not this artifact set).

## Wed request constraints

- Inspect repo read-only first; L3 works flows plan first; Wed approval before push/publish/delete/register; branch only; batch GitHub writes.
- Learn principles only from poteto (`plugins` pstack, `brainmaxxing`), `mattpocock/skills`, `obra/superpowers`, `addyosmani/agent-skills` (all MIT); never wholesale install; never `npx skills`; copy files only.
- Invocation axis: every skill is user-invoked (orchestrate, human-triggered) or model-invoked (reusable discipline, auto-trigger); a user-invoked skill must not call another user-invoked skill.
- `wed-mode` reads the principles index, matches exactly one of 7 playbooks (PCB review, FYP debug, STT/TTS, competition, repo cleanup, IG audit, generic), copies steps verbatim into todo, and routes to existing skills.
- Jev via OpenCode Go: playbook pick + L1/L2/L3 classify only; confidence thresholds; shadow mode with 20 labelled cases; low confidence escalates to Wed; L3 never downgraded; Jev never authorizes install/delete/purchase/login/publish/register/order/push/remote writes; secrets never in state or commit.
- Light bootstrap: session start injects only the wed-mode index + L1/L2/L3; re-inject after compaction; not a mandatory full workflow; portable block, no false claim of universal host hooks.
- Setup-once config: `setup-wed-skills` writes one `docs/agents/wed-config.json` with tracker, labels, docs/ADR/glossary/domain locations, model roles (code/judgment/review), and dangerous boundaries; all skills read that config.
- Discipline loop: reflect correction -> regression case (`error`, `category`, `rule`, `catching_test`); `meditate-wed-skills` weekly audit with backup, branch, approval-gate checks and report; `diagnosing-wed-skills` reads transcript line evidence and outputs a regression case; skill evals use positive/negative trigger examples and report failures honestly.
- Skill contract fields: trigger, negative scope, invocation type, prerequisites, inputs, output evidence, verdict PASS/FAIL/BLOCKED, dangerous boundary, schedule/stage.
- Verification-before-completion: claim done only with command output/evidence; no evidence = BLOCKED/UNVERIFIED; receipts USED/IMITATED/UNVERIFIED; anti-rationalization table + Red Flags for major skills; converge after implement (compare spec/plan/tasks/code, gaps become tasks); two-axis review Standards + Spec in parallel, Critical blocks progress.
- How/why: architecture explanation with parallel explorers and references templates; why evidence from git/issues/docs/memory labeled verified/inference/unknown with source+date; router rule how -> why -> edit; grill updates GLOSSARY.md + ADR inline per project.
- Packaging: manifest/index, pack README/CHANGELOG/license/version, SCOPE.md + .out-of-scope, changeset, lockfile; editable copy first; no auto-update overwriting local changes; no telemetry; root README index/wed-mode/Jev status/validator+eval usage.
- Levels: L1 build+verify; L2 grill -> plan -> build -> verify; L3 full pipeline with plan gate. Dangerous operations need exact-item Wed confirmation. Cantonese replies, conclusion first, bullets, frank.
- Never claim green unverified; verify validator/eval/router samples/CI honestly.

## Issue #1 constraints (Jev decision layer)

- Goal: use OpenCode Go Jev as a typed decision layer for skills, refine later.
- Jev is a System One decision model, not chat: state + typed questions (choice/score/noul), calibrated probabilities.
- Endpoint: `POST https://opencode.ai/inference/go/systemone/v1/systemone`, Bearer `OPENCODE_API_KEY`, models `jev-1.16` / `jev-1.14`, free output, 64K context.
- Skill text alone cannot call Jev; an execution layer is required (stdlib script).
- Issue plan: canonical `jev-decision-gate` skill; zero-dep script, key from env only and never in repo; other skills reference decision points only; shadow mode with 20 labelled cases measuring accuracy/latency/cost before auto; fallback Go Jev -> Console Jev -> main LLM -> human; mock never for real decisions; secrets never in state; hash-only audit.
- Starting thresholds: noul >= 0.7 yes / <= 0.3 no / middle escalate; choice 0.75; score 0.65; dangerous auto-allow P(safe) >= 0.95 as advice only.
- Ranked issue use cases (1-6) are narrowed by the approved M2 plan to playbook pick and L1/L2/L3 classify; dangerous ops remain fail-closed advice only with `authorizes: false`.

## Current state (baseline recorded before implementation)

- Branch `feat/wed-mode-system` created from `main` at `c47c2ab` (local only; no push).
- Existing bundle: 21 skills (12 model-invoked / 9 user-invoked), 11 commands, plugin version 0.4.0; descriptions total 4,946/5,000 chars.
- Counts/parity are pinned in `install.py`, `scripts/verify.py`, `scripts/eval_skills.py`, `scripts/sync-skills.py`, `scripts/verify_docs.py` and docs metrics.
- Pre-existing untracked Jev drafts (kept as M2 start): `jev-decision-gate/`, `scripts/eval_jev_shadow.py`, `evals/jev_shadow_cases.json`, `evals/jev_gate/`.
- Baseline `python scripts/verify.py` before implementation: 448 passed, 1 failed — pre-existing Windows Bash path bug in the PCB numbers eval (`/bin/bash: ...evalseval-pcb-numbers.sh` path mangling).
- Baseline Jev draft checks before implementation: `python -m unittest discover -s evals/jev_gate` 22/22 passed; `python scripts/eval_jev_shadow.py --check` reported 20 cases valid; `--live` exited 2 PENDING because no `OPENCODE_API_KEY` or `OPENCODE_GO_API_KEY` is set.
- Known gaps: no wed-mode/router/config/diagnose; `/setup` not enforced by `/pipeline`; repo ADR immutability vs `domain-modeling` ADR-FORMAT conflict; stale counts in `PIPELINE.md`, `README.payload.md` ("ten commands"), `HANDOVER.md` (17 skills/10 commands), `memory-bank/projectbrief.md` (17 skills), `.omp/skills/verify-skills-kit/SKILL.md` (18 skills/10 commands/uv).

## Approved decisions (plan gate)

- Keep the 4 Jev untracked drafts as the M2 starting point (no deletion without exact confirmation).
- Open local branch `feat/wed-mode-system` from `main`; M0-M4 local commits only; no push/PR/GitHub writes/remote CI until exact confirmation.
- Additive pack layout `packs/wed-mode/` with the 7 skills listed above; root manifests, verifier, installer, README, docs metrics, `sources.json`, `overrides/descriptions.json`, and root skill folders are updated only by the integration milestone, not by pack-authoring workers.
- Live Jev shadow needs `OPENCODE_API_KEY` (or approved access to local OpenCode auth, currently without an opencode-go key); without it the run stays PENDING and auto mode stays disabled.

## Unknowns and research questions

| # | Question | Owner | Status |
|---|---|---|---|
| 1 | Can the live Jev shadow run execute with a key + Wed approval? | Wed / Main | parked (no key in env on 2027-01-01) |
| 2 | Exact verifier/installer changes for pack skill counts and parity | Integration / Main | open (M4-04) |
| 3 | Repo ADR immutability vs domain-modeling ADR-FORMAT wording | Main | open (M4-02; proposal: repo uses immutable + superseded) |
| 4 | Root README index/wed-mode entry/Jev status/validator usage | Integration / Main | open (M4-04) |

## Exit checklist

- [x] Scope, constraints, sources and baseline facts recorded.
- [x] Approved plan-gate decisions recorded.
- [ ] Unknowns resolved or parked with owner at convergence.
- [ ] Live Jev evidence recorded only after a real run; otherwise stays PENDING.
