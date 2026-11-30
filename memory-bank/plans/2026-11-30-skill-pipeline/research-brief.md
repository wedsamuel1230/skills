# Research and redesign brief (for GLM-5.3)

**Date:** 2026-11-30
**Owner of this brief:** Wed
**Executor:** GLM-5.3 via `omp --model opencode-go/glm-5.3`
**Repo:** `/Users/wed/Documents/project/ai-related/skills`

## Objective

Make the memory-bank plan layer more viable for long-running agents. Add the missing discovery, research, risk and verification artifacts. Rename the phases to established software-engineering terms. Keep the always-on context small; put detail in on-demand files under `memory-bank/plans/<feature>/`.

## Owned files (edit only these)

- `PIPELINE.md`
- `README.md`
- `MANIFEST.md`
- `memory-bank/plans/2026-11-30-skill-pipeline/spec.md`
- `memory-bank/plans/2026-11-30-skill-pipeline/tickets.md`
- `memory-bank/plans/2026-11-30-skill-pipeline/plan.md`
- `memory-bank/plans/2026-11-30-skill-pipeline/single-session.md`
- `memory-bank/plans/2026-11-30-skill-pipeline/multi-session.md`
- `memory-bank/plans/2026-11-30-skill-pipeline/discovery.md` (new)
- `memory-bank/plans/2026-11-30-skill-pipeline/principles.md` (new)
- `memory-bank/plans/2026-11-30-skill-pipeline/risks.md` (new)
- `memory-bank/plans/2026-11-30-skill-pipeline/verification.md` (new)
- `memory-bank/plans/2026-11-30-skill-pipeline/research/agent-viability-2026-11-30.md` (new)

Do NOT edit: `RATING.md`, `RATING-EVIDENCE.md`, `pages/`, `install.sh`, any skill folder, or the memory-bank root files (`projectbrief.md`, `activeContext.md`, `SESSION.md`, `master-plan.md`).

## Bundled skill set (now 18)

The installer now copies: grilling, grill-with-docs, domain-modeling, to-spec, to-tickets, implement, implement-spec, tdd, code-review, retro, handoff, memory-bank-management, setup-matt-pocock-skills, writing-plans, research, triage, codebase-design, writing-for-agents.

Update README and MANIFEST to 18 skills and the new stage names.

## Phase names (rename)

| Old | New | Purpose | Gate |
|---|---|---|---|
| Memory load | **Recover** | Read the bank; resume | Recovery state read |
| Grill | **Discover** | Grill + desk research | Frontier empty; research questions answered or parked |
| Spec | **Define** | Spec with seams | Seams confirmed; ambiguity clarified |
| Tickets | **Plan** | Tickets + implementation plan | Wed approves the graph |
| Implement | **Build** | TDD per ticket | Frontier empty; suite green |
| Review | **Verify** | Two-axis review + acceptance audit | Findings fixed; criteria proved |
| Memory write-back | **Learn** | SESSION, logs, lessons, retro | `Verified` has evidence |

Use the new names in all owned files. Keep a one-line mapping in `PIPELINE.md` for readers of older artifacts.

## Required content

### 1. `research/agent-viability-2026-11-30.md`

Answer: which files and phase names make a plan layer more viable for a long-running agent? Cite every claim with a URL. Use these sources and verify the quotes:

- Cline Memory Bank: `https://docs.cline.bot/best-practices/memory-bank` — core files `projectbrief.md`, `productContext.md`, `activeContext.md`, `systemPatterns.md`, `techContext.md`, `progress.md`.
- Anthropic, Effective harnesses for long-running agents: `https://www.anthropic.com/research/effective-harnesses-for-long-running-agents` — initializer agent, `init.sh`, progress file, feature list JSON with `passes`, git log, end-to-end verification.
- GitHub Spec Kit, Agentic SDD: `https://github.github.com/spec-kit/reference/agentic-sdd.html` — constitution, specify, clarify, plan, checklist, tasks, analyze, implement, converge.
- BMAD, How BMad Works: `https://docs.bmad-method.org/start/how-bmad-works/` — Clarify -> Plan -> Build and verify -> Learn and adjust; story = end-to-end verifiable; ticket is the spec.
- ArchDocs, design doc guide: `https://archdocs.io/blog/how-to-write-a-software-design-doc` — design doc vs RFC vs ADR vs implementation plan; risks need detection; acceptance criteria need checks; work log and evidence separate.

Required sections: question, method, sources table, findings (numbered), proposed file set, phase rename rationale, gaps in the current bank, recommendations ranked P0/P1/P2, confidence, open questions.

### 2. `discovery.md`

Template for the Discover stage: problem, users, constraints, current state, unknowns, research questions (with owner), desk-research plan, build-vs-buy/alternatives, decision log, exit checklist. Keep under 80 lines.

### 3. `principles.md`

A constitution for the repo: 6-8 non-negotiables with a check each. Examples: evidence before done; one stage one artifact; plans under `memory-bank/plans/`; no push without confirmation; skills are snapshots.

### 4. `risks.md`

RAID-lite table: risk, likelihood, impact, mitigation, detection, owner, status. Add assumptions, issues and dependencies sections. Under 60 lines.

### 5. `verification.md`

Traceability table: requirement ID, ticket, check/test, evidence, status. Add an acceptance checklist and a `features.json` example with `passes: false`. The table must make "done" checkable. Under 80 lines.

### 6. `PIPELINE.md`

Use Recover -> Discover -> Define -> Plan -> Build -> Verify -> Learn. Add Discover detail: grill first, then research from primary sources; write findings to `research/`; do not speculate. Add Verify detail: `code-review` plus acceptance audit against `verification.md`; run the full suite once. Keep under 160 lines.

### 7. Playbooks

- Single session: Recover (if bank), optional Discover, Build, Verify, Learn. Use `discovery.md` only when the request hides a decision or needs desk research.
- Multi session: Recover, Discover (grill + research), Define, Plan, Build per ticket, Verify, Learn. Artifact tree includes `discovery.md`, `research/`, `risks.md`, `verification.md`.

### 8. Spec, tickets and plan

Update them to include the new artifacts and the rename. Add tickets:

- 07 Discovery and research artifact
- 08 Risk, principles and verification artifacts
- 09 Phase rename and pipeline update
- 10 Independent review of the redesign

Blockers: 07 and 08 after 01; 09 after 07 and 08; 10 after 09. Keep the existing tickets; update acceptance criteria that mention old stage names.

### 9. README and MANIFEST

Update the layout table and the skill count to 18. Add the new plan files. Keep the install commands accurate.

## Checks (run these)

```bash
cd /Users/wed/Documents/project/ai-related/skills
for f in PIPELINE.md README.md MANIFEST.md \
  memory-bank/plans/2026-11-30-skill-pipeline/{discovery,principles,risks,verification}.md \
  memory-bank/plans/2026-11-30-skill-pipeline/research/agent-viability-2026-11-30.md; do
  test -s "$f" || { echo "MISSING $f"; exit 1; }
done
rg -n 'Recover|Discover|Define|Plan|Build|Verify|Learn' PIPELINE.md | head
uv run memory-bank-management/scripts/validate_memory_bank.py .
```

## Constraints

- No new skills.
- No code changes outside the owned files.
- No duplicate content: link to `spec.md`, `tickets.md`, `verification.md` instead of repeating.
- Every recommendation names a file that carries it.
- Mark uncertainty as `[INFERENCE]`; do not invent citations.
- Keep sentences short and concrete.

## Report

Return: files changed, checks run with results, deviations, open questions. Do not claim done without command output.
