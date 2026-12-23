# skills

Portable engineering skill set and operating pipeline. The repo bundles **17 skills**. Upstream skill snapshot date: **2026-12-22** (release/validation date: **2026-12-23**). Owner: Wed.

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
| `RATING.md` | Current external fresh-context verdict (87.0/100, B) at frozen snapshot M `45fe1bc`; historical 85.5/B at K `ecff964`, 88.0/B on `eb5e88c`, 86.5/B on `4253dd7`, 84.0/B on `f95dfe4`, prior 85/B plain-agent on the 2026-12-22 tree, and earlier ratings |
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
| project | `--target project` | `$PWD/.agents/skills` (17 skills + 10 command wrappers) | `.agents/commands/` (10 raw commands) |
| all | `--target all` | all five install targets | per agent; includes `project` in `$PWD/.agents` |

Flags: `--target`, `--dest`, `--commands`, `--payload`, `--dry-run`, `--force`, `--home`.

Commands are copied for omp, Claude Code and project targets. Codex and AntiGravity are skill-first; use `$skill`/`/skills` or the slash command supported by your version. `scripts/render-command-skill.py` can render a command as a `SKILL.md` wrapper without changing its body.

`--target project` writes under `$PWD/.agents` unless `--dest` is given; standalone installs add 10 command-skill wrappers to `.agents/skills/` (`--payload` omits them). `--target all` includes `project` and also writes `.agents/` in `$PWD`, so run it from the intended repo or pass individual targets. `install.py` prints a stderr note in both cases.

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

Runtime evidence: Windows PowerShell 5.1, pwsh 7 and Git Bash; WSL Ubuntu Bash 5.2; real GNU Bash 3.2.57 built in WSL `/tmp` (`evidence/bash32-2026-12-23.md`: syntax 6/6, install omp/all exit 0, `verify.sh --check installer` 53/0, `verify.sh --check verification` 50/0, static 66/66); Docker Linux container proof on Docker Desktop 28.4.0 linux/amd64 (Debian 13, bash 5.2.37, Python 3.11.14: bash -n 6/6, install omp exit 0 17/10, installer 53/0, verification 50/0, static 66/66, feature help; `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/docker-2026-12-23.md`). macOS and remote CI remain parked; see `memory-bank/plans/2026-12-23-real-project-a-grade/verification.md`.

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

The payload keeps `.agents/skills/` to the 17 bundled skill folders and writes the ten commands to both `.opencode/commands/` and `.agents/commands/`; `--target project --payload` adds no wrappers. Use `--target omp --payload /path/to/repo` from the kit checkout rather than `--target all`, which includes project and writes `.agents/` into `$PWD`.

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

