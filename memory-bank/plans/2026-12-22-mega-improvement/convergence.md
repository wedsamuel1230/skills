# Convergence

**Feature:** 2026-12-22 mega-improvement
**Date:** 2026-12-22
**Status:** converged

## Compared

- `spec.md` (R1-R11 and edge cases)
- `tickets.md` (T01-T10)
- `verification.md`
- `features.json` (F1-F11)
- `review.md` (fresh-context review at `4ba6979`, re-review at `54d2de1`, F7 verification at `8085842`)

## Spec to code comparison

| Req | Spec requirement | Code / artifact | Ticket | Check / evidence |
|---|---|---|---|---|
| R1 | Cross-platform installer, canonical targets, flags, copy-only, payload | `install.py`, `install.sh`, `install.ps1`, `scripts/find_python.sh`, `.gitattributes` | T01 | `verify.py --check installer` 42/0; temp-home/payload spaces smoke; pwsh smoke |
| R2 | Portable stdlib verification, fail-closed gates, `.sh` wrappers | `scripts/verify.py`, `scripts/verify_feature.py`, `scripts/validate_memory_bank.py`, wrappers | T02 | `verify.py --check verification` 38/0; `bash -n`; `py_compile` |
| R3 | CI matrix 3 OSes, SHA-pinned actions, smoke + parity | `.github/workflows/verify.yml`, `Makefile` | T03 | `verify.py --check ci` 14/0; remote run parked/static-only |
| R4 | Pinned sources/lock, reviewed sync PR, symlink-safe, licenses, openai.yaml | `sources.json`, `sources.lock.json`, `scripts/sync-skills.py`, sync workflow, per-skill LICENSE/`agents/openai.yaml` | T04 | `verify.py --check supply-chain` 18/0; `sync-skills.py --check` OK |
| R5 | 17-skill eval schema, negatives/Cantonese, outcome gates, 3-trial live | `evals/cases.json`, `evals/outcome_cases.json`, `scripts/eval_skills.py`, results file | T05 | `--static` 66/66; `--outcome` 7/0/0; live run parked |
| R6 | Description overrides, budget <=5,000, bodies unchanged, NOTICE | `overrides/descriptions.json`, SKILL.md descriptions, `NOTICE.md` | T06 | `--static` 66/66 (4543/5000); review diff/bodies unchanged |
| R7 | Drop writing-plans, count 17, manifests updated | `optional/writing-plans/`, manifests/installers/evals/docs | T07 | `verify.py --check bundle` 21/0 |
| R8 | RULES.md, slim AGENTS.md/template, targets, `/setup` | `RULES.md`, `AGENTS.md`, `templates/AGENTS.md`, `PIPELINE.md`, commands | T08 | `verify.py --check context` 10/0 |
| R9 | Verify generator, Learn ladder, playbook-to-todo, fresh-context review | `templates/verify-app.md`, `scripts/new_verification_skill.py`, commands/pipeline docs | T08 | `verify.py --check mechanisms` 25/0; `--outcome` 7/0/0 |
| R10 | Docs/release aligned, dates, counts, rating, CHANGELOG/plugin 0.3.0 | README, MANIFEST, NOTICE, RATING, HANDOVER, payload README, ADR index, page, CHANGELOG, plugin | T09 | `verify.py --check docs` 58/0 |
| R11 | Verify/Learn closure, rating, zip integrity | `verification.md`, `convergence.md`, `features.json`, SESSION/logs, activeContext | T10 | closure 10/0; `verify_feature.py` 11/11 PASS; bank validates 41/0. Fresh rating and rebuilt zip + `unzip -t` are Learn-stage follow-ups, not claimed here |

## Gaps found in fresh-context review and resolution

| ID | Severity | Gap | Status / evidence |
|---|---|---|---|
| F1 | P1 | `install.py --commands DIR` overwrote existing files without `--force` | **closed**: routed through `copy_command_file`; installer checks 42/0 include no-clobber/force regression |
| F2 | P1 | Shell wrappers used Bash 4 `${path,,}` and broke stock macOS Bash 3.2 | **closed**: wrappers source Bash-3.2-safe `scripts/find_python.sh`; Bash-4 syntax scan and `bash -n` pass |
| F3 | P2 | Runtime probes diverged from ADR 0004 (Store alias skip, env guards, timeout, `uv` fallback) | **closed**: shared helper implements all; verification 38/0 |
| F4 | P2 | `memory-bank/projectbrief.md` and `master-plan.md` stated stale 18-skill/bash/`uv` state | **closed**: refreshed to 17 skills, cross-platform, stdlib, copy-only |
| F5 | P3 | `RATING.md` spread arithmetic said 7 points for 68-76 | **closed**: now "The spread is 8 points (76 - 68)." |
| F6 | P2 | `new_verification_skill.py` emitted malformed YAML for quoted/newline app names | **closed**: JSON-quoted YAML description, control-char rejection; outcome 7/0/0 |
| F7 | P1 | Payload omitted shared `scripts/find_python.sh`, breaking payload wrappers | **closed**: added to `PAYLOAD_SCRIPTS`; verify checks helper presence and executes payload wrappers; installer 42/0 |

No open defects remain at commit `808584204b8bc660d87f5ee1ff654fb31cc8dc02`.

## Edge cases

All spec edge cases are covered by recorded evidence in `verification.md`: paths with spaces, `--force` guard, temp `--home` isolation, no-clobber without `--force`, CRLF `.ps1` vs LF policy, fail-closed features gate, missing-runtime guidance, blank-artifact rejection, and symlink-safe sync.

## Parked / deferred items (not claimed as verified)

- Remote CI matrix run on ubuntu/macos/windows and any remote push/PR confirmation — static checks only; requires Wed's confirmation.
- Live paid 3-trial trigger eval (`--live`) — parked; `omp` absent locally.
- Live Codex/AntiGravity runtime verification — parked.
- Fresh plain-agent rating and rebuilt release zip + `unzip -t` — Learn-stage follow-ups tracked in `activeContext.md`; no new score or zip is claimed by this closure.

## Result

- [x] No gaps remain in code or documentation; every R1-R11 requirement has a ticket, a check and recorded evidence (with Learn-stage follow-ups explicitly deferred and parked items marked parked).
- [x] Any new gap is appended to `tickets.md`, not deleted or waived (none open; F1-F7 closed).
- [x] Every feature gate in `features.json` flipped only after its check passed.
- [x] Full suite ran after the last edit.

A pass is `Status: converged`.
