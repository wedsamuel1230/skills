# Tech Context

Optional context. Read when installing or changing tooling.

## Harnesses and target paths

- omp: `~/.omp/agent/skills` + `~/.omp/agent/commands`.
- Claude Code: `~/.claude/skills` + `~/.claude/commands`.
- Codex: `~/.agents/skills` (canonical); legacy `~/.codex/skills` still loads but is deprecated.
- AntiGravity: `~/.gemini/config/skills` (canonical); legacy `~/.gemini/antigravity/skills` is IDE-only.
- Project-local: `.agents/skills` + `.agents/commands` (`--target project`).
- Project commands in this repo live in `.opencode/commands/`.

## Tooling

- Python >= 3.9 standard library only for `install.py`, `scripts/verify.py`, `scripts/verify_feature.py`, `scripts/validate_memory_bank.py`, `scripts/eval_skills.py`, `scripts/new_verification_skill.py`, `scripts/sync-skills.py`, `scripts/wed_config.py`, `scripts/wed_bootstrap.py`, `scripts/eval_regressions.py` and `scripts/eval_jev_shadow.py` (the Jev skill script under `packs/wed-mode/skills/jev-decision-gate/scripts/jev_decide.py` calls OpenCode Go only when invoked).
- wed-mode pack: 7 local MIT skills under `packs/wed-mode/skills/`, one repo config `docs/agents/wed-config.json`, `/wed` command, 7 verbatim playbooks, light bootstrap (index + L1/L2/L3 only), Jev shadow PENDING (no key; auto disabled; dangerous ops never authorized).
- No `uv`, network or `/tmp` requirement for local checks; temp directories use `tempfile`.
- Windows, macOS and Linux supported. `install.ps1` is the Windows PowerShell wrapper; `install.sh` is the Unix wrapper.
- Bash is optional, only for the compatibility wrappers (`install.sh`, `scripts/verify.sh`, `scripts/verify-feature.sh`, `scripts/eval-skills.sh`).
- A browser-downloaded ZIP on Windows may need `Unblock-File .\install.ps1` or a one-shot `powershell -ExecutionPolicy Bypass -File .\install.ps1`; never change global execution policy.
- Node 20+ only for the optional `answer-me-with-html` page.

## Install model

- Copy-only distribution: copy files, never `npx`, `skills.sh` or skill-provided scripts.
- Flags: `--target`, `--dest`, `--commands`, `--payload`, `--dry-run`, `--force`, `--home`.
- Explicit `--dest`/`--commands`/`--payload` paths resolving to filesystem roots or both configured and actual OS home directories (`HOME`/`USERPROFILE`/`Path.home`) are refused before writing; legitimate subdirectories under home are allowed. `--home` roots are refused before writing.
- Skill bodies are upstream snapshots; local frontmatter descriptions live in `overrides/descriptions.json` and are applied deterministically by sync.
- Per-skill `LICENSE` files are preserved; `sources.json` pins commit SHAs and `sources.lock.json` records tree/body hashes.

## Constraints

- No service, database or embeddings.
- Skills are snapshots; refresh from upstream via reviewed sync PRs.
- The zip excludes `.git`; the repo keeps history.
- A private remote is created only after the owner confirms.

## Verify and evals

```bash
python scripts/verify.py
python scripts/verify.py --check docs   # categories: installer|verification|ci|supply-chain|bundle|context|mechanisms|docs|closure|real-project
python scripts/verify_feature.py 2026-12-23-real-project-a-grade
python scripts/verify_feature.py 2026-12-22-mega-improvement
python scripts/validate_memory_bank.py
python scripts/eval_skills.py --static
python scripts/eval_skills.py --outcome
python scripts/wed_config.py --validate docs/agents/wed-config.json
python scripts/wed_bootstrap.py --check
python scripts/eval_regressions.py --check
python scripts/eval_regressions.py --run
python scripts/eval_jev_shadow.py --check
python -m unittest discover -s evals/wed_mode -p 'test_*.py'
python -m unittest discover -s evals/jev_gate -p 'test_*.py'
```
Jev shadow live is PENDING: `scripts/eval_jev_shadow.py --live` needs `OPENCODE_API_KEY` (or `OPENCODE_GO_API_KEY`) and Wed approval; it never enables auto automatically. No key or raw state is stored in the repo.

The live eval runner (`python scripts/eval_skills.py --live`) is opt-in and paid with an explicit model; no paid calls run in local verification. Recorded evidence: original `evals/results-live-2026-12-23.md` is historical aggregate-only and annotated by `evals/results-live-2026-12-23.NOTE.md`; official raw-backed rerun `results-live-2026-12-23-rerun.md` recorded 68/68 cases ≥0.5 and 203/204 trials (raw JSONL preserved, no cherry-pick); authoritative real-menu `results-live-2026-12-23-realmodel.md` covers only the 8 model-invocable skills (32 cases, 36 manual-only cases skipped): DeepSeek 32/32 cases/96/96 trials, GLM-5.4 **95/96 trials** with one false-positive negative, Copilot provider-limited 69/96 trials (27 token-cap failures). Task A/B 12 runs recorded 0.0 pp lift/0 skill reads; skill-following A/B #1 null 0/3 vs 0/3 and #2 primary 0/3 vs 3/3 with n=3/bold-marker caveat (~33 pp, not primary); implement-spec was a temp-clone exercise only (**not production** Ledgerly). No general/task-outcome lift claim; further paid evaluations need approval and a pinned model. On Windows run the same `python` commands; the `.sh` wrappers are optional.
