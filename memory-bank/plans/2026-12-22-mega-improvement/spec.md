# Spec: 2026-12-22 mega-improvement

**Feature:** Mega improvement — portable distribution, pinned supply chain, real evals, missing mechanisms
**Date:** 2026-12-22
**Status:** `ready-for-agent`
**Sources:** `memory-bank/plans/2026-12-22-mega-improvement/discovery.md`, ADRs 0001-0008, `research/*-2026-12-22.md`
**Approval basis:** Wed's 2026-12-22 instruction to execute the full pipeline; Discover gate passed.

## Problem and outcome

The kit's pipeline and upstream snapshots are sound, but distribution is Windows-broken, evals cover 8/18 skills with static routing only, upstream sync is unpinned and auto-pushes, and several referenced mechanisms (verification generator, Learn ladder, playbook-to-todo, fresh-context review) are absent.

**Outcome:** a copy-only, Python-stdlib install/verify path working on Windows/macOS/Linux; pinned provenance with reviewed sync PRs; per-skill trigger and kit-gate outcome evals; local description overrides without editing snapshots; the missing Verify/Learn mechanisms; and aligned docs, version, and release evidence.

## Users

- **Wed (owner):** installs and runs the kit on Windows/macOS/Linux across omp, Claude Code, Codex, AntiGravity and projects.
- **Fresh agents:** recover from `memory-bank/`, obey `RULES.md`/`AGENTS.md`, and work from artifacts rather than chat.
- **Adopters:** copy the repo or payload and expect portable install, honest provenance and reproducible checks.

## Constraints

- Root skill folders are upstream snapshots; never edit them in place. Local descriptions live in `overrides/descriptions.json`.
- Python 3 standard library only (>=3.9) for installer/verification; no network or `uv` required for local checks; no `/tmp` assumptions.
- Copy-only distribution; no `skills.sh`/`npx`; no auto-run skill scripts.
- Keep compatibility entry points and existing installer flags.
- One stage, one owner, one gate; artifacts under `memory-bank/plans/<date>-<feature>/`; fail-closed gates.
- Human review for plans, sync diffs, merges; no remote push without Wed.

## Confirmed test seams

| Seam | Contract |
|---|---|
| `install.py` CLI | Pure stdlib; deterministic output for `--target`, `--dest`, `--commands`, `--payload`, `--dry-run`, `--force`, `--home`; testable against a temp home |
| `scripts/verify.py` | Single computational sensor; non-zero on any failed check; prints check counts |
| `scripts/verify_feature.py` | Executes every `features.json` gate; fails closed on pending/missing/blank |
| `scripts/eval_skills.py` + `evals/cases.json` | Static schema/coverage check fails on uncovered skill; live runner opt-in with 3 trials |
| `scripts/validate_memory_bank.py` | Stdlib bank validator, no `uv`/network; rejects missing/blank artifacts |
| `overrides/descriptions.json` applied by `scripts/sync-skills.py` | Deterministic override of frontmatter descriptions; body unchanged; budget check |
| `templates/verify-app.md` + `scripts/new_verification_skill.py` | Generates `verify-<app>/SKILL.md` with required sections and evidence split |

Compatibility wrappers remain: `install.sh`, `scripts/verify.sh`, `scripts/verify-feature.sh`, `scripts/eval-skills.sh` (thin delegation, same exit codes).

## Functional requirements

