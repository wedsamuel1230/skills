# Open-source comparison: what the best skill repos do well

**Date:** 2026-11-30
**Question:** How does this kit compare with the leading open-source agent-skill repos, and what should it borrow to reach S grade?
**Method:** Read each repo's README and primary docs. Compare on distribution, process, verification, memory, context economy and evaluation.

## Sources

| Repo | URL | License | What it is |
|---|---|---|---|
| mattpocock/skills | https://github.com/mattpocock/skills | MIT | Small, composable engineering skills with a router |
| anthropics/skills | https://github.com/anthropics/skills | Apache 2.0 (many) | Official skill examples and the Agent Skills format |
| github/spec-kit | https://github.com/github/spec-kit | MIT | Spec-driven development toolkit with gates and converge |
| bmad-code-org/BMAD-METHOD | https://github.com/bmad-code-org/BMAD-METHOD | MIT | Full-lifecycle agile method with specialist agents |
| obra/superpowers | https://github.com/obra/superpowers | MIT | Mandatory workflow: brainstorm, plan, subagents, TDD, review |
| Cline memory bank | https://docs.cline.bot/best-practices/memory-bank | docs | Six-file persistent memory hierarchy |

## What each does well

### mattpocock/skills

- **Small and composable.** The README explicitly rejects owning the whole process; skills are designed to be hacked and adapted.
- **Router.** `ask-matt` maps a situation to a flow, so the user does not memorize 20 skills.
- **User-invoked vs model-invoked split.** Orchestration skills are typed; reusable discipline skills can auto-trigger. This is a clean separation of concerns.
- **Grilling plus domain model.** `grill-with-docs` couples alignment with a glossary and ADRs, so the interview leaves a durable artifact.
- **Distribution.** One-command install through agent plugin marketplaces or `npx skills`.

Borrow: the router command, the user/model split, the discipline of keeping each skill small.

### anthropics/skills

- **Reference implementation of the format.** Progressive disclosure: only name and description load at startup; the body and linked files load on demand.
- **Skills are folders, not markdown files.** Scripts, references and assets live beside `SKILL.md`.
- **Production examples.** Document skills show how to combine instructions with deterministic scripts.
- **Security guidance.** Install only from trusted sources and audit bundled code.

Borrow: hub-and-spoke skill folders, a description written as a trigger, and scripts for deterministic work.

### github/spec-kit

- **Quality gates.** `clarify`, `checklist` and `analyze` make ambiguity and inconsistency explicit before code.
- **Converge loop.** `converge` compares the codebase with spec, plan and tasks, appends gaps, and repeats until clean. This is the strongest "did we actually finish?" mechanism in the set.
- **Constitution.** Project principles are written once and evaluated in every later phase.
- **Customization without forking.** Extensions, presets, workflows and bundles let teams adapt the process.
- **Multi-agent integration.** One process, many harnesses.

Borrow: a `/converge` command, an `analyze` consistency gate, and a constitution that is actually read.

### bmad-code-org/BMAD-METHOD

- **Sizes itself to the work.** A small change goes straight to build; complex work gets clarify, plan, architecture and tickets.
- **Ticket tree.** Initiative, epic, story; the ticket is the single source of truth at its level.
- **Story sizing.** One story is a complete capability a person can verify end to end; internal steps stay in the build plan.
- **HITL flags.** A story can be marked human-in-the-loop when part of the work is outside code.
- **Chief-of-staff router.** One front door, specialist agents behind it, modules add reach without bloating the catalog.
- **Evaluation.** Toolsmith and `bmad-eval` measure whether skills and agents work.

Borrow: story sizing rules, HITL flags, and a router that adapts depth to stakes.

### obra/superpowers

- **Mandatory workflow.** Skills trigger automatically; the agent checks for a relevant skill before any task.
- **Brainstorm -> worktree -> plan -> subagent/TDD -> review -> finish.** The workflow is explicit and enforced.
- **Two-stage review.** Spec compliance first, then code quality.
- **Verification before completion.** A dedicated skill for "is it actually fixed?"
- **Skill-behavior evals.** A drill harness tests whether skills fire and behave.
- **Worktree isolation.** Parallel work does not collide.

Borrow: a session-start bootstrap, worktree isolation in Build, and skill-behaviour evals.

### Cline memory bank

