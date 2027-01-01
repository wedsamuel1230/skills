# skills

Portable engineering skill set and operating pipeline. Bundles **28 skills**: 21 upstream/core skills (17 pipeline skills including the `memory-bank-management` local fork + 4 EasyEDA/PCB reference skills added 2026-12-26) and **7 wed-mode pack skills** under `packs/wed-mode/` added 2027-01-01. Upstream snapshot date **2026-12-22**; release/validation date **2026-12-23** (kit base); wed-mode pack date 2027-01-01. Owner: Wed.

```text
recover -> discover -> define -> plan -> build -> verify -> learn
```

## Read first (fast path)

Read [RULES.md](RULES.md), [memory-bank/activeContext.md](memory-bank/activeContext.md) and [memory-bank/SESSION-INDEX.md](memory-bank/SESSION-INDEX.md), then only the latest `SESSION.md` entry. Full Recover order is in [PIPELINE.md](PIPELINE.md). Read plan artifacts only for the active feature.

- [HANDOVER.md](HANDOVER.md) guide; [AGENTS.md](AGENTS.md) bootstrap; [GLOSSARY.md](GLOSSARY.md) terms; [MANIFEST.md](MANIFEST.md) inventory; [NOTICE.md](NOTICE.md) provenance/licensing; [RATING.md](RATING.md)/[RATING-EVIDENCE.md](RATING-EVIDENCE.md) verdict/evidence.
- [single-session.md](single-session.md) one-context work; [multi-session.md](multi-session.md) tickets/sessions/parallel implementers; `SESSION.md` append-only history (`archive/sessions-2026.md` older).

Core pipeline skills: `grilling`, `grill-with-docs`, `domain-modeling`, `research`, `to-spec`, `to-tickets`, `implement`, `implement-spec`, `tdd`, `code-review`, `retro`, `handoff`, `setup-mattpocock-skills`, `triage`, `codebase-design`, `writing-for-agents`, `memory-bank-management`. wed-mode pack skills: `wed-mode`, `setup-wed-skills`, `reflect-wed-skills`, `meditate-wed-skills`, `diagnosing-wed-skills`, `explain-wed-skills`, `jev-decision-gate`. Locally generated `verify-<app>` skills are excluded from the 28-skill count.

## Install

Python >= 3.9 is the only prerequisite. Installation is copy-only; it never runs `npx`, `skills.sh` or skill-provided scripts.

| Target | Flag | Skill location | Commands |
|---|---|---|---|
| omp | `--target omp` | `~/.omp/agent/skills` | `~/.omp/agent/commands/`; `/pipeline` |
| Claude Code | `--target claude` | `~/.claude/skills` | `~/.claude/commands/`; `/pipeline` |
| Codex | `--target codex` | `~/.agents/skills` | `$pipeline` or `/skills` (legacy `~/.codex/skills` deprecated) |
| AntiGravity | `--target antigravity` | `~/.gemini/config/skills` | `/pipeline` (legacy `~/.gemini/antigravity/skills` IDE-only) |
| project | `--target project` | `$PWD/.agents/skills` (28 skills + 12 wrappers) | `.agents/commands/` (standalone; no `.opencode/commands/`); `--payload` writes `.opencode/commands/` + `.agents/commands/` for the 28 bundled skills |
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

Flags: `--target`, `--dest`, `--commands`, `--payload`, `--dry-run`, `--force`, `--home`. `--target project` writes under `$PWD/.agents` unless `--dest` is given; `--target all` includes `project` in `$PWD/.agents`. `--payload` keeps `.agents/skills/` to the 28 bundled skills (12 raw commands in `.opencode/commands/` and `.agents/commands/`), copies pack metadata to `packs/wed-mode/`, and installs the editable pack copy; standalone installs add 12 wrappers. Recorded eval result documents stay in the kit repo and are not copied into the payload. **Guard:** explicit `--dest`, `--commands` or `--payload` paths resolving to filesystem roots or both configured and actual OS home directories (`HOME`, `USERPROFILE`, `Path.home`) are refused before writing; legitimate subdirectories under home are allowed. An explicit `--home` resolving to a filesystem root is also refused. Normal subdirectories and home targets are unchanged.