| ID | Requirement | Acceptance criteria | Verification |
|---|---|---|---|
| R1 | Cross-platform installer | `install.py` stdlib >=3.9 with `install.sh`/`install.ps1`; targets omp/claude/codex/antigravity/project/all with canonical paths (omp `~/.omp/agent/skills`+commands, Claude `~/.claude/skills`+commands, Codex `~/.agents/skills`, AntiGravity `~/.gemini/config/skills`, project `.agents/skills`+commands); flags `--target`, `--dest`, `--commands`, `--payload`, `--dry-run`, `--force`, `--home`; copy-only; wrappers probe runtimes by executing a version check; preserve `target:`/`installed`/`skip existing` output; payload ships cross-platform scripts, templates, 17 skills, commands, bank | Installer smoke on all 3 OSes in CI + temp-home tests |
| R2 | Portable verification | `verify.py`, `verify_feature.py`, `validate_memory_bank.py` in stdlib; no hard `uv`/network; tempdirs via `tempfile`; fail-closed `features.json`; check coverage >= current 65; `.sh` wrappers delegate | `python scripts/verify.py` on all OSes; wrapper parity check |
| R3 | CI matrix and pinning | ubuntu/macos/windows matrix; actions pinned to full SHAs (checkout `3d3c42e5aac5ba805825da76410c181273ba90b1`, setup-uv `36300bab3f61b84e19f32b6bd26b7897f3c7e951`); installer smoke + normalized tree-parity check | CI workflow runs green on 3 OSes |
| R4 | Supply chain | `sources.json` full SHAs; `sources.lock.json` tree hashes; weekly sync opens reviewed PR (no direct push to main); `sync-skills.py` symlink-safe (`symlinks=False` or explicit fail); per-skill LICENSE; missing `agents/openai.yaml` added; README copy-only warning | Sync dry-run + verify checks + workflow inspection |
| R5 | Evals | `evals/cases.json` schema covers all 17 bundled skills with positive, near-miss negative and Cantonese/mixed cases; train/held-out flags; live runner supports 3 trials; deterministic outcome evals for kit gates; static runner fails on missing coverage; results file records what ran and what is parked | `python scripts/eval_skills.py --static`; outcome gate tests; results artifact |
| R6 | Description overrides | `overrides/descriptions.json` source of truth applied by sync; negative boundaries + short Cantonese triggers; total <=5,000 chars; skill bodies unchanged; NOTICE documents adaptation | Override application test; budget check in verify; body hash check |
| R7 | Drop `writing-plans` | Moved to `optional/writing-plans/`; bundled count 17; manifests/installers/evals/docs/tests updated; no default reference to `superpowers:*` | Verify count/parity checks; installer listing |
| R8 | Context layer | Root `RULES.md` hard rules; slim `AGENTS.md` + template to pointers/commands/boundaries/done; all install targets documented; `/setup` added to PIPELINE entry points | Verify presence/content checks; docs review |
| R9 | Mechanisms | `templates/verify-app.md` + `scripts/new_verification_skill.py` generate `verify-<app>/SKILL.md` with Launch/Doctor/Drive/Evidence/Cleanup and scripted vs human/hardware evidence; Learn ladder architecture->types->lint->test->docs + prune/staleness + Decision/Rejected/Why; playbook-to-todo with `Skipped in <harness>: <step>. <reason>.`; Verify requires fresh-context reviewer against exact commit | Generator test; verify checks for template/command wording; review |
| R10 | Release/docs | Dates 2026-12-22; counts 17; MANIFEST/NOTICE/RATING (arithmetic + gap numbering)/AGENTS/PIPELINE/techContext/README/HANDOVER/README.payload aligned; CHANGELOG 0.3.0; plugin version aligned | Verify docs checks; diff review |
| R11 | Verify/Learn closure | Standards review, acceptance audit, convergence, full check suite, fresh plain-agent rating, rebuilt zip with `unzip -t` integrity evidence | Verify gate + recorded evidence in `verification.md`/SESSION |

## Edge cases

- Paths containing spaces in `--dest`, `--payload`, `--home`.
- `--force` deletion guarded to expected skill roots only.
- `--home` temp directory never touches real home.
- Existing files not clobbered without `--force`.
- Line endings: LF for scripts/docs, explicit `.ps1` policy in `.gitattributes`.
- Pending/missing/blank `features.json` gate fails closed.
- Missing runtime prints actionable install guidance and exits non-zero.
- Empty/blank artifact rejected by validator.
- Symlink encountered in upstream tree is followed safely or reported, never silently copied as a dangling link.

## Non-goals and parked items

- No new Matt/Pocock or pstack skills this increment.
- No live paid model A/B outcome run (parked, owner Wed).
- No live Codex/AntiGravity runtime claims or S-grade claim until questions 1-3/7-9 are evidenced.
- No remote push; no `skills.sh`/`npx`; no unattended auto-merge.

## Traceability

| R | Planned tickets | Gate / check |
|---|---|---|
| R1 | T01, T02 | Installer smoke (3 OS), verify installer checks |
| R2 | T02 | `verify.py` full suite, wrapper parity |
| R3 | T03 | CI matrix green, SHA pin check |
| R4 | T04 | Lockfile/sync tests, verify provenance checks |
| R5 | T05 | Static coverage gate, outcome eval tests |
| R6 | T06 | Override/budget/body-hash checks |
| R7 | T07 | Count/parity/manifest checks |
| R8 | T08 | Presence/content checks |
| R9 | T09 | Generator test + doc wording checks |
| R10 | T10 | Verify docs/release checks |
| R11 | T10 + Verify | Full check suite, convergence, plain-agent rating, zip integrity |
