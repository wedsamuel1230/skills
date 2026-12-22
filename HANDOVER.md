# Start here: AI agent skills handover

This repository is a working example of an AI-agent engineering setup: 17 portable skills, a seven-stage pipeline, and a memory bank that keeps state across sessions. Adapt it; do not memorise it.

## 1. Read these first

| Order | File | Why |
|---|---|---|
| 1 | `README.md` | Repo contents and install |
| 2 | `RULES.md` | Always-on hard rules |
| 3 | `PIPELINE.md` | Seven stages, artifacts and gates |
| 4 | `single-session.md`, `multi-session.md` | Playbooks by scope |
| 5 | `AGENTS.md` | Slim agent bootstrap |
| 6 | `MANIFEST.md` | 17 skills, stage and upstream source |
| 7 | `memory-bank/projectbrief.md` | Example project state |
| 8 | `GLOSSARY.md` | Repo terms |

Read one skill only when its stage is active. Do not read all 17 at once.

## 2. Install for your agent

Python >= 3.9 is the only runtime prerequisite. Installation is copy-only. From this directory:

```bash
./install.sh --target omp          # ~/.omp/agent/skills + commands
./install.sh --target claude       # ~/.claude/skills + commands
./install.sh --target codex        # ~/.agents/skills (legacy ~/.codex/skills deprecated)
./install.sh --target antigravity  # ~/.gemini/config/skills
./install.sh --target project      # $PWD/.agents/skills + commands
./install.sh --target all          # all five targets
```

On Windows use `.\install.ps1 --target omp`; see `README.md` for browser-download `Unblock-File`, `ExecutionPolicy Bypass` and `python install.py` fallbacks.

Every target gets the same ten commands. Invocation differs: OMP, Claude Code, opencode and AntiGravity use `/pipeline`; Codex uses `$pipeline` or the `/skills` menu.

Notes:

- `--target project` writes to `$PWD/.agents` (17 skills plus 10 command-skill wrappers in `.agents/skills/`, and 10 raw commands in `.agents/commands/`); use `--dest PATH` for another repo.
- `--target all` includes the project target, so run it from the repo that should receive `.agents/` or use individual targets.
- `--payload PATH` installs the full pipeline into a new project and keeps `.agents/skills/` to the bundled skills (no wrappers): `./install.sh --target omp --payload /path/to/your/repo`. Then open that repo and run `/setup`.

## 3. Learning path

Run one small feature through all seven stages; do not skip a gate.

| Stage | Command | Skill to read | Artifact |
|---|---|---|---|
| 0 Recover | `/recover` | `memory-bank-management` | `memory-bank/activeContext.md` |
| 1 Discover | `/discover` | `grilling`, `research`, `domain-modeling` | `discovery.md`, research notes |
| 2 Define | `/define` | `to-spec` | `spec.md` |
| 3 Plan | `/plan` | `to-tickets` | `tickets.md`, `plan.md` |
| 4 Build | `/build` | `implement`, `tdd` | code + tests |
| 5 Verify | `/verify` | `code-review` | `verification.md` |
| 6 Learn | `/learn` | `retro`, `handoff` | `SESSION.md`, lessons |

`/pipeline` routes to the earliest unfinished stage; `/setup` configures the tracker, labels and domain docs. Use `single-session.md` when the change fits one context and can close today; use `multi-session.md` when work spans sessions, tickets or parallel implementers. `optional/writing-plans/` is not bundled or installed; `/plan` writes the authoritative plan under `memory-bank/plans/`.

## 4. First exercise

1. Pick a small repository or toy feature.
2. Run `/setup` and choose the local-markdown tracker.
3. Run `/discover`; grill one decision frontier; write a spec with three acceptance rows.
4. Cut tickets with blocking edges.
5. Build one ticket with TDD; run the narrow test after each edit.
6. Run `/verify`; do not mark a row done without command output.
7. Run `/learn` and write one lesson.

The exercise is complete when `python scripts/verify_feature.py <feature>` passes and every acceptance row has evidence.

## 5. Check the kit

```bash
python scripts/verify.py
python scripts/verify.py --check docs   # installer|verification|ci|supply-chain|bundle|context|mechanisms|docs|closure
python scripts/verify_feature.py 2026-12-22-mega-improvement
python scripts/validate_memory_bank.py
python scripts/eval_skills.py --static
python scripts/eval_skills.py --outcome
```

On Windows run the same `python` commands from PowerShell or cmd. `./scripts/verify.sh` and `./scripts/verify-feature.sh` remain compatibility wrappers where Bash is installed. Expected final line: `N passed, 0 failed` (the count comes from the command, not this file).

The verifier checks skill count, installer, manifest, memory bank, command targets, source map, templates, supply chain, mechanisms, docs and feature gates using only the Python standard library (no `uv` or network).

