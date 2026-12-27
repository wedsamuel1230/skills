# skills

Portable engineering skill set and operating pipeline. Bundles **21 skills** (17 pipeline skills + 4 EasyEDA/PCB reference skills added 2026-12-26). Upstream snapshot date **2026-12-22**; release/validation date **2026-12-23**. Owner: Wed.

```text
recover -> discover -> define -> plan -> build -> verify -> learn
```

## Read first (fast path)

Read [RULES.md](RULES.md), [memory-bank/activeContext.md](memory-bank/activeContext.md) and [memory-bank/SESSION-INDEX.md](memory-bank/SESSION-INDEX.md), then only the latest `SESSION.md` entry. Full Recover order is in [PIPELINE.md](PIPELINE.md). Read plan artifacts only for the active feature.

- [HANDOVER.md](HANDOVER.md) guide; [AGENTS.md](AGENTS.md) bootstrap; [GLOSSARY.md](GLOSSARY.md) terms; [MANIFEST.md](MANIFEST.md) inventory; [NOTICE.md](NOTICE.md) provenance/licensing; [RATING.md](RATING.md)/[RATING-EVIDENCE.md](RATING-EVIDENCE.md) verdict/evidence.
- [single-session.md](single-session.md) one-context work; [multi-session.md](multi-session.md) tickets/sessions/parallel implementers; `SESSION.md` append-only history (`archive/sessions-2026.md` older).

Pipeline skills: `grilling`, `grill-with-docs`, `domain-modeling`, `research`, `to-spec`, `to-tickets`, `implement`, `implement-spec`, `tdd`, `code-review`, `retro`, `handoff`, `setup-mattpocock-skills`, `triage`, `codebase-design`, `writing-for-agents`, `memory-bank-management`; locally generated `verify-<app>` skills are excluded from the 17-skill count.

## Install

Python >= 3.9 is the only prerequisite. Installation is copy-only; it never runs `npx`, `skills.sh` or skill-provided scripts.

| Target | Flag | Skill location | Commands |
|---|---|---|---|
| omp | `--target omp` | `~/.omp/agent/skills` | `~/.omp/agent/commands/`; `/pipeline` |
| Claude Code | `--target claude` | `~/.claude/skills` | `~/.claude/commands/`; `/pipeline` |
| Codex | `--target codex` | `~/.agents/skills` | `$pipeline` or `/skills` (legacy `~/.codex/skills` deprecated) |
| AntiGravity | `--target antigravity` | `~/.gemini/config/skills` | `/pipeline` (legacy `~/.gemini/antigravity/skills` IDE-only) |
| project | `--target project` | `$PWD/.agents/skills` (21 skills + 11 wrappers) | `.agents/commands/` (standalone; no `.opencode/commands/`); `--payload` writes `.opencode/commands/` + `.agents/commands/` for the 21 bundled skills |
| all | `--target all` | all five targets | per agent; includes project in `$PWD/.agents` |

```bash
./install.sh --target omp                  # ~/.omp/agent/skills + commands
./install.sh --target project              # $PWD/.agents skills + commands
./install.sh --target all                  # all five targets
python install.py --target omp             # direct
./install.sh --target omp --payload /path/to/repo   # pipeline payload into a project
./install.sh --target omp --dry-run        # preview
```

Windows: `.\install.ps1 --target omp` (or `python install.py --target omp`); a browser-downloaded ZIP may need `Unblock-File` or `powershell -ExecutionPolicy Bypass -File .\install.ps1`; never change the global execution policy.

Flags: `--target`, `--dest`, `--commands`, `--payload`, `--dry-run`, `--force`, `--home`. `--target project` writes under `$PWD/.agents` unless `--dest` is given; `--target all` includes `project` in `$PWD/.agents`. `--payload` keeps `.agents/skills/` to the 21 bundled skills (11 raw commands in `.opencode/commands/` and `.agents/commands/`); standalone installs add 11 wrappers. Recorded eval result documents stay in the kit repo and are not copied into the payload. **Guard:** explicit `--dest`, `--commands` or `--payload` paths resolving to filesystem roots or both configured and actual OS home directories (`HOME`, `USERPROFILE`, `Path.home`) are refused before writing; legitimate subdirectories under home are allowed. An explicit `--home` resolving to a filesystem root is also refused. Normal subdirectories and home targets are unchanged.