Quick start: `./install.sh --target omp --payload /path/to/repo`, then run `/setup` once there. Or copy a blank feature: `mkdir -p memory-bank/plans/<feature> && cp -R templates/. memory-bank/plans/<feature>/`.

Runtime proofs: `evidence/{runtime,bash32,docker}-2026-12-23.md`; macOS/remote CI parked; no push.

## Commands and layout

Commands in `.opencode/commands/` (copied to `.claude/commands/`, `~/.omp/agent/commands/`): `/pipeline`, `/setup`, `/recover`, `/discover`, `/define`, `/plan`, `/build`, `/verify`, `/converge`, `/learn`, `/easyeda`, `/wed`. Use `/wed` (or the user-invoked `wed-mode` skill) to match a playbook, classify L1/L2/L3 and route to existing skills.

| Path | What it is |
|---|---|
| `install.py`, `install.sh`, `install.ps1` | Copy-only installer and wrappers |
| `scripts/` | `verify.py` (single stdlib sensor; categories `installer`, `verification`, `ci`, `supply-chain`, `bundle`, `context`, `mechanisms`, `docs`, `closure`, `real-project`), `verify_feature.py`, `validate_memory_bank.py`, `eval_skills.py`, `new_verification_skill.py`, `render-command-skill.py`, `sync-skills.py`, `wed_config.py`, `wed_bootstrap.py`, `eval_regressions.py`, `eval_jev_shadow.py`, `pcb_v5/` (offline PCB verification controls) |
| `templates/` | Blank discovery/spec/tickets/plan/principles/risks/verification/convergence/features/TDD/AGENTS/`verify-app.md`, `wed-config.json`, `skill-contract.md`, `receipt.json`, `regression-case.json` |
| `evals/` | Trigger/outcome cases (28 skills, 12 commands), regression cases, Jev shadow cases, recorded results; `eval-pcb-numbers.sh`, `pcb_v5/`, `wed_mode/`, `jev_gate/` unit suites |
| `docs/` | ADRs 0001–0009; [context budget](docs/context-budget.md), [rating history](docs/rating-history.md), [evidence history](docs/evidence-history.md), [EasyEDA workflow](docs/easyeda-workflow.md), [PCB guardrails](docs/pcb-design-guardrails.md), [JLCPCB DFM](docs/pcb-dfm-jlcpcb.md), `pcb-numbers.json`, `agents/wed-config.json` |
| `memory-bank/` | Live bank: state, index, plans, logs, archive |
| `pages/skills-pipeline.html` | Rendered explainer |
| 21 root skill folders | Upstream/core snapshots ([MANIFEST.md](MANIFEST.md)) |
| `packs/wed-mode/` | Local 7-skill wed-mode pack: manifest, README, CHANGELOG, LICENSE, VERSION, SCOPE, `.out-of-scope`, changeset, lockfile, overrides and skills |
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
python scripts/wed_config.py --validate docs/agents/wed-config.json
python scripts/wed_bootstrap.py --check
python scripts/eval_regressions.py --check
python scripts/eval_jev_shadow.py --check          # offline; recorded live shadow: evals/results-jev-shadow-2027-01-01.json
python -m unittest discover -s evals/wed_mode -p 'test_*.py'
python -m unittest discover -s evals/jev_gate -p 'test_*.py'
./evals/eval-pcb-numbers.sh            # deterministic PCB numbers/placement eval
python -m unittest discover -s evals/pcb_v5 -p 'test_*.py'   # offline PCB v5 suite
bash scripts/verify.sh                 # compatibility wrapper where Bash exists
```

On Windows run the same `python` commands. Counts come from command output / `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/docs-trim-2026-12-23.md` / the latest `SESSION` `Verified` entry. `verify_feature.py` fails closed on blank/missing/failing gates.

The opt-in `--live` runner is paid and requires a pinned model; recorded runs/limits are in [evals/README.md](evals/README.md), `evals/results-live-2026-12-23.md` (historical aggregate-only note `evals/results-live-2026-12-23.NOTE.md`) and related recorded results under `evals/` (raw rerun, real-menu DeepSeek/GLM-5.4, provider-limited copilot; task A/B 12 runs 0.0 pp lift/0 skill reads). Further paid runs need approval + pinned model; no capability claim. Jev shadow live measurement (2027-01-01, `jev-1.16` via OpenCode Go): **20/20 correct, 0 errors, p95 728 ms, avg cost $0.00001927**; promotion gate passes. **Auto mode was enabled 2027-01-01 by explicit Wed approval** in `docs/agents/wed-config.json` `jev_auto` for playbook pick + L1/L2/L3 only (low confidence escalates to Wed; L3 never downgraded; Jev never authorizes dangerous operations). Summary: `evals/results-jev-shadow-2027-01-01.json`; offline validation passes.

## wed-mode pack

- Entry: `/wed` or user-invoked `wed-mode`; reads the principles index, matches one of 7 playbooks (PCB review, FYP debug, STT/TTS, competition, repo cleanup, IG audit, generic), copies steps verbatim and records skip reasons.
- Invocation axis: 5 new user-invoked skills (`wed-mode`, `setup-wed-skills`, `reflect-wed-skills`, `meditate-wed-skills`, `diagnosing-wed-skills`) never call another user-invoked skill; 2 model-invoked skills (`explain-wed-skills`, `jev-decision-gate`) are reusable discipline.
- Config: run `setup-wed-skills` once per repo to write `docs/agents/wed-config.json` (tracker, labels, docs/ADR/glossary locations, model roles, dangerous boundaries). The kit's own config is validated by `scripts/wed_config.py`.
- Jev: used only for playbook pick and L1/L2/L3; thresholds noul 0.7/0.3, choice 0.75, score confidence 0.65; low confidence goes to Wed; L3 is never downgraded; dangerous operations need exact-item Wed confirmation and Jev always returns `authorizes: false`. Fallback chain: Go Jev -> Console Jev -> main LLM -> human. Promotion gate: 20 labelled cases (`evals/jev_shadow_cases.json`); auto mode is enabled only when measured live (accuracy >= 0.90, p95 <= 2500 ms, avg cost <= $0.0005, no errors) and explicitly approved by Wed in `docs/agents/wed-config.json` `jev_auto` with approval/evidence (this repo enabled 2027-01-01: 20/20, 0 errors, p95 728 ms, avg cost $0.00001927, `evals/results-jev-shadow-2027-01-01.json`).
- Knowledge and upkeep: `explain-wed-skills` (how/why with labeled verified/inference/unknown evidence and sources+dates); `reflect-wed-skills` (correction -> regression case with catching test); `meditate-wed-skills` (weekly audit on a branch after backup); `diagnosing-wed-skills` (transcript line evidence -> regression case); contract/receipt/two-axis/converge references live inside the pack skills.
- Packaging: editable copy-first under `packs/wed-mode/`; no auto-update overwriting local changes; no telemetry. See [packs/wed-mode/README.md](packs/wed-mode/README.md) and [SCOPE.md](packs/wed-mode/SCOPE.md).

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

- Do not edit root skill folders in place; local descriptions go in `overrides/descriptions.json` (pack skills use `packs/wed-mode/overrides/descriptions.json`).
- Invocation axis: a user-invoked skill must never call another user-invoked skill; name it and tell Wed to run it.
- Dangerous operations need exact-item Wed confirmation; Jev never authorizes install/delete/purchase/login/publish/register/order/remote writes; secrets never go into Jev state or commits.
- One repo has one `memory-bank/`; plans/evidence live under `memory-bank/plans/<date>-<feature>/`.
- No push without Wed's confirmation.
- See [RULES.md](RULES.md) for always-on rules and [PIPELINE.md](PIPELINE.md) for gates.

Root docs/scripts are MIT ([LICENSE](LICENSE)); bundled skills keep upstream terms and each carries its `LICENSE`. See [NOTICE.md](NOTICE.md).
