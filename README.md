# skills

Portable engineering skill set and operating pipeline. Bundles **17 skills**. Upstream snapshot date **2026-12-22**; release/validation date **2026-12-23**. Owner: Wed.

```text
recover -> discover -> define -> plan -> build -> verify -> learn
```

## Read first (fast path)

Read [RULES.md](RULES.md), [memory-bank/activeContext.md](memory-bank/activeContext.md) and [memory-bank/SESSION-INDEX.md](memory-bank/SESSION-INDEX.md), then only the latest `SESSION.md` entry. Full Recover order is in [PIPELINE.md](PIPELINE.md) (`projectbrief.md` -> `activeContext.md` -> `SESSION-INDEX.md` -> latest `SESSION.md` entry -> `master-plan.md`). Read plan artifacts only for the active feature.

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
| project | `--target project` | `$PWD/.agents/skills` (17 skills + 10 wrappers) | `.agents/commands/` (standalone; no `.opencode/commands/`); `--payload` writes `.opencode/commands/` + `.agents/commands/` for the 17 bundled skills |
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

Flags: `--target`, `--dest`, `--commands`, `--payload`, `--dry-run`, `--force`, `--home`. `--target project` writes under `$PWD/.agents` unless `--dest` is given; `--target all` includes `project` in `$PWD/.agents`. `--payload` keeps `.agents/skills/` to the 17 bundled skills (10 raw commands in `.opencode/commands/` and `.agents/commands/`); standalone installs add 10 wrappers. **Guard:** explicit `--dest`, `--commands` or `--payload` paths resolving to filesystem roots or both configured and actual OS home directories (`HOME`, `USERPROFILE`, `Path.home`) are refused before writing; legitimate subdirectories under home are allowed. Normal subdirectories and home targets are unchanged.

Quick start: `./install.sh --target omp --payload /path/to/repo`, then run `/setup` once there. Or copy a blank feature: `mkdir -p memory-bank/plans/<feature> && cp -R templates/. memory-bank/plans/<feature>/`.

Runtime proofs: `evidence/{runtime,bash32,docker}-2026-12-23.md`; macOS/remote CI parked; no push.

## Commands and layout

Commands in `.opencode/commands/` (copied to `.claude/commands/`, `~/.omp/agent/commands/`): `/pipeline`, `/setup`, `/recover`, `/discover`, `/define`, `/plan`, `/build`, `/verify`, `/converge`, `/learn`.

| Path | What it is |
|---|---|
| `install.py`, `install.sh`, `install.ps1` | Copy-only installer and wrappers |
| `scripts/` | `verify.py` (single stdlib sensor; categories `installer`, `verification`, `ci`, `supply-chain`, `bundle`, `context`, `mechanisms`, `docs`, `closure`), `verify_feature.py`, `validate_memory_bank.py`, `eval_skills.py`, `new_verification_skill.py`, `render-command-skill.py`, `sync-skills.py` |
| `templates/` | Blank discovery/spec/tickets/plan/principles/risks/verification/convergence/features/TDD/AGENTS/`verify-app.md` |
| `evals/` | Trigger/outcome cases and recorded results |
| `docs/` | ADRs 0001–0008; [rating history](docs/rating-history.md), [evidence history](docs/evidence-history.md) |
| `memory-bank/` | Live bank: state, index, plans, logs, archive |
| `pages/skills-pipeline.html` | Rendered explainer |
| 17 skill folders | Upstream snapshots ([MANIFEST.md](MANIFEST.md)) |
| [optional/writing-plans/](optional/writing-plans/) | Optional; not bundled/installed/counted |

## Verification and evals

```bash
python scripts/verify.py
python scripts/verify.py --check docs   # one category
python scripts/verify_feature.py 2026-12-22-mega-improvement
python scripts/validate_memory_bank.py
python scripts/eval_skills.py --static
python scripts/eval_skills.py --outcome
bash scripts/verify.sh                 # compatibility wrapper where Bash exists
```

On Windows run the same `python` commands. Counts come from command output / `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/docs-trim-2026-12-23.md` / the latest `SESSION` `Verified` entry. `verify_feature.py` fails closed on blank/missing/failing gates.

The opt-in `--live` runner is paid and requires a pinned model. Recorded 2026-12-23: synthetic 68×3 204/204 historical; raw rerun 203/204 trials; real-menu DeepSeek 32/32 cases/96/96 trials (`evals/results-live-2026-12-23-realmodel.md`); GLM-5.4 32/32/95/96 trials, one false-positive, 0 errors (`evals/results-live-2026-12-23-realmodel-glm-5.4.md`); copilot 27/32/69/96 (provider-limited). Task A/B 12 runs: 0.0 pp lift/0 skill reads; no capability claim. Further paid runs need approval + pinned model.

## Current rating and evidence

