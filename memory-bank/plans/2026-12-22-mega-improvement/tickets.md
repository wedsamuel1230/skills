# Tickets

**Feature:** 2026-12-22 mega-improvement
**Date:** 2026-12-22
**Status:** done (T01-T10 complete; fresh plain-agent rating 85/100 B recorded and release zip built; remote push and live evals parked)

## Frontier

T01-T09 closed at commit `808584204b8bc660d87f5ee1ff654fb31cc8dc02` after fresh-context review F1-F7 closed. T10 closed at `25a8f632ac3a956fc700ca063d3651b5c371be40` plus the final Learn commit: fresh plain-agent rating 85/100 B recorded, RATING/RATING-EVIDENCE/page updated, and release zip `D:/Github/skills-2026-12-22.zip` built with integrity evidence. Remote push, remote CI matrix run and live model evals remain parked.

## T07 — Move writing-plans out of default bundle

- **Blocked by:** none
- **Status:** done
- **Workstream:** prep
- **Owned files:** `writing-plans/` -> `optional/writing-plans/`, `MANIFEST.md` (count/table rows only; T09 aligns prose), `sources.json` removal of superpowers handled by T04
- **Acceptance criteria:**
  - [x] `writing-plans` lives at `optional/writing-plans/SKILL.md`; no root `writing-plans/` (verified by `python scripts/verify.py --check bundle`, 21 passed, 0 failed)
  - [x] Bundled skill folders = 17 (`--check bundle` and `python scripts/eval_skills.py --static`, 66/66)
  - [x] No skill body edited beyond moving (review diff check; optional `writing-plans/SKILL.md` is a 100% move)
  - [x] No default reference to `superpowers:*` in bundled manifests (`--check bundle`)
- **Evidence:** commit `8085842`; `bundle` 21/0; `static` 66/66.

## T01 — Cross-platform installer

- **Blocked by:** T07
- **Status:** done
- **Workstream:** distribution
- **Owned files:** `.gitattributes`, `install.py`, `install.sh`, `install.ps1`
- **Acceptance criteria:**
  - [x] `install.py` stdlib Python >=3.9; thin `install.sh` and `install.ps1` wrappers (`--check installer`/`--check verification`, stdlib import scan, `py_compile` OK)
  - [x] Targets omp `~/.omp/agent/skills`+commands, claude `~/.claude/skills`+commands, codex `~/.agents/skills`, antigravity `~/.gemini/config/skills`, project `.agents/skills`+commands, all (installer checks 42/0)
  - [x] Flags `--target`, `--dest`, `--commands`, `--payload`, `--dry-run`, `--force`, `--home` (installer checks 42/0)
  - [x] Runtime probing executes a version check; copy-only; 17 skills (`scripts/find_python.sh` shared probe; bash -n OK; `install.sh --target omp --dry-run` exit 0)
  - [x] Payload includes scripts, templates, commands, skills, bank (including shared `scripts/find_python.sh`; payload wrapper smoke passes)
  - [x] Paths with spaces work; `--force` guard restricted to expected roots; output tokens `target:`, `installed`, `skip existing` preserved (installer checks 42/0; temp-home/payload smoke with spaces exit 0)
  - [x] `.gitattributes` enforces LF for scripts/docs and explicit `.ps1` policy
- **Evidence:** commit `8085842`; `python scripts/verify.py --check installer` -> 42 passed, 0 failed.

## T02 — Portable verification

- **Blocked by:** T01
- **Status:** done
- **Workstream:** verification
- **Owned files:** `scripts/verify.py`, `scripts/verify_feature.py`, `scripts/validate_memory_bank.py`, `scripts/verify.sh`, `scripts/verify-feature.sh`, optional `scripts/*.ps1`
- **Acceptance criteria:**
  - [x] Stdlib Python; no hard `uv`/network/`/tmp`; `tempfile` for temp dirs (verification 38/0 stdlib/network/no-fixed-temp checks)
  - [x] `check` supports list of args with `{python}` placeholder (preferred) or legacy string (verification 38/0)
  - [x] `features.json` fail-closed on pending/missing/blank gate (verification 38/0)
  - [x] Runs new plan features + kit checks; coverage >= old 65 checks (full default run)
  - [x] `.sh` wrappers delegate with same exit codes (verification 38/0; `bash -n` OK)
- **Evidence:** commit `8085842`; `python scripts/verify.py --check verification` -> 38 passed, 0 failed.

## T03 — CI matrix and action pinning

