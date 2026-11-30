# Start here: AI agent skills handover

This repository is a working example of an AI-agent engineering setup. It has three parts:

1. **18 portable skills** that teach an agent one job each.
2. **A seven-stage pipeline** that tells the agent what to do next.
3. **A memory bank** that keeps state across sessions.

The point is not to memorise the skills. The point is to see how a small, explicit workflow makes an agent reliable, and then adapt it.

## 1. Read these first

| Order | File | Why |
|---|---|---|
| 1 | `README.md` | What is in the repo and how to install it |
| 2 | `PIPELINE.md` | The seven stages, their artifacts and gates |
| 3 | `AGENTS.md` | The bootstrap an agent reads when it opens the repo |
| 4 | `MANIFEST.md` | The 18 skills, their stage and upstream source |
| 5 | `memory-bank/projectbrief.md` | The example project state |

Read one skill only when its stage is active. Do not read all 18 at once.

## 2. Install for your agent

From this directory:

```bash
./install.sh --target omp          # OMP: ~/.omp/agent/skills + commands
./install.sh --target claude       # Claude Code: ~/.claude/skills + commands
./install.sh --target codex        # Codex: ~/.codex/skills (command wrappers)
./install.sh --target antigravity  # AntiGravity: skills (command wrappers)
```

The commands are the same ten in every target. Invocation differs:

| Agent | Invoke |
|---|---|
| OMP | `/pipeline` |
| Claude Code | `/pipeline` |
| opencode | `/pipeline` |
| AntiGravity | `/pipeline` |
| Codex | `$pipeline` or the `/skills` menu |

To start a new project with the full kit:

```bash
./install.sh --target omp --payload /path/to/your/repo
```

Then open that repo and run `/setup`.

## 3. The learning path

Run one small feature through all seven stages. Do not skip a gate.

| Stage | Command | Skill to read | Artifact |
|---|---|---|---|
| 0 Recover | `/recover` | `memory-bank-management` | `memory-bank/activeContext.md` |
| 1 Discover | `/discover` | `grilling`, `research` | `discovery.md`, research notes |
| 2 Define | `/define` | `to-spec` | `spec.md` |
| 3 Plan | `/plan` | `to-tickets`, `writing-plans` | `tickets.md`, `plan.md` |
| 4 Build | `/build` | `implement`, `tdd` | code + tests |
| 5 Verify | `/verify` | `code-review` | `verification.md` |
| 6 Learn | `/learn` | `retro`, `handoff` | `SESSION.md`, lessons |

`/pipeline` routes the current task to the earliest unfinished stage.

## 4. First exercise

1. Pick a small repository or a toy feature.
2. Run `/setup` and choose the local-markdown tracker.
3. Run `/discover` and grill one decision frontier.
4. Write a spec with three acceptance rows.
5. Cut tickets with blocking edges.
6. Build one ticket with TDD. Run the narrow test after each edit.
7. Run `/verify`. Do not mark a row done without command output.
8. Run `/learn` and write one lesson.

The exercise is complete when `scripts/verify-feature.sh memory-bank/plans/<feature>` passes and every acceptance row has evidence.

## 5. Check the kit

```bash
./scripts/verify.sh
```

Expected: the final line is `N passed, 0 failed`.

The verifier checks the skill count, installer, manifest, memory bank, command targets, source map, templates and feature gates. It is deliberately boring. Boring checks are the point.

## 6. How updates work

`sources.json` maps every bundled skill to its upstream repository and path. `scripts/sync-skills.py` sparse-clones those sources and replaces a skill folder only when its tree changed.

The `sync-skills` GitHub Actions workflow runs every Monday at 03:00 UTC and on manual dispatch. It runs `scripts/verify.sh` before it commits. Set `SKILLS_SYNC_TOKEN` to a token with read access to the private `memory-bank-management` source; without it, that source is skipped.

Local run:

```bash
./scripts/sync-skills.py --dry-run
```

## 7. Rules that keep the setup honest

- A skill is a snapshot, not a fork. Refresh it from upstream; do not edit it silently.
- One repository has one `memory-bank/`.
- Every stage writes an artifact. Every gate has a command.
- Do not mark a task done without output.
- Keep each skill short. Push detail into `references/`.
- Delete skills you do not use. An unused skill still costs context.

## 8. Where to go next

- Read `RATING.md` and `RATING-EVIDENCE.md` to see how the kit is judged.
- Read `docs/adr/` for the design decisions.
- Read `evals/` for the trigger tests.
- Compare with `memory-bank/plans/2026-11-30-skill-pipeline/research/open-source-comparison-2026-11-30.md`.

Then change one thing. Run `./scripts/verify.sh`. Keep what survives.
