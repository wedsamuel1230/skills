# Tickets: Portable Skills Kit

Work the frontier: any ticket whose blockers are done.

## 01 Repo skeleton and skill snapshot

**Blocked by:** None (can start immediately)
**Status:** done

- [x] Repo exists at `project/ai-related/skills`.
- [x] 18 core and dependency skill folders exist at the root, each with `SKILL.md`.
- [x] No upstream skill file is modified.
- [x] `MANIFEST.md` lists each skill, its stage and its source.

## 02 Install script and bootstrap docs

**Blocked by:** 01
**Status:** done

- [x] `install.sh` supports `omp`, `claude`, `project` and `all`.
- [x] `--dry-run` prints the destinations without writing.
- [x] `--dest` overrides the project-local path.
- [x] `bash -n install.sh` passes.
- [x] `README.md` and `AGENTS.md` give the install sequence and the non-negotiables.

## 03 Pipeline, playbooks and plan artifacts

**Blocked by:** 01
**Status:** done

- [x] `PIPELINE.md` names stages 0-6, each with a skill, artifact and gate.
- [x] `single-session.md` fits work that closes in one context.
- [x] `multi-session.md` covers Recover, Discover, Define, Plan, fresh-context Build, Verify and Learn.
- [x] `spec.md`, `tickets.md`, `plan.md` and `tdd.md` exist under `memory-bank/plans/2026-11-30-skill-pipeline/`.
- [x] Both playbooks state where artifacts live and when to stop.

## 04 Recover and Learn

**Blocked by:** 01
**Status:** done

- [x] `memory-bank/` has projectbrief, activeContext, SESSION, master-plan, logs, archive and plans.
- [x] `validate_memory_bank.py` passes.
- [x] `activeContext.md` states the current task, pending items and recovery instructions.
- [x] `SESSION.md` has one dated entry with `Verified` evidence.
- [x] The plan folder sits under `memory-bank/plans/`.

## 05 Rating and independent rescore

**Blocked by:** 02, 03
**Status:** done

- [x] `RATING-EVIDENCE.md` cites the artifacts behind each claim.
- [x] `RATING.md` scores both single-session and multi-session contexts on the six dimensions.
- [x] An independent fresh-context pass rescores the same evidence.
- [x] `RATING.md` states the grade, confidence, deciding dimension and one risk per context.
- [x] No score is justified by the author's reputation.

## 06 Package, review and handover

**Blocked by:** 02, 03, 04, 05
**Status:** done

- [x] `git init` and one commit exist.
- [x] `unzip -t` passes on the zip.
- [x] The zip contains docs, 18 skills, memory-bank plans and the HTML page.
- [x] A review pass finds no broken install path, stale path or false claim.
- [x] The zip path is reported to Wed.
- [x] A private remote is created only after a second confirmation.

## 07 Discovery and research artifact

**Blocked by:** 01
**Status:** done

- [x] `discovery.md` exists as a Discover-stage template: problem, users, constraints, current state, unknowns with owners, desk-research plan, alternatives, decision log, exit checklist; under 80 lines.
- [x] `research/agent-viability-2026-11-30.md` exists with question, method, sources table, numbered findings, proposed file set, phase rename rationale, gaps, P0/P1/P2 recommendations, confidence and open questions.
- [x] Every research claim carries a URL or an explicit `[INFERENCE]`.

## 08 Risk, principles and verification artifacts

**Blocked by:** 01
**Status:** done

- [x] `principles.md` lists 6-8 non-negotiables, each with a check.
- [x] `risks.md` is a RAID-lite table with likelihood, impact, mitigation, detection, owner, status, plus assumptions, issues and dependencies; under 60 lines.
- [x] `verification.md` has a traceability table (requirement, ticket, check, evidence, status), an acceptance checklist and a `features.json` example with `passes: false`; under 80 lines.

## 09 Phase rename and pipeline update

**Blocked by:** 07, 08
**Status:** done

- [x] `PIPELINE.md` uses Recover -> Discover -> Define -> Plan -> Build -> Verify -> Learn, with a one-line old-name mapping; under 160 lines.
- [x] Discover detail: grill first, then research from primary sources into `research/`; no speculation.
- [x] Verify detail: `code-review` plus acceptance audit against `verification.md`; full suite once.
- [x] Both playbooks, `README.md` and `MANIFEST.md` use the new names; README and MANIFEST list 18 skills.

## 10 Independent review of the redesign

**Blocked by:** 09
**Status:** done

- [x] A fresh-context reviewer checks the redesign against `verification.md` acceptance rows.
- [x] Every requirement row shows a check and recorded evidence.
- [x] Findings are fixed or recorded before the redesign is called done.

## Frontier

Start with 01 and 04. 02 and 03 follow 01. 05 follows 02 and 03. 07 and 08 follow 01; 09 follows 07 and 08; 10 follows 09. 06 is last.

## 11 A-grade hardening

**Blocked by:** 06
**Status:** done

- [x] `install.sh --payload DIR` copies PIPELINE, templates and commands.
- [x] `/converge` writes `convergence.md`; Verify requires `Status: converged`.
- [x] Static trigger matrix runs in `scripts/eval-skills.sh` and `verify.sh`.
- [x] Optional `systemPatterns.md` and `techContext.md` added.
- [x] 47+ checks pass, including F9/F10.
