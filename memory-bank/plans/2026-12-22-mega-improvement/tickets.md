# Tickets

**Feature:** 2026-12-22 mega-improvement
**Date:** 2026-12-22
**Status:** todo

## Frontier

Start with **T07** (no blockers). After T07: **T01**, **T04**, **T05**, **T06**, **T08**, **T09** unblock. T02 waits on T01; T03 waits on T01+T02; T10 waits on T01-T09. Workstreams own disjoint files so parallel workers do not collide.

## T07 — Move writing-plans out of default bundle

- **Blocked by:** none
- **Status:** todo
- **Workstream:** prep
- **Owned files:** `writing-plans/` -> `optional/writing-plans/`, `MANIFEST.md` (count/table rows only; T09 aligns prose), `sources.json` removal of superpowers handled by T04
- **Acceptance criteria:**
  - [ ] `writing-plans` lives at `optional/writing-plans/SKILL.md`; no root `writing-plans/`
  - [ ] Bundled skill folders = 17
  - [ ] No skill body edited beyond moving
  - [ ] No default reference to `superpowers:*` in bundled manifests
- **Verification:** `python scripts/verify.py` (count/manifest checks; after T02)

## T01 — Cross-platform installer

- **Blocked by:** T07
- **Status:** todo
- **Workstream:** distribution
- **Owned files:** `.gitattributes`, `install.py`, `install.sh`, `install.ps1`
- **Acceptance criteria:**
  - [ ] `install.py` stdlib Python >=3.9; thin `install.sh` and `install.ps1` wrappers
  - [ ] Targets omp `~/.omp/agent/skills`+commands, claude `~/.claude/skills`+commands, codex `~/.agents/skills`, antigravity `~/.gemini/config/skills`, project `.agents/skills`+commands, all
  - [ ] Flags `--target`, `--dest`, `--commands`, `--payload`, `--dry-run`, `--force`, `--home`
  - [ ] Runtime probing executes a version check; copy-only; 17 skills
  - [ ] Payload includes scripts, templates, commands, skills, bank
  - [ ] Paths with spaces work; `--force` guard restricted to expected roots; output tokens `target:`, `installed`, `skip existing` preserved
  - [ ] `.gitattributes` enforces LF for scripts/docs and explicit `.ps1` policy
- **Verification:** `python scripts/verify.py` installer smoke (temp `--home`) + CI matrix

## T02 — Portable verification

- **Blocked by:** T01
- **Status:** todo
- **Workstream:** verification
- **Owned files:** `scripts/verify.py`, `scripts/verify_feature.py`, `scripts/validate_memory_bank.py`, `scripts/verify.sh`, `scripts/verify-feature.sh`, optional `scripts/*.ps1`
- **Acceptance criteria:**
  - [ ] Stdlib Python; no hard `uv`/network/`/tmp`; `tempfile` for temp dirs
  - [ ] `check` supports list of args with `{python}` placeholder (preferred) or legacy string
  - [ ] `features.json` fail-closed on pending/missing/blank gate
  - [ ] Runs new plan features + kit checks; coverage >= old 65 checks
  - [ ] `.sh` wrappers delegate with same exit codes
- **Verification:** `python scripts/verify.py`; `python scripts/verify_feature.py 2026-12-22-mega-improvement`

## T03 — CI matrix and action pinning

- **Blocked by:** T01, T02
- **Status:** todo
- **Workstream:** ci
- **Owned files:** `.github/workflows/verify.yml`, `Makefile`
- **Acceptance criteria:**
  - [ ] Matrix `ubuntu-latest`, `macos-latest`, `windows-latest`
  - [ ] Actions pinned to full SHAs: checkout `3d3c42e5aac5ba805825da76410c181273ba90b1`, setup-uv `36300bab3f61b84e19f32b6bd26b7897f3c7e951`
  - [ ] Runs verify + installer smoke + normalized tree-parity check
  - [ ] Makefile has cross-platform entry commands or documented equivalents
- **Verification:** CI workflow green on all 3 OSes

## T04 — Supply-chain pinning and reviewed sync

- **Blocked by:** T07
- **Status:** todo
- **Workstream:** supply-chain
- **Owned files:** `sources.json`, `sources.lock.json`, `scripts/sync-skills.py`, `.github/workflows/sync-skills.yml`, per-skill `LICENSE`, `memory-bank-management/agents/openai.yaml`, `CHANGELOG.md`, `.claude-plugin/plugin.json`
- **Acceptance criteria:**
  - [ ] `sources.json` full SHAs (Matt `6634aff3416b6cd9cc6ac825ab68349096ff35eb`; no superpowers source); hook pinned if reachable else reason in lockfile
  - [ ] `sources.lock.json` records upstream tree hashes
  - [ ] `sync-skills.py` symlink-safe, applies `overrides/descriptions.json` deterministically, supports `--check`
  - [ ] Sync workflow opens reviewed PR/branch, never pushes directly to main
  - [ ] Per-skill LICENSE from upstream; `memory-bank-management/agents/openai.yaml` added
  - [ ] `CHANGELOG.md` 0.3.0; plugin version 0.3.0
