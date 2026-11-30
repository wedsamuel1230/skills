# Rating: engineering skill pipeline

**Date:** 2026-11-30
**Target:** the installed engineering skill set plus its operating pipeline.
**Method:** `agent-method-rating` six-dimension rubric, weights 25/20/15/10/15/15.
**Evidence:** `RATING-EVIDENCE.md`.
**Independent pass:** a fresh-context verifier scored the same evidence without seeing the author's draft.

## Context

Solo developer, omp harness, long-term project work. Two contexts are rated separately because the costs differ.

## A. Single-session

| Dimension | Score | Reason |
|---|---|---|
| Decision survivability (25%) | 4 | Dated SESSION entry plus optional ADR; no spec or tickets by design. |
| Verification strength (20%) | 4 | Narrow test after the last edit, full suite once, fresh-context diff review; no per-criterion acceptance run. |
| Context economy (15%) | 4 | One-page playbook, pointers only; the always-on skill catalog is the cost. |
| Reuse leverage (10%) | 4 | TDD card, review checklist and playbook recur; one dependency skill was missing. |
| Evidence and auditability (15%) | 3 | `Verified` is required, but the live entry lacked it and no commit SHA is linked. |
| Maintenance cost (15%, 5=cheapest) | 3 | Four memory files plus two or three writes for a small change. |

**Total: 74 / B. Confidence: low. Deciding dimension: maintenance cost.**

**Risk:** a one-window change still pays memory-load and write-back; when the bank is placeholder text, that cost buys nothing and trains the developer to skip `Verified`.

## B. Multi-session

| Dimension | Score | Reason |
|---|---|---|
| Decision survivability (25%) | 5 | Dated spec with `ready-for-agent`, tickets with blocking edges, `[DEC]` capture, pre-compact rule, handoff. |
| Verification strength (20%) | 4 | Fresh implementer per ticket, TDD, fresh-context two-axis review; no per-criterion audit on the integration branch. |
| Context economy (15%) | 4 | Fresh context per ticket and pointer-only subagent comms; four-file Recover read and a large catalog offset it. |
| Reuse leverage (10%) | 4 | Eighteen skills plus templates; three dependency skills were initially missing. |
| Evidence and auditability (15%) | 3 | Formats require `Verified`, dates and decisions; the live bank had placeholders, no log, no SHA link. |
| Maintenance cost (15%, 5=cheapest) | 2 | Spec, tickets, plan, TDD card, SESSION, log, distill and archive are all manual. |

**Total: 76 / B. Confidence: medium. Deciding dimension: maintenance cost.**

**Risk:** write-back is the only bridge between sessions. This repo's own bank showed the bridge skipped: placeholders, no log, no `Verified`. The artifact chain looked complete while stage 0 resumed from template text.

## Reading

- The chain earns its grade on decision survival: grill -> spec -> tickets -> review leaves a dated trail a fresh agent can use.
- It loses on the cost of that trail. Maintenance is the lowest score in both contexts.
- Single-session is cheaper and nearly as strong inside one window. Multi-session buys real survival, but only if write-back is actually paid.
- A grade of B is honest. The method is stronger than an ad-hoc prompt and weaker than a self-maintaining system.

## Improvement plan

### P0: make done checkable

- Require `Verified` in every SESSION entry; reject `none` unless nothing ran.
- Add `verification.md` with requirement -> ticket -> check -> evidence rows.
- Add a `features.json` with `passes: false` for end-to-end behaviours, following Anthropic's long-running-agent harness.
- Add the `research` stage after grilling, with cited findings under `research/`.

### P1: make the plan layer complete

- Add `discovery.md` (problem, unknowns, research questions, alternatives).
- Add `risks.md` with detection for each risk.
- Add `principles.md` (constitution) and `systemPatterns.md` / `techContext.md` for architecture and stack.
- Add traceability IDs so a requirement cannot disappear between spec and verification.

### P2: reduce ceremony

- Automate archive, validate and distill in the session-end path.
- Add a `converge` pass that appends missing work instead of relying on memory.
- Flag human-in-the-loop items explicitly.
- Measure the always-on token cost and prune the catalog.

## Projected effect

[INFERENCE] P0 raises verification from 4 to 5 and evidence from 3 to 4 in both contexts. P1 raises decision survivability in A from 4 to 5. P2 raises maintenance from 3 to 4. That puts single-session near 79-82 and multi-session near 83-86, still B until the ceremony is near-zero. Re-score after the redesign; do not assume the projection.

## Sources

- Cline Memory Bank: <https://docs.cline.bot/best-practices/memory-bank>
- Anthropic, long-running agents: <https://www.anthropic.com/research/effective-harnesses-for-long-running-agents>
- GitHub Spec Kit, Agentic SDD: <https://github.github.com/spec-kit/reference/agentic-sdd.html>
- BMAD, How BMad Works: <https://docs.bmad-method.org/start/how-bmad-works/>
- ArchDocs, design doc guide: <https://archdocs.io/blog/how-to-write-a-software-design-doc>