The bounded 68-case synthetic-menu trigger eval was run on 2026-12-23 on pinned `opencode-go/deepseek-v4.1-flash` (`omp/19.8.9`, 3 trials/case): exit 0, **68/68** cases, **204/204** trials, all 17 skills average **1.00** (`evals/results-live-2026-12-23.md`, historical aggregate-only artifact preserved unedited). The official raw-answer-backed rerun (`--raw`) recorded **68/68 cases ≥0.5, 203/204 trials** — `implement-pos-en-train` 2/3 (third trial chose `none`), implement avg **0.92**, other 16 skills 1.00; 204 raw JSONL records, 0 parse errors, 0 secrets, no cherry-pick (`evals/results-live-2026-12-23-rerun.md`; `evidence/live/raw-live-2026-12-23.jsonl.gz` sha256 `13c355b9...`). Those 68-case runs are historical synthetic-menu artifacts: 9 of 17 skills are `disable-model-invocation: true` command-driven manual-only skills and 36/68 cases targeted them. The authoritative **real-menu** auto-trigger run exposed only the 8 model-invocable skills and recorded **32/32 cases ≥0.5, 96/96 trials**, all 8 skills avg 1.00, 0 parse errors/secrets, 36 manual-only cases skipped (`evals/results-live-2026-12-23-realmodel.md`, sha256 `82c1ce32...`; `evidence/live/real-menu-2026-12-23.md`; raw JSONL `evidence/live/raw-live-realmodel-2026-12-23.jsonl.gz`, sha256 `f252bc7f...`). Manual-only skills are command-driven and not claimed auto-triggered. A second-model subset on `github-copilot/gpt-4o-mini` (24 calls) scored 11/12 cases ≥0.5, 18/24 correct, 2 parsed wrong, 4 unparseable, one 0/2 (`evals/results-live-copilot-gpt-4o-mini-2026-12-23.md`). A harness-level `omp` session observed `skill://grilling` loaded and followed; task-level A/B 12 runs (2 tasks × 2 arms × 3 trials) passed 6/6 vs 6/6 with **0.0 pp lift** (ceiling effect; no skill reads in kit runs; artifacts preserved under `evidence/live/artifacts/` — limits recorded) — `evidence/live/{harness,ab}-2026-12-23.md`; harness counts are **362/370** rendered `- ` bullet lines in the skill-listing section excluding the 3 preamble rule bullets (total **365/373**), with **286/294** parsed `<skills>` entries. Real Bash 3.2.57 Linux proof is recorded (`evidence/bash32-2026-12-23.md`), and Docker Linux proof is recorded (`evidence/docker-2026-12-23.md`: Docker Desktop 28.4.0, Debian 13, bash 5.2.37, Python 3.11.14; installer 53/0, verification 50/0, static 66/66, bash -n 6/6). The current recorded rating is **87.0/100 (B)** from the independent external fresh-context verdict on frozen snapshot M `45fe1bc51ee4d6998d0243859bbc9c95a97c89a8` (`evidence/rater/raw-report-2026-12-23-final-verdict.md`, sha256 `59ef7cc8...`; prompt/metadata final-verdict alongside); historical 85.5/100 (B) at K `ecff964`, 88.0/100 (B) at `eb5e88c`, 86.5/100 (B) at `4253dd7`, 84.0/100 (B) at `f95dfe4` and 85/100 (B) at `25a8f63` are retained. Round-6 docs integration: F-07 harness wording fixed as above; F-08 date explained as upstream snapshot 2026-12-22 vs release/validation 2026-12-23; Ledgerly current HEAD `49c3cc0` pack parity; SESSION archive latest 10. M archive `ee79d925...` (3,343,790 bytes, 475 entries/files, 19 `SKILL.md`) is historical/superseded; final release archive is built from this final post-round-6 frozen commit tree with external sidecar `D:/Github/skills-2026-12-23.zip.sha256` (no old numbers claimed current). Review chain and appends are recorded in `evidence/kit-review-fresh.md`; next step is a new external fresh-context rating; no Grade A/new score is claimed. Remaining parked: live Codex/AntiGravity runtime, macOS, remote CI/push, human manual UI/spreadsheet checks, further paid evaluations and a new external fresh-context rating.

**Post-87.0/B evidence recorded in this tree (not self-scored; current recorded rating remains 87.0/B at frozen snapshot M `45fe1bc`):**

- **Provenance (partial independent):** `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/provenance-2026-12-23.md` — `mattpocock/skills` pinned commit `6634aff3416b6cd9cc6ac825ab68349096ff35eb` online HTTP 200, tree `a42d2c18...`, 16/16 upstream folder tree hashes and 16/16 SKILL.md body hashes match `sources.lock.json`; local 17/17 body hashes match lock; `wedsamuel1230/hook` pinned `7c437cee...` is private/inaccessible anonymously (GitHub API 404, anonymous git auth required, raw 404, `SKILLS_SYNC_TOKEN` unset), so 1/17 source remains credentialed verification; overall partial independent provenance, no full claim.
- **Second-model real-menu (provider-limited):** `evals/results-live-2026-12-23-realmodel-copilot.md` (sha256 `8fc4fd06...`), `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/live/real-menu-copilot-2026-12-23.md`, raw `evidence/live/raw-live-realmodel-copilot-2026-12-23.jsonl.gz` (sha256 `30ca64b5...`): `github-copilot/gpt-4o-mini`, 32 cases ×3 = 96 trials, **27/32 cases ≥0.5, 69/96 trials passed**; 27 provider HTTP 400 prompt-token-limit failures (23,905–24,902 prompt tokens vs 12,288 cap), all 69 completed trials correct, 36 manual-only skipped; honest provider-limited lower bound, not a clean capability comparison; real-menu mechanics demonstrated on two models. Raw reports/artifacts unedited; no Grade A claim.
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
