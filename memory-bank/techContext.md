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

- Python >= 3.9 standard library only for `install.py`, `scripts/verify.py`, `scripts/verify_feature.py`, `scripts/validate_memory_bank.py`, `scripts/eval_skills.py`, `scripts/new_verification_skill.py` and `scripts/sync-skills.py`.
- No `uv`, network or `/tmp` requirement for local checks; temp directories use `tempfile`.
- Windows, macOS and Linux supported. `install.ps1` is the Windows PowerShell wrapper; `install.sh` is the Unix wrapper.
- Bash is optional, only for the compatibility wrappers (`install.sh`, `scripts/verify.sh`, `scripts/verify-feature.sh`, `scripts/eval-skills.sh`).
- A browser-downloaded ZIP on Windows may need `Unblock-File .\install.ps1` or a one-shot `powershell -ExecutionPolicy Bypass -File .\install.ps1`; never change global execution policy.
- Node 20+ only for the optional `answer-me-with-html` page.

## Install model

- Copy-only distribution: copy files, never `npx`, `skills.sh` or skill-provided scripts.
- Flags: `--target`, `--dest`, `--commands`, `--payload`, `--dry-run`, `--force`, `--home`.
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
python scripts/verify.py --check docs   # categories: installer|verification|ci|supply-chain|bundle|context|mechanisms|docs|closure
python scripts/verify_feature.py 2026-12-22-mega-improvement
python scripts/validate_memory_bank.py
python scripts/eval_skills.py --static
python scripts/eval_skills.py --outcome
```

The live eval runner (`python scripts/eval_skills.py --live`) is opt-in and paid with an explicit model; the bounded 2026-12-23 run is recorded in `evals/results-live-2026-12-23.md` (one pinned model, 68/68 cases, 3/3 trials, all 17 skills avg 1.00; no task-level A/B). Further paid evaluations need approval and a pinned model. On Windows run the same `python` commands; the `.sh` wrappers are optional.
