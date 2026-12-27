# skills

Portable engineering skill set and operating pipeline. The repo bundles 22 skills. Snapshot date: 2026-11-30; EasyEDA skills added 2026-12-26. Owner: Wed.

`Wed` in these docs means the repo owner. Substitute your own name when you adopt the kit.

## Purpose

Another agent or machine can install this set and run the same flow:

```text
recover -> discover -> define -> plan -> build -> verify -> learn
```

## Layout

| Path | What it is |
|---|---|
| `AGENTS.md` | Bootstrap for an agent that opens this repo |
| `PIPELINE.md` | Stages 0-6 (Recover, Discover, Define, Plan, Build, Verify, Learn), each with a skill, artifact and gate |
| `MANIFEST.md` | The 22 bundled skills, their stage and source |
| `RATING.md` | Plain-agent rating, with the structured rubric as an appendix |
| `memory-bank/plans/2026-11-30-skill-pipeline/research/open-source-comparison-2026-11-30.md` | Comparison with five open-source skill repos and the S-grade path |
| `RATING-EVIDENCE.md` | Artifacts behind each rating claim |
| `install.sh` | Install skills and commands into omp, Claude Code, Codex, AntiGravity or a project-local directory |
| `sources.json` | Upstream repo and path for each bundled skill |
| `templates/` | Blank discovery, spec, tickets, plan, principles, risks, verification, convergence, features, TDD and AGENTS files |
| `scripts/` | `verify.sh`, `sync-skills.py`, `render-command-skill.py`, portable `verify-feature.sh`, `eval-skills.sh` |
| `evals/` | Static trigger matrix and its scope |
| `docs/adr/`, `docs/reviews/` | Durable decisions and review evidence |
| `memory-bank/` | Live project bank for this repo |
| `memory-bank/plans/2026-11-30-skill-pipeline/` | Spec, tickets, plan, TDD card, both playbooks, `discovery.md`, `principles.md`, `risks.md`, `verification.md` and `research/` |
| `pages/skills-pipeline.html` | Rendered explainer |
| 22 skill folders | Snapshots at the repo root; the full list is in `MANIFEST.md` |

## Default read policy

If `memory-bank/activeContext.md` exists, fast path: read it and `SESSION.md`. Full Recover order is in `PIPELINE.md` (projectbrief -> activeContext -> SESSION -> master-plan). Read `PIPELINE.md` only when a stage gate is unclear. Read plan artifacts only for the active feature.

## Slash commands

The repo ships commands in `.opencode/commands/`:

| Command | Stage |
|---|---|
| `/pipeline` | Route the current task to the earliest unfinished stage |
| `/setup` | Configure tracker, labels and domain docs |
| `/recover` | Read the bank and report state |
| `/discover` | Grill the frontier, then research primary sources |
| `/define` | Turn discovery into a spec |
| `/plan` | Cut tracer tickets with blocking edges |
| `/build` | Build one ticket with TDD |
| `/verify` | Audit acceptance rows and review the diff |
| `/converge` | Compare code with spec and append gaps |
| `/learn` | Write SESSION, log and lessons |

`install.sh` installs the same commands for each agent:

| Agent | Install target | Where the commands land | Invoke |
|---|---|---|---|
| omp | `--target omp` | `~/.omp/agent/commands/` | `/pipeline` |
| Claude Code | `--target claude` | `~/.claude/commands/` | `/pipeline` |
| Codex | `--target codex` | `~/.codex/skills/<name>/SKILL.md` | `$pipeline` or `/skills` |
| AntiGravity | `--target antigravity` | `~/.gemini/antigravity/skills/<name>/SKILL.md` | `/pipeline` |
| opencode | repo checkout | `.opencode/commands/` | `/pipeline` |
| project | `--target project` | `.agents/commands/` and `.agents/skills/` | per agent |

Codex and AntiGravity need skills, not commands. `scripts/render-command-skill.py` converts each command to a `SKILL.md` wrapper; the body is unchanged.

## Claude Code plugin

The repo is also a Claude Code plugin: `.claude-plugin/plugin.json` points at the skill folders and `.opencode/commands/`.

```bash
claude --plugin-dir /path/to/skills
```

## Install

From this repo:

```bash
./install.sh --target omp          # ~/.omp/agent/skills + commands
./install.sh --target claude       # ~/.claude/skills + commands
./install.sh --target codex        # ~/.codex/skills (command wrappers)
./install.sh --target antigravity  # ~/.gemini/antigravity/skills (command wrappers)
./install.sh --target project      # $PWD/.agents/skills + .agents/commands
./install.sh --target all          # all five targets
./install.sh --target project --dest /path/to/repo/.agents/skills
./install.sh --target omp --dry-run

# One command: skills plus the pipeline payload and commands
./install.sh --target omp --payload /path/to/repo
```

Then, once per target repo:

```bash
# 1. One command installs the payload: PIPELINE, templates, scripts, evals,
#    a bank skeleton, local skills and 10 commands.
./install.sh --target omp --payload /path/to/repo

# 2. Configure tracker, triage labels and domain docs
#    Run /setup inside that repo.

# 3. Or copy a blank feature folder by hand
mkdir -p /path/to/repo/memory-bank/plans/<feature>
cp -R templates/. /path/to/repo/memory-bank/plans/<feature>/
```

## Upstream sync

`sources.json` maps each bundled skill to its repository and path. `scripts/sync-skills.py` sparse-clones each source and replaces a skill folder only when its tree changed. Files listed in a skill's `preserve` stay in place; `memory-bank-management/LICENSE` is one.

The `sync-skills` workflow runs every Monday at 03:00 UTC and on manual dispatch. It runs `scripts/verify.sh` before it commits. Set the `SKILLS_SYNC_TOKEN` secret to a fine-grained PAT with read access to `wedsamuel1230/hook`; without it, that private source is skipped and the public sources still sync.

To run the sync by hand:

```bash
GH_TOKEN=$(gh auth token) SKILLS_SYNC_TOKEN=$(gh auth token) python3 scripts/sync-skills.py
./scripts/verify.sh
```

## Rules

- Treat the skill folders as a snapshot. Refresh from upstream; do not fork silently.
- One repo has one `memory-bank/`.
- Discovery notes, research, specs, tickets, plans, risks, verification and TDD cards live in `memory-bank/plans/<date>-<feature>/`.
- Cross-project decisions go to the agent's wiki, not a project bank.
- Do not push this repo to a remote without Wed's confirmation.

## Licensing

See `NOTICE.md` for the source and licence of each bundled skill. The original docs and scripts in this repo are MIT; see `LICENSE`. Bundled skills keep their upstream terms.
