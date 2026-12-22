# Start here: AI agent skills handover

This repository is a working example of an AI-agent engineering setup. It has three parts:

1. **17 portable skills** that teach an agent one job each.
2. **A seven-stage pipeline** that tells the agent what to do next.
3. **A memory bank** that keeps state across sessions.

The point is not to memorise the skills. The point is to see how a small, explicit workflow makes an agent reliable, and then adapt it.

## 1. Read these first

| Order | File | Why |
|---|---|---|
| 1 | `README.md` | What is in the repo and how to install it |
| 2 | `RULES.md` | Always-on hard rules |
| 3 | `PIPELINE.md` | The seven stages, their artifacts and gates |
| 4 | `single-session.md`, `multi-session.md` | Playbooks: one-context changes vs multi-session/ticket work |
| 5 | `AGENTS.md` | The slim bootstrap an agent reads when it opens the repo |
| 6 | `MANIFEST.md` | The 17 skills, their stage and upstream source |
| 7 | `memory-bank/projectbrief.md` | The example project state |
| 8 | `GLOSSARY.md` | Repo terms |

Read one skill only when its stage is active. Do not read all 17 at once.

## 2. Install for your agent

Python >= 3.9 is the only runtime prerequisite. Installation is copy-only. From this directory:

```bash
./install.sh --target omp          # OMP: ~/.omp/agent/skills + commands
./install.sh --target claude       # Claude Code: ~/.claude/skills + commands
./install.sh --target codex        # Codex: ~/.agents/skills (legacy ~/.codex/skills deprecated)
./install.sh --target antigravity  # AntiGravity: ~/.gemini/config/skills (legacy IDE-only path deprecated)
./install.sh --target project      # .agents/skills + .agents/commands
./install.sh --target all          # all five targets
```

On Windows PowerShell:

```powershell
.\install.ps1 --target omp
# Browser-downloaded ZIP:
Unblock-File .\install.ps1
.\install.ps1 --target omp
# Or a one-shot bypass without changing global policy:
powershell -ExecutionPolicy Bypass -File .\install.ps1 --target omp
```

The commands are the same ten in every target. Invocation differs:

| Agent | Invoke |
|---|---|
| OMP | `/pipeline` |
| Claude Code | `/pipeline` |
| opencode | `/pipeline` |
| AntiGravity | `/pipeline` |
| Codex | `$pipeline` or the `/skills` menu |

To start a new project with the full kit (the payload includes `single-session.md` and `multi-session.md`):

```bash
./install.sh --target omp --payload /path/to/your/repo
```

Then open that repo and run `/setup`.

## 3. The learning path

Run one small feature through all seven stages. Do not skip a gate.

| Stage | Command | Skill to read | Artifact |
|---|---|---|---|
| 0 Recover | `/recover` | `memory-bank-management` | `memory-bank/activeContext.md` |
| 1 Discover | `/discover` | `grilling`, `research`, `domain-modeling` | `discovery.md`, research notes |
| 2 Define | `/define` | `to-spec` | `spec.md` |
| 3 Plan | `/plan` | `to-tickets` | `tickets.md`, `plan.md` |
| 4 Build | `/build` | `implement`, `tdd` | code + tests |
| 5 Verify | `/verify` | `code-review` | `verification.md` |
| 6 Learn | `/learn` | `retro`, `handoff` | `SESSION.md`, lessons |

`/pipeline` routes the current task to the earliest unfinished stage. `/setup` configures the tracker, labels and domain docs.

Use `single-session.md` when the change fits one context window and can close today; use `multi-session.md` when the work spans sessions, tickets or parallel implementers.

`optional/writing-plans/` is not bundled or installed; it requires external `superpowers:*` skills. The kit's `/plan` writes the authoritative plan under `memory-bank/plans/`.

## 4. First exercise

1. Pick a small repository or a toy feature.
2. Run `/setup` and choose the local-markdown tracker.
3. Run `/discover` and grill one decision frontier.
4. Write a spec with three acceptance rows.
5. Cut tickets with blocking edges.
6. Build one ticket with TDD. Run the narrow test after each edit.
7. Run `/verify`. Do not mark a row done without command output.
8. Run `/learn` and write one lesson.

The exercise is complete when `python scripts/verify_feature.py <feature>` passes and every acceptance row has evidence.

## 5. Check the kit

```bash
python scripts/verify.py
python scripts/verify.py --check docs  # categories: installer|verification|ci|supply-chain|bundle|context|mechanisms|docs|closure
python scripts/verify_feature.py 2026-12-22-mega-improvement
python scripts/validate_memory_bank.py
python scripts/eval_skills.py --static
python scripts/eval_skills.py --outcome
```

