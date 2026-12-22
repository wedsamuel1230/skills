# skills

Portable engineering skill set and operating pipeline. The repo bundles **17 skills**. Snapshot date: **2026-12-22**. Owner: Wed.

`Wed` in these docs means the repo owner. Substitute your own name when you adopt the kit.

## Purpose

Another agent or machine can install this set and run the same flow:

```text
recover -> discover -> define -> plan -> build -> verify -> learn
```

## Layout

| Path | What it is |
|---|---|
| `AGENTS.md` | Slim bootstrap for an agent that opens this repo |
| `RULES.md` | Always-on hard rules that survive context resets and subagent spawns |
| `GLOSSARY.md` | Repo terms used across the pipeline, plans and ADRs |
| `PIPELINE.md` | Stages 0-6 (Recover, Discover, Define, Plan, Build, Verify, Learn), each with a skill, artifact and gate |
| `single-session.md` | One-context playbook for a change that can close today without the full spec/ticket chain |
| `multi-session.md` | Multi-session playbook for work spanning sessions, tickets or parallel implementers |
| `MANIFEST.md` | The 17 bundled skills, their stage and source, plus optional/not-bundled entries |
| `RATING.md` | Fresh plain-agent rating (85/100, B) on the 2026-12-22 tree, with historical ratings and the structured rubric as an appendix |
| `RATING-EVIDENCE.md` | Artifacts behind each rating claim |
| `HANDOVER.md` | Start-here guide for a new agent or human |
| `install.py` | Cross-platform installer (Python >= 3.9 standard library, copy-only) |
| `install.sh`, `install.ps1` | Thin wrappers around `install.py` for Unix and Windows PowerShell |
| `sources.json` | Upstream repo, pinned commit SHA and path for each bundled skill |
| `sources.lock.json` | Recorded upstream tree/body hashes for provenance checks |
| `overrides/descriptions.json` | Local frontmatter description overrides, applied deterministically by sync |
| `scripts/` | `verify.py` (single sensor), `verify_feature.py` (fail-closed feature gates), `validate_memory_bank.py`, `eval_skills.py`, `new_verification_skill.py` (verify-<app> generator), `sync-skills.py`, `render-command-skill.py`, and compatibility `.sh` wrappers |
| `templates/` | Blank discovery, spec, tickets, plan, principles, risks, verification, convergence, features, TDD, AGENTS and `verify-app.md` files |
| `evals/` | Trigger cases for all 17 bundled skills, outcome cases and recorded results |
| `docs/adr/` | Durable decisions (ADRs 0001-0008) and review evidence |
| `memory-bank/` | Live project bank for this repo |
| `memory-bank/plans/2026-12-22-mega-improvement/` | Spec, tickets, plan, principles, risks, verification and research for the current improvement |
| `pages/skills-pipeline.html` | Rendered explainer |
| `optional/writing-plans/` | Optional skill, not installed or counted as bundled |
| 17 skill folders | Upstream snapshots at the repo root; the full list is in `MANIFEST.md` |

## Default read policy

If `memory-bank/activeContext.md` exists, fast path: read it and `SESSION.md`. Full Recover order is in `PIPELINE.md` (projectbrief -> activeContext -> SESSION -> master-plan). Read `PIPELINE.md` only when a stage gate is unclear. Read plan artifacts only for the active feature. Read `RULES.md` first when acting as an agent.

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

## Install targets

`install.py` supports these targets; `install.sh` and `install.ps1` accept the same flags.

| Agent | Target flag | Skills directory | Commands / invocation |
|---|---|---|---|
| omp | `--target omp` | `~/.omp/agent/skills` | `~/.omp/agent/commands/`; `/pipeline` |
| Claude Code | `--target claude` | `~/.claude/skills` | `~/.claude/commands/`; `/pipeline` |
| Codex | `--target codex` | `~/.agents/skills` | `$pipeline` or `/skills`; legacy `~/.codex/skills` still loads but is deprecated |
| AntiGravity | `--target antigravity` | `~/.gemini/config/skills` | `/pipeline`; legacy `~/.gemini/antigravity/skills` is IDE-only |
| opencode | repo checkout | `.opencode/commands/` | `/pipeline` |
| project | `--target project` | `.agents/skills` | `.agents/commands/` |
| all | `--target all` | all five install targets | per agent |

