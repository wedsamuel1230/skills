# Plan

**Feature:** 2026-12-22 mega-improvement
**Date:** 2026-12-22
**Status:** ready-for-agent

## Goal

Deliver a copy-only, Python-stdlib install/verify path on Windows/macOS/Linux; pin upstream provenance and move sync to reviewed PRs; add per-skill trigger + kit-gate outcome evals; apply local description overrides without editing snapshot bodies; add the missing Verify/Learn mechanisms; align docs, version and release evidence.

## Architecture

- **Distribution:** one stdlib `install.py` with thin `install.sh`/`install.ps1`; runtime probing by execution; canonical targets per harness; payload copy.
- **Verification:** stdlib `scripts/verify.py` is the single computational sensor; `scripts/verify_feature.py` executes `features.json` gates (fail-closed); `scripts/validate_memory_bank.py` replaces `uv`/network validation; `.sh` wrappers delegate.
- **Provenance:** `sources.json` full SHAs + `sources.lock.json` tree hashes; `sync-skills.py` symlink-safe, applies `overrides/descriptions.json`, `--check` mode; sync workflow opens reviewed PR.
- **Evals:** `evals/cases.json` (all 17 skills, positives/near-miss negatives/Cantonese, train/held-out) + `evals/outcome_cases.json`; `scripts/eval_skills.py` modes `--static`, `--outcome`, `--live` (3 trials).
- **Mechanisms:** `RULES.md` hard rules, slim `AGENTS.md`, pipeline/command updates, `templates/verify-app.md` + `scripts/new_verification_skill.py`.
- **Release:** docs aligned, CHANGELOG 0.3.0, plugin 0.3.0, rebuilt zip, fresh plain-agent rating.

## File map

| Area | Files |
|---|---|
| Prep | `optional/writing-plans/` (moved from `writing-plans/`) |
| Install | `.gitattributes`, `install.py`, `install.sh`, `install.ps1` |
| Verify | `scripts/verify.py`, `scripts/verify_feature.py`, `scripts/validate_memory_bank.py`, `scripts/verify.sh`, `scripts/verify-feature.sh` |
| CI | `.github/workflows/verify.yml`, `Makefile` |
| Supply chain | `sources.json`, `sources.lock.json`, `scripts/sync-skills.py`, `.github/workflows/sync-skills.yml`, `*/LICENSE`, `*/agents/openai.yaml`, `CHANGELOG.md`, `.claude-plugin/plugin.json` |
| Evals | `evals/cases.json`, `evals/outcome_cases.json`, `scripts/eval_skills.py`, `scripts/eval-skills.sh`, `evals/README.md`, `evals/results-2026-12-22.md` |
| Overrides | `overrides/descriptions.json`, `*/SKILL.md` description lines |
| Mechanisms | `RULES.md`, `AGENTS.md`, `templates/AGENTS.md`, `PIPELINE.md`, `.opencode/commands/*.md`, `templates/verify-app.md`, `scripts/new_verification_skill.py`, `templates/verification.md` |
| Docs | `README.md`, `MANIFEST.md`, `NOTICE.md`, `RATING*.md`, `HANDOVER.md`, `README.payload.md`, `memory-bank/techContext.md`, `memory-bank/systemPatterns.md`, `docs/adr/README.md`, `pages/skills-pipeline.html` |
| Closure | `verification.md`, `convergence.md`, `features.json`, `activeContext.md`, `SESSION.md`, `logs/2026-12-22.md`, release zip |

## Workstream execution order

1. **Prep:** T07 (move `writing-plans` to optional; 17 skills).
2. **Parallel after T07** (file-disjoint scopes): T01 (distribution), T04 (supply chain), T05+T06 (evals + overrides; same workstream), T08 (mechanisms), T09 (docs, final sync in Verify).
3. **After T01:** T02 (portable verification).
4. **After T01+T02:** T03 (CI matrix + smoke).
5. **After T01-T09:** T10 (Verify/Learn closure, rating, zip).

Workers edit only their owned files. Tests/checks are commands, not parallel edits.

## Constraints

- Stdlib Python >=3.9; no `uv`/network/`/tmp` for local checks; copy-only; no `skills.sh`/`npx`.
- Root skill bodies are upstream snapshots; only frontmatter `description` lines change, matching `overrides/descriptions.json`.
- Fail-closed gates; flip `features.json` only with recorded evidence.
- No remote push; no live paid model run; parked questions stay parked.

## Self-review

- [ ] Every R1-R11 maps to a ticket and a `{python}` check in `features.json`.
- [ ] T07 unblocks the rest; T10 is last.
- [ ] File scopes are disjoint between parallel workers.
- [ ] Checks are cross-platform Python lists, not shell-only `test`/`grep`.
- [ ] No requirement silently narrowed; parked items explicit.
