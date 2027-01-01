# Changelog

All notable changes to this kit are documented here. Versions follow the plugin
version in `.claude-plugin/plugin.json`.

## [0.5.0] - 2027-01-01

### Added

- Additive local `packs/wed-mode/` pack (editable copy-first, no auto-update overwrite, no telemetry) with manifest, README, CHANGELOG, LICENSE, VERSION, SCOPE, `.out-of-scope`, changeset, lockfile, overrides and 7 skills: `wed-mode`, `setup-wed-skills`, `reflect-wed-skills`, `meditate-wed-skills`, `diagnosing-wed-skills`, `explain-wed-skills`, `jev-decision-gate`.
- `/wed` command and light bootstrap: index + L1/L2/L3 only at session start/after compaction; 7 verbatim playbooks (PCB review, FYP debug, STT/TTS, competition, repo cleanup, IG audit, generic).
- One `docs/agents/wed-config.json` per repo (tracker, labels, docs/ADR/glossary, model roles, dangerous boundaries) validated by `scripts/wed_config.py`; `scripts/wed_bootstrap.py`, `scripts/eval_regressions.py`.
- Skill contract, receipt (USED/IMITATED/UNVERIFIED), anti-rationalization/Red Flags, two-axis Standards/Spec review with Critical blocking, converge gap loop, regression cases, Jev shadow gate (20 labelled cases, PENDING live measurement, auto off), fail-closed dangerous advice with hash-only audit.
- Pack-aware verifier/installer/eval coverage: 28 skills (21 upstream/core + 7 pack), 12 commands, 115 trigger cases, contract/regression/unit checks; Windows bash path fix for the PCB eval.

### Changed

- Invocation axis documented; user-invoked skills never call another user-invoked skill; L3 is never downgraded; Jev never authorizes dangerous operations; secrets never in state/commits.
- Context budget measures root + pack skills (14 auto / 14 manual, static budget 7,000 chars) and is regenerated in `docs/context-budget.md`.
- Plugin version bumped to 0.5.0.

### Parked

- Live Jev shadow measurement requires `OPENCODE_API_KEY` and Wed approval; auto stays disabled. Remote CI/push/PR and GitHub writes need exact Wed confirmation.

## [0.4.0] - 2026-12-23

### Added

- Verification suite split into portable modules (`scripts/verify_core.py`, `verify_docs.py`, `verify_real_project.py`) with per-category checks, fail-closed feature gates, current-plan gates, targeted real-project gates and honest-limit probes.
- Current-plan closure and real-project checks: `convergence.md` requirement, `features.json` gates for both feature plans, Ledgerly validation evidence (60 tests, 10 gates, static 48/48, outcome 7/0/0, bank 31/0) and temp-clone `implement-spec` evidence marked as not production.
- Installer destination guards: explicit `--dest`, `--commands`, `--payload` and `--home` paths resolving to filesystem roots or configured/actual OS home directories are refused before writing; legitimate subdirectories under home remain allowed.
- Recorded eval evidence and limits, including raw-answer rerun, real-menu DeepSeek/GLM-5.4, provider-limited copilot, and skill-following A/B caveats; no general or task-outcome lift claim.
- Docs/evidence trim: compact performance metrics, historical rating/evidence pointers, archive and sidecar provenance notes, and archived session history.

### Changed

- `--payload` no longer copies recorded eval result/report documents (`evals/results-*.md`, `evals/results-live-*.md`, including the historical NOTE); it ships eval cases, outcome data and eval helpers only.
- `README.payload.md`, `README.md` and `HANDOVER.md` align payload contents with the kit-repo evidence paths and current 83.0/B at AB record.
- Plugin version bumped to 0.4.0; documentation date and verification checks updated for the 2026-12-23 tree.

### Fixed

- Payload static/outcome/bank checks and documentation checks cover excluded eval result documents without stale payload counts.
- Verification and documentation checks updated for the 2026-12-23 tree; no Grade A or new rating claim.

### Parked

- macOS runtime, remote CI/push, live Codex/AntiGravity on target machines, manual UI/spreadsheet checks and further paid/new external rating remain parked.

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