Flags: `--target`, `--dest`, `--commands`, `--payload`, `--dry-run`, `--force`, `--home`.

Commands are copied for omp, Claude Code and project targets. Codex and AntiGravity are skill-first; use `$skill`/`/skills` or the slash command supported by your version. `scripts/render-command-skill.py` can render a command as a `SKILL.md` wrapper without changing its body.

## Install

Python >= 3.9 is the only runtime prerequisite. The installer copies files only; it never runs `npx`, `skills.sh` or skill-provided scripts.

### Unix (macOS / Linux)

```bash
./install.sh --target omp          # ~/.omp/agent/skills + commands
./install.sh --target claude       # ~/.claude/skills + commands
./install.sh --target codex        # ~/.agents/skills (legacy ~/.codex/skills documented)
./install.sh --target antigravity  # ~/.gemini/config/skills
./install.sh --target project      # $PWD/.agents/skills + .agents/commands
./install.sh --target all          # all five targets
./install.sh --target project --dest /path/to/repo/.agents/skills
./install.sh --target omp --dry-run

# One command: skills plus the pipeline payload and commands
./install.sh --target omp --payload /path/to/repo
```

The same CLI is available directly:

```bash
python install.py --target omp
```

### Windows PowerShell

```powershell
.\install.ps1 --target omp
.\install.ps1 --target claude
.\install.ps1 --target codex
.\install.ps1 --target antigravity
.\install.ps1 --target project
.\install.ps1 --target all
.\install.ps1 --target omp --payload C:\path\to\repo
```

A ZIP downloaded through a browser may be marked as from the internet. Either unblock it once:

```powershell
Unblock-File .\install.ps1
```

or run a one-shot bypass without changing the machine's policy:

```powershell
powershell -ExecutionPolicy Bypass -File .\install.ps1 --target omp
```

Do not tell users to change the global execution policy. From cmd or any shell you can also run:

```powershell
python install.py --target omp
```

### Start a target repo

Once per target repo:

```bash
# 1. One command installs the payload: PIPELINE, RULES/AGENTS templates,
#    single-session.md/multi-session.md playbooks, scripts, evals, a bank
#    skeleton, local skills and 10 commands.
./install.sh --target omp --payload /path/to/repo

The payload keeps `.agents/skills/` to the 17 bundled skill folders and writes the ten commands to both `.opencode/commands/` and `.agents/commands/`. That holds for `--target project --payload` too, which does not add command-skill wrapper folders to `.agents/skills/`.

# 2. Configure tracker, triage labels and domain docs
#    Run /setup inside that repo.

# 3. Or copy a blank feature folder by hand
mkdir -p /path/to/repo/memory-bank/plans/<feature>
cp -R templates/. /path/to/repo/memory-bank/plans/<feature>/
```

On PowerShell use `mkdir` and `Copy-Item -Recurse templates\* ...` or the installer's payload flag.

## Claude Code plugin

The repo is also a Claude Code plugin: `.claude-plugin/plugin.json` points at the skill folders and `.opencode/commands/`.

```bash
claude --plugin-dir /path/to/skills
```

## Upstream sync and provenance

`sources.json` maps each bundled skill to its repository, path and a full commit SHA. The 16 Matt Pocock skills are pinned to `mattpocock/skills` commit `6634aff3416b6cd9cc6ac825ab68349096ff35eb`; `memory-bank-management` comes from `wedsamuel1230/hook` (`.agents/skills/memory-bank-management`). `sources.lock.json` records upstream tree/body hashes; if a private source cannot be reached, the lockfile documents the pending pin in `pending_pins` rather than silently floating.

`scripts/sync-skills.py` is symlink-safe, applies `overrides/descriptions.json` deterministically, preserves files listed under `preserve` (including per-skill `LICENSE` files), and supports a check mode. Skill bodies remain upstream snapshots; only the declared frontmatter descriptions differ, and `NOTICE.md` documents that adaptation.

The weekly `sync-skills` workflow opens a **reviewed pull request** when the tree changes; it never pushes directly to `main`. The PR records upstream SHAs and the diff.

Run the checks and refresh by hand:

```bash
python scripts/sync-skills.py --check
python scripts/sync-skills.py --dry-run
GH_TOKEN=$(gh auth token) SKILLS_SYNC_TOKEN=$(gh auth token) python scripts/sync-skills.py
python scripts/verify.py --check supply-chain
```

