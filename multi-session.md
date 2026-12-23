# Multi-session playbook

Use when the work spans sessions, tickets or parallel implementers. The unit that survives is the artifact, not the chat.

Read `RULES.md` first. Copy playbook steps verbatim into the todo tool before starting; record any omitted step as `Skipped in <harness>: <step>. <reason>.`

## Phase 0: Recover

- Fast path: read `activeContext.md` and `SESSION-INDEX.md`, then only the latest `SESSION.md` entry. Full order is in `PIPELINE.md`.
- If the SESSION index exceeds 20 entries, archive the oldest and keep the latest 10; keep `SESSION-INDEX.md` current.
- Resume from `activeContext.md`.

## Phase 1: Discover, Define, Plan (one context)

Keep this phase unbroken. Do not compact between Discover and published tickets.

1. `grill-with-docs` + `research` (Discover)
   - Run the decision frontier in rounds. Facts are the agent's job; decisions are Wed's.
   - Research from primary sources; write findings to `research/` with a URL per claim; mark guesses `[INFERENCE]`.
   - Record unknowns, research questions with owners, alternatives and decisions in `discovery.md`.
   - Write `GLOSSARY.md` terms and ADRs as decisions settle.
   - Park unresolved live questions with an owner; never claim them verified.
   - Gate: frontier empty, research questions answered or parked, Wed confirms shared understanding.

2. `to-spec` (Define)
   - Synthesize, do not interview again.
   - Confirm the test seams.
   - Publish with `ready-for-agent`.
   - Gate: seams confirmed, ambiguity clarified.

3. `to-tickets` (Plan)
   - Cut vertical tracer slices, each verifiable end to end with its own acceptance criteria and fitting one fresh context.
   - Declare blocking edges.
   - Get approval on granularity.
   - Publish blockers first.
   - Gate: Wed approves the graph.

Checkpoint after Phase 1: update `activeContext.md` and write the spec/ticket paths into the plan folder.

## Phase 2: Build (fresh context per ticket)

- Work the frontier: any ticket whose blockers are done.
- For one ticket: one fresh context, `implement` with `tdd` first, then `code-review`, then commit.
- For the whole graph: `implement-spec` on an integration branch, one fresh implementer per ticket, each on its own worktree.
- Each implementer reads the ticket and `RULES.md`, not the chat.
- End each session clean: suite green (`python scripts/verify.py`), descriptive commit, progress written to `activeContext.md`.
- Each merge updates the frontier.
- Gate: all tickets closed and the integration branch is green.

## Phase 3: Verify and Learn

- Two axes: `code-review` on the integration branch, plus an acceptance audit against `verification.md` — every requirement row shows a check and recorded evidence.
- Require a fresh-context reviewer (for example the omp `reviewer` subagent) against the exact commit SHA; record findings. Self-review is not sole evidence.
- Run `/converge`; require `convergence.md` to say `Status: converged`.
- Run `python scripts/verify_feature.py <feature>` (the `verify-feature.sh` wrapper delegates with the same exit code); it executes every `features.json` gate and fails closed on pending, missing or blank items.
- For an app with a runtime surface, generate or refresh `verify-<app>` with `python scripts/new_verification_skill.py <app>`. Keep Launch/Doctor/Drive/Evidence/Cleanup current; record scripted evidence separately from manual human/hardware evidence and never present manual checks as automated proof.
- Run the full check suite once at the end.
- Fix findings in one fresh implementer pass.
- Update `master-plan.md` if milestones changed.
- Write `activeContext.md`, a SESSION entry with `Verified` (command and result, `Manual: <check>`, or `none`; include commit SHA), and `logs/YYYY-MM-DD.md` when detail matters.
- Apply the correction ladder `architecture -> types -> lint -> test -> docs`; every new check must fail on the old bug before the fix lands.
- Prune stale notes: mark stale with date and reason or move to `memory-bank/archive/`; `activeContext.md` stays the single current state.
- Record durable decisions as `Decision / Rejected / Why`. Extract 1-3 lessons; run `retro` for environment changes.
- Gate: findings fixed, criteria proved, memory written.

## Artifact tree

```text
memory-bank/
  projectbrief.md
  activeContext.md
  SESSION.md
  master-plan.md
  logs/YYYY-MM-DD.md
  archive/
  plans/<date>-<feature>/
    discovery.md
    research/<topic>-<date>.md
    spec.md
    tickets.md
    plan.md
    principles.md
    risks.md
    verification.md
    convergence.md
    features.json
    tdd.md
```

## Context hygiene

See the Context hygiene section in `PIPELINE.md`. Read `RULES.md` on open; write `activeContext.md` before compaction.

## Pre-compact checklist

- [ ] Current task written.
- [ ] Pending items written, ordered.
- [ ] Recovery instructions say what to read first.
- [ ] Proof references and blockers recorded.
- [ ] No claim of checkpoint success without evidence.

## Exit checklist

- [ ] All tickets closed or explicitly deferred.
- [ ] Integration branch reviewed by a fresh-context reviewer against the exact commit SHA; acceptance audit against `verification.md` passed.
- [ ] `python scripts/verify_feature.py <feature>` passes and the full suite ran once.
- [ ] `SESSION.md` entry has `Verified`.
- [ ] `activeContext.md` points to the next action.
- [ ] Lessons distilled; stale notes pruned; archive threshold checked.