- **Six flat files.** projectbrief, productContext, activeContext, systemPatterns, techContext, progress.
- **One file updates most.** activeContext is the live state; progress tracks what works and what is left.
- **Simple recovery.** The agent reads the bank at session start, no service or embeddings.

Borrow: optional `systemPatterns.md` and `techContext.md`; keep the always-on set small.

## Comparison

| Capability | This kit | Best in class | Gap |
|---|---|---|---|
| Install | `install.sh` for 3 targets | Plugin marketplaces (Matt, Anthropic, BMAD, Superpowers) | No marketplace or one-line cross-agent install |
| Routing | `PIPELINE.md` + stage commands | `ask-matt`, `bmad` chief of staff | No adaptive router that sizes depth to stakes |
| Discovery | Grill + cited research | BMAD clarify, Spec Kit clarify | Research exists; no cost-of-delay or kill decision |
| Spec | `to-spec` | Spec Kit specify + checklist | No requirements-quality checklist gate |
| Plan | Tracer tickets | BMAD ticket tree, Superpowers bite-sized tasks | Flat tickets; no epic/story hierarchy |
| Build | `implement-spec`, TDD | Superpowers worktrees + subagent-driven | Worktree isolation is described, not automated |
| Verify | `code-review` + `verification.md` | Spec Kit converge, Superpowers verification skill | `/converge` command exists but is not a pipeline gate; no skill-behaviour evals |
| Memory | 4-file bank + plan artifacts | Cline 6-file bank | No optional systemPatterns/techContext |
| Evidence | SESSION `Verified`, `features.json` | ADRs in VCS (GDS/AWS) | ADR 0003 requires a commit SHA; no automated check yet |
| Context | 18 skills, description budget | Anthropic progressive disclosure | No measured token report |
| Evaluation | `verify.sh` | Superpowers evals, BMAD eval | No behavioural evaluation of skills |
| Distribution | zip + git | Plugin marketplaces | No versioned plugin manifest |

## What this kit does better

- **Memory continuity is stronger than most.** None of the five repos ships a session-end write-back with a SESSION index, archive threshold and pre-compact rule.
- **Single vs multi session is explicit.** The other repos assume one flow; this kit gives each context its own playbook.
- **Rating and evidence are first-class.** No compared repo rates its own method with an independent pass and a written evidence pack.
- **Discovery includes cited research.** BMAD and Spec Kit have clarify/assessment; this kit makes the research artifact mandatory and citable.

## S grade

The rubric tops out at A (85+). Define S as A plus external proof, not a higher self-score:

1. Score 92+ on an independent pass.
2. Five consecutive sessions with zero skipped verification rows.
3. CI green on every push for 30 days.
4. One-command install verified on two harnesses by another agent.
5. Another agent completes one ticket from the kit without help.
6. Skill-behaviour evals show the stage skills trigger on the right requests.

S is earned by evidence outside the author's own session. A higher self-score alone is not S.

## Path to S

| Priority | Action | Borrowed from | Effect |
|---|---|---|---|
| P0 | Make `/converge` a Verify gate: compare code against spec, tickets and verification; append gaps until clean | Spec Kit | Verification, evidence |
| P0 | Add a session-start bootstrap command that reads activeContext and SESSION | Superpowers | Decision survivability, context |
| P1 | Add skill-behaviour evals: does each stage skill trigger on a matching prompt? | Superpowers, BMAD | Verification, reuse |
| P1 | Automate worktree isolation for Build | Superpowers | Maintenance, verification |
| P2 | Add a requirements-quality checklist gate | Spec Kit | Verification |
| P2 | Add a plugin manifest and one-line install | Matt, Anthropic, BMAD | Reuse, adoption |
| P3 | Add optional `systemPatterns.md` and `techContext.md` | Cline | Decision survivability |
| P3 | Add epic/story hierarchy and HITL flags | BMAD | Planning quality |

Projected after P0: single 88, multi 89. After P0+P1: low 90s. S still requires the external proofs above. [INFERENCE]

## What not to copy

- Agent personas and heavy ceremony for a solo developer.
- A large always-on skill catalog; it taxes context.
- Marketplace telemetry and commercial upsell.
- A second memory system beside the bank.

## Confidence

High on the quoted capabilities (READMEs and docs read directly). Medium on the projected scores; the rubric is a model.