Quick start: `./install.sh --target omp --payload /path/to/repo`, then run `/setup` once there. Or copy a blank feature: `mkdir -p memory-bank/plans/<feature> && cp -R templates/. memory-bank/plans/<feature>/`.

Runtime proofs: `evidence/{runtime,bash32,docker}-2026-12-23.md`; macOS/remote CI parked; no push.

## Commands and layout

Commands in `.opencode/commands/` (copied to `.claude/commands/`, `~/.omp/agent/commands/`): `/pipeline`, `/setup`, `/recover`, `/discover`, `/define`, `/plan`, `/build`, `/verify`, `/converge`, `/learn`, `/easyeda`.

| Path | What it is |
|---|---|
| `install.py`, `install.sh`, `install.ps1` | Copy-only installer and wrappers |
| `scripts/` | `verify.py` (single stdlib sensor; categories `installer`, `verification`, `ci`, `supply-chain`, `bundle`, `context`, `mechanisms`, `docs`, `closure`, `real-project`), `verify_feature.py`, `validate_memory_bank.py`, `eval_skills.py`, `new_verification_skill.py`, `render-command-skill.py`, `sync-skills.py`, `pcb_v5/` (offline PCB verification controls) |
| `templates/` | Blank discovery/spec/tickets/plan/principles/risks/verification/convergence/features/TDD/AGENTS/`verify-app.md` |
| `evals/` | Trigger/outcome cases and recorded results; `eval-pcb-numbers.sh` and `pcb_v5/` unit suite |
| `docs/` | ADRs 0001–0009; [context budget](docs/context-budget.md), [rating history](docs/rating-history.md), [evidence history](docs/evidence-history.md), [EasyEDA workflow](docs/easyeda-workflow.md), [PCB guardrails](docs/pcb-design-guardrails.md), [JLCPCB DFM](docs/pcb-dfm-jlcpcb.md), `pcb-numbers.json` |
| `memory-bank/` | Live bank: state, index, plans, logs, archive |
| `pages/skills-pipeline.html` | Rendered explainer |
| 21 skill folders | Upstream snapshots ([MANIFEST.md](MANIFEST.md)) |
| [optional/writing-plans/](optional/writing-plans/) | Optional; not bundled/installed/counted |

Historical evidence under `memory-bank/plans/*/evidence/` stays in the repository for audit but is excluded from release archives via `.gitattributes` `export-ignore`; this README links evidence/history rather than duplicating it.

## Verification and evals

```bash
python scripts/verify.py
python scripts/verify.py --check docs   # one category
python scripts/verify_feature.py 2026-12-23-real-project-a-grade
python scripts/validate_memory_bank.py
python scripts/eval_skills.py --static
python scripts/eval_skills.py --outcome
./evals/eval-pcb-numbers.sh            # deterministic PCB numbers/placement eval
python -m unittest discover -s evals/pcb_v5 -p 'test_*.py'   # offline PCB v5 suite
bash scripts/verify.sh                 # compatibility wrapper where Bash exists
```

On Windows run the same `python` commands. Counts come from command output / `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/docs-trim-2026-12-23.md` / the latest `SESSION` `Verified` entry. `verify_feature.py` fails closed on blank/missing/failing gates.

The opt-in `--live` runner is paid and requires a pinned model; recorded runs/limits are in [evals/README.md](evals/README.md), `evals/results-live-2026-12-23.md` (historical aggregate-only note `evals/results-live-2026-12-23.NOTE.md`) and related recorded results under `evals/` (raw rerun, real-menu DeepSeek/GLM-5.4, provider-limited copilot; task A/B 12 runs 0.0 pp lift/0 skill reads). Further paid runs need approval + pinned model; no capability claim.

## Current rating and evidence

