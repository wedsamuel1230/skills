# TDD cards

**Feature:** 2026-12-22 mega-improvement
**Date:** 2026-12-22

Test-first cards for behavior changes. Each card: red test -> minimal implementation -> refactor. Run with stdlib Python or `.sh` wrapper.

## T01 — Installer

- **Seam:** `install.py` CLI with temp `--home`.
- **Red tests:** `--dry-run` prints planned targets without writing; `--target omp --home <tmp>` creates skills+commands under temp home; `--force` guard rejects out-of-root deletion; path with spaces (`--dest "<tmp>/my repo/.agents/skills"`) succeeds; existing file not clobbered without `--force`; output tokens `target:`, `installed`, `skip existing`.
- **Green:** implement copy-only installer + wrappers; runtime probe executes version check.
- **Refactor:** shared path/flag parser; no duplicated target tables.

## T02 — Portable verification

- **Seam:** `scripts/verify.py`, `scripts/verify_feature.py`, `scripts/validate_memory_bank.py`.
- **Red tests:** missing/blank artifact fails validator; `features.json` with `passes:false` exits non-zero; list check with `{python}` runs on Windows; legacy string check still works; no `/tmp` or `uv` invocation.
- **Green:** stdlib implementations; `.sh` wrappers delegate exit codes.
- **Refactor:** shared check runner; temp dirs via `tempfile`.

## T04 — Sync and overrides

- **Seam:** `scripts/sync-skills.py --check`.
- **Red tests:** description override applied deterministically to frontmatter while body hash unchanged; symlink in source followed safely or reported (no dangling copy); lockfile tree hash mismatch fails `--check`; missing override fails parity.
- **Green:** override application + symlink-safe copy + lockfile.
- **Refactor:** single override loader reused by `eval_skills.py --static`.

## T05 — Static and outcome evals

- **Seam:** `scripts/eval_skills.py --static|--outcome`.
- **Red tests:** removing a skill's cases fails `--static`; near-miss negative missing fails; held-out/train flags required; budget >5,000 fails; pending outcome gate fails `--outcome`.
- **Green:** schema validation + outcome gate runner; `--live` opt-in 3 trials, skips explicitly when unavailable.
- **Refactor:** shared case loader.

## T06 — Description budget and parity

- **Seam:** `eval_skills.py --static` + body hash check.
- **Red tests:** SKILL.md description differing from JSON fails parity; total >5,000 fails; body line changed fails hash; missing Cantonese phrase on high-overlap skills fails.
- **Green:** update overrides + description lines only.
- **Refactor:** none needed.

## T08 — Verification-skill generator

- **Seam:** `scripts/new_verification_skill.py <app>` in temp dir.
- **Red tests:** output `verify-<app>/SKILL.md` contains Launch/Doctor/Drive/Evidence/Cleanup; distinguishes scripted vs human/hardware evidence; missing app name exits non-zero; existing file not overwritten without force.
- **Green:** template + generator.
- **Refactor:** shared template loader.