Current recorded rating: independent external fresh-context **86.0/100 (B)** at frozen commit W `8b0644e4c36b2bbd1e4df3b60e2322a7278adbc4` (rater-9, 2026-12-23; raw report `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/rater/raw-report-2026-12-23-final-verdict-4.md`, 25,711 B sha256 `d1f5da11...`; prompt/metadata `prompt-2026-12-23-final-verdict-4.md`/`metadata-2026-12-23-final-verdict-4.md`; W14.0/I13.5/V17.0/S13.5/C8.0/Cont8.5/Docs8.0/Eval3.5; high confidence ~0.85; no P0; no Grade A claim). W is the rated tree; next external rating follows the final frozen commit.

- Breakdown/gaps/next actions: [RATING.md](RATING.md); evidence pack: [RATING-EVIDENCE.md](RATING-EVIDENCE.md).
- Historical ratings (88.5/B at T `00655c0`, 87.0/B at R `cd6f05b`, 85.0/B at P `aa19cf3`, 87.0/B at M `45fe1bc`, 85.5/B at K `ecff964`, 88.0/B, 86.5/B, 84.0/B, plain-agent 85/B, 2026-11-30 baseline): [docs/rating-history.md](docs/rating-history.md); evidence/review chain: [docs/evidence-history.md](docs/evidence-history.md).
- **Provenance (current):** **17/17 commits/folder trees verified online** (16 `mattpocock/skills` + private `wedsamuel1230/hook` via authenticated `gh`); **16/17 upstream-identical bodies**; `memory-bank-management` is an intentional local fork (6 shared content diffs, 17 CRLF/LF-only, local preserved `LICENSE`/`agents/openai.yaml`, upstream 4 `.pyc`, both absent `templates.obsidian/`; `body_sha256` local snapshot; `sync-skills.py --check` offline/local-only; Option B in NOTICE/MANIFEST). Evidence: `evidence/{provenance,hook-upstream-diff}-2026-12-23.md`.
- **Ledgerly validation** (`D:/Github/skills-e2e-project-2026-12-23`, `49c3cc0`: 60 tests, 10/10 gates, pack 28/28 normalized parity, 24/28 raw-byte): `evidence/e2e/ledgerly-summary.md`.
- **GLM/implement-spec (post-P; no rating change):** GLM-5.4 real-menu 32/32 cases, **95/96 trials**, one false-positive (`evals/results-live-2026-12-23-realmodel-glm-5.4.md`); `implement-spec` temp-clone PASS (T1→T2 fresh sessions, 39→41→44 tests, 15-15→46-46 contract, `check.py` OK; temp only, **not production Ledgerly**): `evidence/implement-spec-2026-12-23.md`, 38 files/678,598 B artifacts under `evidence/implement-spec/`; synthetic 8-skill menu/single prompt.
- **Skill-following A/B:** #1 `evidence/live/skill-following-ab-2026-12-23.md` null 0/3 vs 0/3 (rubric unchanged; single model/n=3/structural regex; kit `skill://grilling` vs bundled `skill://grill-me`; no capability claim). #2 `evidence/live/skill-following-ab-2-2026-12-23.md` primary 0/3 vs 3/3, full 0/3 vs 2/3; **caveat** bold-numbered control markers give post-hoc sensitivity ~+33 pp (not primary); no general/task-outcome lift claim.
- Docs/context trim metrics/checks: `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/docs-trim-2026-12-23.md`.

## Upstream sync, provenance and supply chain

`sources.json` pins repos/paths/commit SHAs; `sources.lock.json` records tree/body hashes. 16 Matt skills pinned to `mattpocock/skills` `6634aff3...`; `memory-bank-management` from `wedsamuel1230/hook` `7c437cee...` (intentional local fork). `scripts/sync-skills.py` is symlink-safe, applies `overrides/descriptions.json` deterministically, preserves `preserve` files (per-skill `LICENSE`), supports `--check`/`--dry-run`.

```bash
python scripts/sync-skills.py --check
python scripts/sync-skills.py --dry-run
python scripts/verify.py --check supply-chain
```

Distribution is **copy-only**; files are copied, never installed through `npx` or `skills.sh`, and skill-provided install/bootstrap scripts are never run automatically. Audit pinned SHAs/lock hashes, per-skill `LICENSE`, `NOTICE.md` and sync PR diffs.

**Upstream divergence (`memory-bank-management`):** its upstream body references `uv run scripts/...` and a `templates.obsidian/` starter directory absent from the snapshot. It is an intentional local fork (6 shared content diffs, 17 CRLF/LF-only, local `LICENSE`/`agents/openai.yaml`, upstream 4 `.pyc`); the 16 Matt bodies are copied verbatim, the kit never auto-runs skill scripts, and own installer/verify/evals are stdlib-only with no `uv` requirement. Review skill scripts before use; see `NOTICE.md` and `evidence/hook-upstream-diff-2026-12-23.md`.

## Rules and licensing

- Do not edit root skill folders in place; local descriptions go in `overrides/descriptions.json`.
- One repo has one `memory-bank/`; plans/evidence live under `memory-bank/plans/<date>-<feature>/`.
- No push without Wed's confirmation.
- See [RULES.md](RULES.md) for always-on rules and [PIPELINE.md](PIPELINE.md) for gates.

Root docs/scripts are MIT ([LICENSE](LICENSE)); bundled skills keep upstream terms and each carries its `LICENSE`. See [NOTICE.md](NOTICE.md).