## Verification

`scripts/verify.py` is the single computational sensor. It uses only the Python standard library and needs no `uv` or network access.

```bash
python scripts/verify.py
python scripts/verify.py --check docs   # one category: installer|verification|ci|supply-chain|bundle|context|mechanisms|docs|closure
python scripts/verify_feature.py 2026-12-22-mega-improvement
python scripts/validate_memory_bank.py
```

The default run covers all categories plus the static/outcome evals and current feature gates. Categories: `installer`, `verification`, `ci`, `supply-chain`, `bundle`, `context`, `mechanisms`, `docs`, `closure`. `scripts/verify_feature.py` fails closed on pending, missing or blank gates. Compatibility wrappers `scripts/verify.sh` and `scripts/verify-feature.sh` delegate to the Python entry points with the same exit codes.

Project-local verification skills generated by `scripts/new_verification_skill.py <app>` (default `.agents/skills/verify-<app>/SKILL.md`) coexist with the 17 bundled skills: payload `scripts/eval_skills.py --static` excludes `verify-*` folders from bundled-skill membership, while repo layout still enforces exactly 17 root skills.

On Windows run the same `python` commands from PowerShell or cmd. If you only have the wrapper, `bash scripts/verify.sh` remains available where Bash is installed.

## Evals

`evals/cases.json` covers all 17 bundled skills with positive, near-miss negative and Cantonese/mixed-language cases, split into train and held-out sets. `evals/outcome_cases.json` holds deterministic kit-gate outcome checks.

```bash
python scripts/eval_skills.py --static     # schema, coverage and description budget gate
python scripts/eval_skills.py --outcome    # deterministic kit-gate outcome checks
python scripts/eval_skills.py --live       # opt-in, paid, 3-trial runner
```

The bounded live trigger eval was run on 2026-12-23 on pinned `opencode-go/deepseek-v4.1-flash` (`omp/19.8.9`, 3 trials/case): exit 0, **68/68** cases, **204/204** trials, all 17 skills average **1.00**. Results and limits are in `evals/results-live-2026-12-23.md` and `RATING-EVIDENCE.md`; it is a single-model synthetic-menu result, not task-level A/B lift. Task-level A/B, live Codex/AntiGravity runtime checks, and remote CI remain parked. The fresh plain-agent rating (85/100, B) is recorded in `RATING.md`; no Grade A or new score is claimed.

## Optional: writing-plans

`optional/writing-plans/` keeps the upstream `obra/superpowers` skill for users who want its plan format. It is not bundled, installed or counted in the 17 skills. It requires external `superpowers:*` skills (`using-git-worktrees`, `subagent-driven-development`, `executing-plans`) and writes plans to `docs/superpowers/plans/`; the kit's `/plan` writes the authoritative plan under `memory-bank/plans/`.

## Supply-chain warning

Distribution is **copy-only**: files are copied, never installed through `npx` or `skills.sh`, and skill-provided install scripts are never executed automatically. In December 2026 JFrog reported a campaign distributing roughly 10,000 malicious skills through auto-running install scripts, including a spoofed trending skill. Verify provenance before adopting any skill set:

- Prefer this repo's pinned `sources.json` SHAs and `sources.lock.json` hashes.
- Check per-skill `LICENSE` files and `NOTICE.md`.
- Review sync PR diffs; never auto-merge unattended.
- Do not run downloaded scripts blindly on Windows or anywhere else.

## Rules

- Treat the skill folders as upstream snapshots. Refresh from upstream; do not fork silently.
- Local description changes live in `overrides/descriptions.json`; never edit skill bodies in place.
- One repo has one `memory-bank/`.
- Discovery notes, research, specs, tickets, plans, risks, verification and TDD cards live in `memory-bank/plans/<date>-<feature>/`.
- Cross-project decisions go to the agent's wiki, not a project bank.
- Do not push this repo to a remote without Wed's confirmation.
- Read `RULES.md` for the always-on hard rules.

## Licensing

See `NOTICE.md` for the source and licence of each bundled skill. The original docs and scripts in this repo are MIT; see `LICENSE`. Bundled skills keep their upstream terms and each bundled skill folder carries its `LICENSE`.
