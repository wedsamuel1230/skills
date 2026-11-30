# Multi-session playbook

Use when the work spans sessions, tickets or parallel implementers. The unit that survives is the artifact, not the chat.

## Phase 0: Recover

- Fast path: read `activeContext.md` and `SESSION.md`. Full order is in `PIPELINE.md`.
- If the SESSION index exceeds 20 entries, archive the oldest and keep the latest 10.
- Resume from `activeContext.md`.

## Phase 1: Discover, Define, Plan (one context)

Keep this phase unbroken. Do not compact between Discover and published tickets.

1. `grill-with-docs` + `research` (Discover)
   - Run the decision frontier in rounds.
   - Research from primary sources; write findings to `research/` with a URL per claim; mark guesses `[INFERENCE]`.
   - Record unknowns, research questions with owners, alternatives and decisions in `discovery.md`.
   - Write `GLOSSARY.md` terms and ADRs as decisions settle.
   - Gate: frontier empty, research questions answered or parked, Wed confirms shared understanding.

2. `to-spec` (Define)
   - Synthesize, do not interview again.
   - Confirm the test seams.
   - Publish with `ready-for-agent`.
   - Gate: seams confirmed, ambiguity clarified.

3. `to-tickets` (Plan)
   - Cut vertical tracer slices, each verifiable end to end with its own acceptance criteria.
   - Declare blocking edges.
   - Get approval on granularity.
   - Publish blockers first.
   - Gate: Wed approves the graph.

Checkpoint after Phase 1: update `activeContext.md` and write the spec/ticket paths into the plan folder.

## Phase 2: Build (fresh context per ticket)

- Work the frontier: any ticket whose blockers are done.
- For one ticket: `implement`, with `tdd`, then `code-review`, then commit.
- For the whole graph: `implement-spec` on an integration branch, one fresh implementer per ticket, each on its own worktree.
- Each implementer reads the ticket, not the chat.
- End each session clean: suite green, descriptive commit, progress written.
- Each merge updates the frontier.
- Gate: all tickets closed and the integration branch is green.

## Phase 3: Verify and Learn

- Two axes: `code-review` on the integration branch, plus an acceptance audit against `verification.md` — every requirement row shows a check and recorded evidence. Run the full suite once.
- Fix findings in one fresh implementer pass.
- Update `master-plan.md` if milestones changed.
- Write `activeContext.md`, a SESSION entry with `Verified`, and `logs/YYYY-MM-DD.md`.
- Extract 1-3 lessons. Use `retro` for environment improvements.
- Gate: findings fixed, criteria proved, memory written.

## Artifact tree

```text
memory-bank/
  projectbrief.md
  activeContext.md
  SESSION.md
  master-plan.md
  logs/YYYY-MM-DD.md
  archive/sessions-YYYY.md
  plans/
    YYYY-MM-DD-<feature>/
      discovery.md
      research/
        <topic>-YYYY-MM-DD.md
      spec.md
      tickets.md
      plan.md
      principles.md
      risks.md
      verification.md
      tdd.md
      single-session.md
      multi-session.md
```

## Context hygiene

See the Context hygiene section in `PIPELINE.md`. The one rule this playbook adds: write `activeContext.md` before compaction.

## Pre-compact checklist

- [ ] Current task written.
- [ ] Pending items written, ordered.
- [ ] Recovery instructions say what to read first.
- [ ] Proof references and blockers recorded.
- [ ] No claim of checkpoint success without evidence.

## Exit checklist

- [ ] All tickets closed or explicitly deferred.
- [ ] Integration branch reviewed; acceptance audit against `verification.md` passed.
- [ ] `SESSION.md` entry has `Verified`.
- [ ] `activeContext.md` points to the next action.
- [ ] Lessons distilled; archive threshold checked.