The evals include a static coverage gate for all 17 skills and deterministic outcome checks. `--live` is an opt-in paid 3-trial runner; the bounded 2026-12-23 run was executed on one pinned model (`opencode-go/deepseek-v4.1-flash`, `omp/19.8.9`): 68/68 cases, 204/204 trials, all 17 skills avg 1.00 (`evals/results-live-2026-12-23.md`). Round-2 evidence adds a gpt-4o-mini subset (11/12 cases ≥0.5, 18/24 correct, 2 parsed wrong, 4 unparseable, one 0/2), a harness-level session observing `skill://grilling`, and task-level A/B 12 runs (6/6 vs 6/6, 0.0 pp lift ceiling; no skill reads in kit runs). Live Codex/AntiGravity remain parked.

## 6. How updates work

`sources.json` maps every bundled skill to its upstream repo, path and pinned commit SHA; `sources.lock.json` records tree/body hashes (and any documented pending pin). `scripts/sync-skills.py` is symlink-safe, applies `overrides/descriptions.json` deterministically and supports `--check`. Skill bodies remain upstream snapshots; only declared frontmatter descriptions differ. The `sync-skills` GitHub Actions workflow runs weekly and opens a reviewed pull request; it never pushes directly to `main`.

```bash
python scripts/sync-skills.py --check
python scripts/sync-skills.py --dry-run
python scripts/sync-skills.py
python scripts/verify.py --check supply-chain
```

## 7. Rules that keep the setup honest

- Read `RULES.md`; the hard rules are always-on.
- A skill is a snapshot, not a fork: refresh upstream; local description changes go in `overrides/descriptions.json`.
- One repository has one `memory-bank/`; plans, specs, tickets and evidence live under `memory-bank/plans/<date>-<feature>/`.
- Every stage writes an artifact; every gate has a command; never mark a task done without output.
- Keep each skill short; push detail into `references/`. Delete skills you do not use.
- Distribution is copy-only: no `npx`, no `skills.sh`, no auto-running skill scripts.

## 8. Current state and parked items (2026-12-23 update)

- **Historical 2026-12-22 mega-improvement (T01-T10):** complete; prior fresh plain-agent rating **85/100 (B)** recorded in `RATING.md` and `memory-bank/plans/2026-12-22-mega-improvement/rating-2026-12-22.md`; release zip `D:/Github/skills-2026-12-22.zip` built and integrity-verified (`unzip -t`, `zipfile.testzip`).
- **2026-12-23 validation plan** `memory-bank/plans/2026-12-23-real-project-a-grade/`: kit validated on Ledgerly (`D:/Github/skills-e2e-project-2026-12-23`, final commit `43c208c8f0e1a600855480df851127c756bf5d07`); kit fresh review/re-review chain closed at `cd008aa` (**ready for external rating**). Current recorded external fresh-context re-rating: **86.5/100 (B)** on frozen `4253dd7` (`evidence/rater/raw-report-2026-12-23-rerating.md`, prompt/metadata alongside); historical 84.0/100 (B) at `f95dfe4` and 85/100 (B) at `25a8f63`. Round-2 evidence recorded: real GNU Bash 3.2.57 Linux runtime (`evidence/bash32-2026-12-23.md`), harness-level omp session observing `skill://grilling` (`evidence/live/harness-2026-12-23.md`), task-level A/B 12 runs with **0.0 pp lift** ceiling (`evidence/live/ab-2026-12-23.md`; artifacts preserved under `evidence/live/artifacts/` and limits recorded), gpt-4o-mini subset 18/24 correct/2 parsed wrong/4 unparseable/one 0/2 (`evidence/live/results-live-copilot-gpt-4o-mini-2026-12-23.md`, copied to `evals/`), kit polish (`evidence/kit-polish-2026-12-23.md`). Round-3 fixes and the final review append are committed in this frozen tree: stale current-state docs/old snapshot labels corrected, A/B/harness raw artifacts preserved under `evidence/live/artifacts/` (194 files, manifest sha256, secret scan clean; limits recorded), final release archive built from this frozen commit tree with external sidecar checksum `D:/Github/skills-2026-12-23.zip.sha256` (outside the archive), and activeContext/SESSION pointer updates. Next step is a new external fresh-context rating; no Grade A/new score is claimed. See `memory-bank/activeContext.md` for current status.

Parked or pending — not claimed as done:

- Live Codex/AntiGravity runtime — parked (Codex temp-home skill load unobservable / exec blocked 403; AntiGravity CLI absent).
- Remote CI matrix and any remote push — parked; requires Wed's confirmation, no push performed.
- Real macOS and Docker Linux runtime — parked (Bash 3.2.57 Linux is recorded); static Bash scan only for macOS.
- Human manual Ledgerly UI visual/mobile and spreadsheet-open checks — parked (`Manual: not performed`).
- Further paid evaluations and a new external fresh-context rating — deferred/require separate approval and a pinned model.

## 9. Where to go next

- Read `RATING.md` and `RATING-EVIDENCE.md` for the recorded rating and evidence.
- Read `docs/adr/` for design decisions (0001-0008) and `evals/` for trigger and outcome cases.
- Compare with `memory-bank/plans/2026-11-30-skill-pipeline/research/open-source-comparison-2026-11-30.md` and `memory-bank/plans/2026-12-22-mega-improvement/research/`.

Then change one thing. Run `python scripts/verify.py`. Keep what survives.