On Windows run the same `python` commands from PowerShell or cmd. `./scripts/verify.sh` and `./scripts/verify-feature.sh` remain compatibility wrappers where Bash is installed. Expected: the final line reports `N passed, 0 failed` (the exact count is reported by the command, not hardcoded here).

The verifier checks the skill count, installer, manifest, memory bank, command targets, source map, templates, supply chain, mechanisms, docs and feature gates. It uses the Python standard library and needs no `uv` or network access.

The evals have a static coverage gate for all 17 skills and deterministic outcome checks. `--live` is an opt-in, paid 3-trial runner; the bounded run was executed on 2026-12-23 on one pinned model (`opencode-go/deepseek-v4.1-flash`, `omp/19.8.9`): 68/68 cases, 204/204 trials, all 17 skills avg 1.00, recorded in `evals/results-live-2026-12-23.md`. Task-level A/B and live Codex/AntiGravity remain parked.

## 6. How updates work

`sources.json` maps every bundled skill to its upstream repository, path and pinned commit SHA. `sources.lock.json` records tree/body hashes (and any documented pending pin). `scripts/sync-skills.py` is symlink-safe, applies `overrides/descriptions.json` deterministically and can check parity. Skill bodies remain upstream snapshots; only the declared frontmatter descriptions differ.

The `sync-skills` GitHub Actions workflow runs every Monday at 03:00 UTC and on manual dispatch. It opens a reviewed pull request when the tree changed; it never pushes directly to `main`. Review the diff before merging.

Local run:

```bash
python scripts/sync-skills.py --check
python scripts/sync-skills.py --dry-run
python scripts/sync-skills.py
python scripts/verify.py --check supply-chain
```

## 7. Rules that keep the setup honest

- Read `RULES.md`; the hard rules are always-on.
- A skill is a snapshot, not a fork. Refresh it from upstream; do not edit bodies silently. Local description changes go in `overrides/descriptions.json`.
- One repository has one `memory-bank/`.
- Every stage writes an artifact. Every gate has a command.
- Do not mark a task done without output.
- Keep each skill short. Push detail into `references/`.
- Delete skills you do not use. An unused skill still costs context.
- Distribution is copy-only: no `npx`, no `skills.sh`, no auto-running skill scripts.

## 8. Current state and parked items (2026-12-23 update)

The 2026-12-22 mega-improvement is built and closed: `install.py` + `.sh`/`.ps1` wrappers; stdlib `scripts/verify.py`/`verify_feature.py`/`validate_memory_bank.py`; pinned sources and `sources.lock.json`; reviewed sync PR workflow; 17-skill evals with description overrides; `RULES.md`, `GLOSSARY.md`, ADRs 0004-0008; verification-skill generator and Learn ladder.

Learn closure recorded the fresh plain-agent rating **85/100 (B)** in `RATING.md`, `RATING-EVIDENCE.md` and `memory-bank/plans/2026-12-22-mega-improvement/rating-2026-12-22.md`, and built release zip `D:/Github/skills-2026-12-22.zip` with `unzip -t`/`zipfile.testzip` integrity evidence and sha256 recorded in `memory-bank/SESSION.md` and `verification.md`.

The 2026-12-23 validation plan `memory-bank/plans/2026-12-23-real-project-a-grade/` is active on Ledgerly (`D:/Github/skills-e2e-project-2026-12-23`); its bounded live trigger eval was recorded on 2026-12-23 on pinned `opencode-go/deepseek-v4.1-flash` (`omp/19.8.9`, 3 trials/case): 68/68 cases, 204/204 trials, all 17 skills avg 1.00, exit 0 — `evals/results-live-2026-12-23.md` and `evidence/live/`. See `memory-bank/activeContext.md` for current status; kit fixes from that validation are recorded under `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/`.

Parked or pending — not claimed as done:

- Task-level outcome A/B — parked; no task-level lift is claimed.
- Live Codex/AntiGravity runtime verification — parked (Codex CLI is present but temp-home live skill load was unobservable / exec blocked 403; AntiGravity CLI is absent).
- CI matrix green on a remote and any remote push — parked; requires Wed's confirmation, no push has been performed.
- Further paid evaluations require separate approval and a pinned model.

## 9. Where to go next

- Read `RATING.md` and `RATING-EVIDENCE.md` to see how the kit is judged.
- Read `docs/adr/` for the design decisions (0001-0008).
- Read `evals/` for the trigger and outcome cases.
- Compare with `memory-bank/plans/2026-11-30-skill-pipeline/research/open-source-comparison-2026-11-30.md` and `memory-bank/plans/2026-12-22-mega-improvement/research/`.

Then change one thing. Run `python scripts/verify.py`. Keep what survives.
