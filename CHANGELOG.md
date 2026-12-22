# Changelog

All notable changes to this kit are documented here. Versions follow the plugin
version in `.claude-plugin/plugin.json`.

## [0.3.0] - 2026-12-22

### Added

- Cross-platform stdlib installer (`install.py` with thin `install.sh`/`install.ps1` wrappers) for omp, Claude Code, Codex, AntiGravity, and project targets, with `--target`, `--dest`, `--commands`, `--payload`, `--dry-run`, `--force`, and `--home`.
- Portable stdlib verification (`scripts/verify.py`, `scripts/verify_feature.py`, `scripts/validate_memory_bank.py`) with fail-closed `features.json` gates and thin shell wrappers.
- Pinned supply chain: `sources.lock.json` records upstream tree SHAs and description-independent body hashes; `scripts/sync-skills.py --check` verifies provenance and description parity offline.
- Reviewed weekly sync: `.github/workflows/sync-skills.yml` verifies before committing and opens a PR from `chore/sync-skills-<run_id>` instead of pushing to `main`.
- Per-skill `LICENSE` files for all bundled skills and `optional/writing-plans/`, plus `memory-bank-management/agents/openai.yaml`.
- Trigger and outcome evals covering all 17 bundled skills with near-miss negatives, Cantonese/mixed cases, and train/held-out flags; `overrides/descriptions.json` is the single source of truth for local descriptions.
- Verification-skill generator (`templates/verify-app.md`, `scripts/new_verification_skill.py`), Learn ladder and playbook-to-todo pipeline mechanisms, and root `RULES.md`.
- `CHANGELOG.md`.

### Changed

- GitHub Actions workflows cover `ubuntu-latest`, `macos-latest`, and `windows-latest` and pin `actions/checkout` and `astral-sh/setup-uv` to full commit SHAs; sync permissions are scoped to `contents: write` and `pull-requests: write`.
- `sources.json` pins `mattpocock/skills` and `wedsamuel1230/hook` to full commit SHAs; sync applies description overrides deterministically, preserves `LICENSE` and local metadata files, and rejects symlinks.
- Documentation, manifests, and counts updated for 17 bundled skills and the 2026-12-22 snapshot.
- Plugin version bumped to 0.3.0.

### Fixed

- Sync never follows symlinks or copies dangling links; `--force` is restricted to expected skill roots; installer paths with spaces work on all platforms.
- Codex and AntiGravity install targets use the current documented paths (`~/.agents/skills`, `~/.gemini/config/skills`).
- RATING arithmetic and gap numbering corrected.

### Removed

- `writing-plans` removed from the default bundle (now `optional/writing-plans/`) and `obra/superpowers` removed from `sources.json`; the default bundle no longer references unbundled `superpowers:*` skills.
- Bash-only, `uv`/network-dependent local verification and `/tmp` assumptions.