- **Blocked by:** T01, T02
- **Status:** done
- **Workstream:** ci
- **Owned files:** `.github/workflows/verify.yml`, `Makefile`
- **Acceptance criteria:**
  - [x] Matrix `ubuntu-latest`, `macos-latest`, `windows-latest` (ci 14/0)
  - [x] Actions pinned to full SHAs: checkout `3d3c42e5aac5ba805825da76410c181273ba90b1`, setup-uv `36300bab3f61b84e19f32b6bd26b7897f3c7e951` (ci 14/0)
  - [x] Runs verify + installer smoke + normalized tree-parity check (ci 14/0)
  - [x] Makefile has cross-platform entry commands or documented equivalents (ci 14/0)
- **Evidence:** commit `8085842`; `python scripts/verify.py --check ci` -> 14 passed, 0 failed. Remote CI run is parked/static-only; no remote push performed.

## T04 — Supply-chain pinning and reviewed sync

- **Blocked by:** T07
- **Status:** done
- **Workstream:** supply-chain
- **Owned files:** `sources.json`, `sources.lock.json`, `scripts/sync-skills.py`, `.github/workflows/sync-skills.yml`, per-skill `LICENSE`, `memory-bank-management/agents/openai.yaml`, `CHANGELOG.md`, `.claude-plugin/plugin.json`
- **Acceptance criteria:**
  - [x] `sources.json` full SHAs (Matt `6634aff3416b6cd9cc6ac825ab68349096ff35eb`; no superpowers source); hook pinned (`7c437cee9a6ece5b0a745d777260439018b87ee9`) (supply-chain 18/0; review inspection)
  - [x] `sources.lock.json` records upstream tree hashes (17 entries, 0 pending pins; supply-chain 18/0)
  - [x] `sync-skills.py` symlink-safe, applies `overrides/descriptions.json` deterministically, supports `--check` (`sync-skills.py --check` OK)
  - [x] Sync workflow opens reviewed PR/branch, never pushes directly to main (ci 14/0; review inspection)
  - [x] Per-skill LICENSE from upstream; `memory-bank-management/agents/openai.yaml` added (supply-chain 18/0)
  - [x] `CHANGELOG.md` 0.3.0; plugin version 0.3.0 (supply-chain 18/0)
- **Evidence:** commit `8085842`; `python scripts/verify.py --check supply-chain` -> 18 passed, 0 failed; `python scripts/sync-skills.py --check` exit 0.

## T05 — Eval suite

- **Blocked by:** T07
- **Status:** done
- **Workstream:** evals
- **Owned files:** `evals/cases.json`, `evals/outcome_cases.json`, `scripts/eval_skills.py`, `scripts/eval-skills.sh`, `evals/README.md`, `evals/results-2026-12-22.md`
- **Acceptance criteria:**
  - [x] `cases.json` covers all 17 bundled skills with positive, near-miss negative, Cantonese/mixed cases and train/held-out flags; routing cases kept (`--static` 66/66)
  - [x] `--static` fails on missing coverage/schema/budget; `--outcome` runs deterministic kit-gate tests; `--live` opt-in with 3-trial support (`--static` 66/66; `--outcome` 7/0/0)
  - [x] `eval-skills.sh` thin wrapper (`bash scripts/eval-skills.sh --static` exit 0, 66/66)
  - [x] Results file records only what actually ran and marks live runs parked (`evals/results-2026-12-22.md`)
- **Evidence:** commit `8085842`; `python scripts/eval_skills.py --static` -> 66/66; `python scripts/eval_skills.py --outcome` -> 7 passed, 0 failed, 0 pending.

## T06 — Description overrides

- **Blocked by:** T07
- **Status:** done
- **Workstream:** evals (same as T05; coordinate)
- **Owned files:** `overrides/descriptions.json`, bundled `*/SKILL.md` frontmatter `description` lines only
- **Acceptance criteria:**
  - [x] `overrides/descriptions.json` maps each bundled skill to full description (`--static` 66/66)
  - [x] Each SKILL.md `description:` equals JSON value as double-quoted scalar; bodies unchanged (`--static` parity 17/17; review diff check)
  - [x] Negative `Do not use for...` boundaries + short Cantonese/mixed triggers; total <= 5,000 chars (`--static`: 4543/5000)
  - [x] `eval_skills.py --static` checks parity, coverage and budget (`--static` 66/66)
- **Evidence:** commit `8085842`; `python scripts/eval_skills.py --static` -> 66/66 checks passed.