- **Verification:** `python scripts/sync-skills.py --check`; verify provenance checks

## T05 — Eval suite

- **Blocked by:** T07
- **Status:** todo
- **Workstream:** evals
- **Owned files:** `evals/cases.json`, `evals/outcome_cases.json`, `scripts/eval_skills.py`, `scripts/eval-skills.sh`, `evals/README.md`, `evals/results-2026-12-22.md`
- **Acceptance criteria:**
  - [ ] `cases.json` covers all 17 bundled skills with positive, near-miss negative, Cantonese/mixed cases and train/held-out flags; routing cases kept
  - [ ] `--static` fails on missing coverage/schema/budget; `--outcome` runs deterministic kit-gate tests; `--live` opt-in with 3-trial support
  - [ ] `eval-skills.sh` thin wrapper
  - [ ] Results file records only what actually ran and marks live runs parked
- **Verification:** `python scripts/eval_skills.py --static`; `python scripts/eval_skills.py --outcome`

## T06 — Description overrides

- **Blocked by:** T07
- **Status:** todo
- **Workstream:** evals (same as T05; coordinate)
- **Owned files:** `overrides/descriptions.json`, bundled `*/SKILL.md` frontmatter `description` lines only
- **Acceptance criteria:**
  - [ ] `overrides/descriptions.json` maps each bundled skill to full description
  - [ ] Each SKILL.md `description:` equals JSON value as double-quoted scalar; bodies unchanged
  - [ ] Negative `Do not use for...` boundaries + short Cantonese/mixed triggers; total <= 5,000 chars
  - [ ] `eval_skills.py --static` checks parity, coverage and budget
- **Verification:** `python scripts/eval_skills.py --static`; body-hash check in verify

## T08 — Context and pipeline mechanisms

- **Blocked by:** T07
- **Status:** todo
- **Workstream:** mechanisms
- **Owned files:** `RULES.md`, `AGENTS.md`, `templates/AGENTS.md`, `PIPELINE.md`, `.opencode/commands/*.md`, `templates/verify-app.md`, `scripts/new_verification_skill.py`, `templates/verification.md`
- **Acceptance criteria:**
  - [ ] `RULES.md` hard-rule layer; slim `AGENTS.md` + template (pointer, fast path, commands, boundaries, done, all targets)
  - [ ] `PIPELINE.md`: `/setup` entry, playbook-to-todo + `Skipped in <harness>: <step>. <reason>.`, Verify fresh-context reviewer against exact commit, Learn ladder architecture->types->lint->test->docs + new-check-fails-on-old-bug, prune/staleness, Decision/Rejected/Why
  - [ ] Relevant commands updated (`/pipeline`, `/verify`, `/learn`, `/build`, `/converge`)
  - [ ] `new_verification_skill.py` generates `verify-<app>/SKILL.md` with Launch/Doctor/Drive/Evidence/Cleanup and scripted vs human/hardware evidence
- **Verification:** `python scripts/verify.py`; generator temp-dir test

## T09 — Docs and release alignment

- **Blocked by:** T07
- **Status:** todo
- **Workstream:** docs
- **Owned files:** `README.md`, `MANIFEST.md`, `NOTICE.md`, `RATING.md`, `RATING-EVIDENCE.md`, `HANDOVER.md`, `README.payload.md`, `memory-bank/techContext.md`, `memory-bank/systemPatterns.md`, `docs/adr/README.md`, `pages/skills-pipeline.html`
- **Acceptance criteria:**
  - [ ] Dates 2026-12-22; counts 17; `writing-plans` optional; all targets documented
  - [ ] Workflow/invocation facts, copy-only supply-chain warning, description-override notice in NOTICE
  - [ ] RATING arithmetic and gap numbering fixed
- **Verification:** `python scripts/verify.py` docs checks; final sync after T01-T08 in Verify

## T10 — Verify and Learn closure

- **Blocked by:** T01-T09
- **Status:** todo
- **Workstream:** verify/learn
- **Owned files:** `memory-bank/plans/2026-12-22-mega-improvement/verification.md`, `convergence.md`, `features.json`, `RATING.md`, `RATING-EVIDENCE.md`, `memory-bank/activeContext.md`, `memory-bank/SESSION.md`, `memory-bank/logs/2026-12-22.md`, release zip
- **Acceptance criteria:**
  - [ ] Standards review + acceptance audit; convergence says `Status: converged`
  - [ ] Flip `features.json` only with recorded evidence
  - [ ] Fresh plain-agent rating updated
  - [ ] Zip rebuilt in parent dir; `unzip -t` integrity evidence
  - [ ] SESSION entry has `Verified` command + result
- **Verification:** `python scripts/verify.py`; `python scripts/verify_feature.py 2026-12-22-mega-improvement`