Current recorded rating: **83.0/100 (B)** at AB `ca02cf9209097beda0d08ddb42d4dd7b6764f48a` (rater-11, 2026-12-23; raw report `evidence/rater/raw-report-2026-12-23-final-verdict-6.md`, 24,419 B sha256 `209049c5...`; prompt/metadata `final-verdict-6`; no P0; no Grade A claim). Criteria, gaps, next steps and full evidence: [RATING.md](RATING.md), [RATING-EVIDENCE.md](RATING-EVIDENCE.md); historical ratings/evidence: [docs/rating-history.md](docs/rating-history.md), [docs/evidence-history.md](docs/evidence-history.md).

- **Provenance:** 17/17 commits/folder trees verified online; 16/17 upstream-identical bodies; `memory-bank-management` intentional local fork (see Upstream divergence below; `evidence/{provenance,hook-upstream-diff}-2026-12-23.md`).
- **Evidence pointers (no rating change):** GLM-5.4 real-menu 32/32 cases, 95/96 trials, one false-positive (`evals/results-live-2026-12-23-realmodel-glm-5.4.md`); `implement-spec` temp-only PASS, not production (44 tests/46-46 contract; 38 files/678,598 B, `evidence/implement-spec-2026-12-23.md`); skill-following #1 null 0/3 vs 0/3 (`evidence/live/skill-following-ab-2026-12-23.md`), #2 primary 0/3 vs 3/3 with caveat ~33 pp (`evidence/live/skill-following-ab-2-2026-12-23.md`); Ledgerly `evidence/e2e/ledgerly-summary.md`; trim metrics `evidence/docs-trim-2026-12-23.md`.

## Upstream sync, provenance and supply chain

`sources.json` pins repos/paths/commit SHAs; `sources.lock.json` records tree/body hashes. 16 Matt skills pinned to `mattpocock/skills` `6634aff3...`; `memory-bank-management` from `wedsamuel1230/hook` `7c437cee...` (intentional local fork); the 4 EasyEDA/PCB reference skills are pinned to `easyeda/easyeda-api-skill` `9c1ae6ad...`, `easyeda/easyeda-format-skill` `c0ffeb4b...`, `zhoushoujianwork/easyeda-agent` `add9e801...` and `zhbi98/pcb-layout-design` `f316a680...`. `scripts/sync-skills.py` is symlink-safe, applies `overrides/descriptions.json` deterministically, preserves `preserve` files (per-skill `LICENSE`), supports `--check`/`--dry-run`.

```bash
python scripts/sync-skills.py --check
python scripts/sync-skills.py --dry-run
python scripts/verify.py --check supply-chain
```

Distribution is **copy-only**; files are copied, never installed through `npx` or `skills.sh`, and skill-provided install/bootstrap scripts are never run automatically. Audit pinned SHAs/lock hashes, per-skill `LICENSE`, `NOTICE.md` and sync PR diffs.

**Upstream divergence (`memory-bank-management`):** its upstream body references `uv run scripts/...` and a `templates.obsidian/` starter directory absent from the snapshot (`body_sha256` local snapshot). It is an intentional local fork (6 shared content diffs, 17 CRLF/LF-only, local `LICENSE`/`agents/openai.yaml`, upstream 4 `.pyc`); the 16 Matt bodies are copied verbatim, the kit never auto-runs skill scripts, and own installer/verify/evals are stdlib-only with no `uv` requirement. Review skill scripts before use; see `NOTICE.md` and `evidence/hook-upstream-diff-2026-12-23.md`.

## Rules and licensing

- Do not edit root skill folders in place; local descriptions go in `overrides/descriptions.json`.
- One repo has one `memory-bank/`; plans/evidence live under `memory-bank/plans/<date>-<feature>/`.
- No push without Wed's confirmation.
- See [RULES.md](RULES.md) for always-on rules and [PIPELINE.md](PIPELINE.md) for gates.

Root docs/scripts are MIT ([LICENSE](LICENSE)); bundled skills keep upstream terms and each carries its `LICENSE`. See [NOTICE.md](NOTICE.md).