## T08 — Context and pipeline mechanisms

- **Blocked by:** T07
- **Status:** done
- **Workstream:** mechanisms
- **Owned files:** `RULES.md`, `AGENTS.md`, `templates/AGENTS.md`, `PIPELINE.md`, `.opencode/commands/*.md`, `templates/verify-app.md`, `scripts/new_verification_skill.py`, `templates/verification.md`
- **Acceptance criteria:**
  - [x] `RULES.md` hard-rule layer; slim `AGENTS.md` + template (pointer, fast path, commands, boundaries, done, all targets) (context 10/0)
  - [x] `PIPELINE.md`: `/setup` entry, playbook-to-todo + `Skipped in <harness>: <step>. <reason>.`, Verify fresh-context reviewer against exact commit, Learn ladder architecture->types->lint->test->docs + new-check-fails-on-old-bug, prune/staleness, Decision/Rejected/Why (mechanisms 25/0)
  - [x] Relevant commands updated (`/pipeline`, `/verify`, `/learn`, `/build`, `/converge`) (mechanisms 25/0)
  - [x] `new_verification_skill.py` generates `verify-<app>/SKILL.md` with Launch/Doctor/Drive/Evidence/Cleanup and scripted vs human/hardware evidence (outcome 7/0/0 incl. quoted/newline app names)
- **Evidence:** commit `8085842`; `python scripts/verify.py --check mechanisms` -> 25 passed, 0 failed; `context` 10/0; `outcome` 7/0/0.

## T09 — Docs and release alignment

- **Blocked by:** T07
- **Status:** done
- **Workstream:** docs
- **Owned files:** `README.md`, `MANIFEST.md`, `NOTICE.md`, `RATING.md`, `RATING-EVIDENCE.md`, `HANDOVER.md`, `README.payload.md`, `memory-bank/techContext.md`, `memory-bank/systemPatterns.md`, `docs/adr/README.md`, `pages/skills-pipeline.html`
- **Acceptance criteria:**
  - [x] Dates 2026-12-22; counts 17; `writing-plans` optional; all targets documented (docs 58/0)
  - [x] Workflow/invocation facts, copy-only supply-chain warning, description-override notice in NOTICE (docs 58/0)
  - [x] RATING arithmetic and gap numbering fixed (`docs` 58/0; review F5 closed: spread 8 points)
- **Evidence:** commit `8085842`; `python scripts/verify.py --check docs` -> 58 passed, 0 failed.

## T10 — Verify and Learn closure

- **Blocked by:** T01-T09
- **Status:** done (closure artifacts, gates, fresh rating 85/100 B, RATING update and release zip all complete; remote push and live evals parked)
- **Workstream:** verify/learn
- **Owned files:** `memory-bank/plans/2026-12-22-mega-improvement/verification.md`, `convergence.md`, `features.json`, `RATING.md`, `RATING-EVIDENCE.md`, `memory-bank/activeContext.md`, `memory-bank/SESSION.md`, `memory-bank/logs/2026-12-22.md`, `memory-bank/logs/2026-12-23.md`, release zip
- **Acceptance criteria:**
  - [x] Standards review + acceptance audit; convergence says `Status: converged` (fresh-context review of `8085842`: F1-F7 closed; fresh re-rating at `25a8f63`: 85/100 B; `convergence.md` Status: converged)
  - [x] Flip `features.json` only with recorded evidence (F1-F11 true; `verify_feature.py` 11/11 PASS)
  - [x] Fresh plain-agent rating recorded and applied (report `rating-2026-12-22.md` = 85/100 B at `25a8f63`; `RATING.md`, `RATING-EVIDENCE.md`, `README.md` and the explainer page updated)
  - [x] Zip rebuilt in parent dir with integrity evidence (`D:/Github/skills-2026-12-22.zip`; `unzip -t` OK, `zipfile.testzip` OK; sha256 recorded in SESSION/verification)
  - [x] SESSION entry has `Verified` command + result (`memory-bank/SESSION.md` 2026-12-22 closure entry and 2026-12-23 Learn/release entry; `memory-bank/logs/2026-12-22.md` and `2026-12-23.md` present)
- **Evidence:** commits `8085842`, `25a8f632ac3a956fc700ca063d3651b5c371be40`, and final Learn commit; closure 11/0; full `python scripts/verify.py` green; `verify_feature.py` 11/11 PASS; static 66/66; outcome 7/0/0; sync check OK; bank validates 42/0; zip integrity OK. Remote CI/push and live evals remain parked.
