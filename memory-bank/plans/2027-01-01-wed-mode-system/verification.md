# Verification (traceability)

**Feature:** 2027-01-01-wed-mode-system
**Date:** 2027-01-01
**Status:** in progress — evidence pending integrator. No row is marked verified and no green claim is made in this artifact.

"Done" is checkable here: every requirement maps to a ticket, a check and planned/recorded evidence. Status flips to `verified` only after the integrator runs the check and records command output. Parked items stay parked.

## Traceability

| Req ID | Requirement | Ticket | Check / test | Evidence | Status |
|---|---|---|---|---|---|
| R1 | Invocation axis: all 21 existing + 7 new skills classified; user-invoked never calls user-invoked; manual skills carry `disable-model-invocation: true` | M1-03 / M4-04 | Frontmatter audit + call-edge review + trigger evals; manual flags checked in planned `features.json` F2 | planned: invocation audit record; no audit run recorded yet | pending |
| R2 | `wed-mode` router: reads principles index; matches exactly one of 7 playbooks; copies steps verbatim; skip reason required; routes to existing skills; how -> why -> edit; L1/L2/L3 rules; L3 never downgraded; dangerous ops exact-item Wed confirmation; Jev never authorizes | M1-01 | Skill/reference review + router playbook/level fixture samples (K3) | planned: router sample record + reference review; not yet run | pending |
| R3 | Light bootstrap: index + L1/L2/L3 only; <= 1600 chars; portable block + compaction re-inject; no false universal-hook claim | M1-03 | `{python} scripts/wed_bootstrap.py --check`; planned `features.json` F4 | planned: run output with reported char count; not yet recorded | pending |
| R4 | Setup-once config schema + validator: missing/invalid fields, duplicate/blank dangerous boundaries, secret-looking values, placeholder model slugs rejected; template accepted; no secrets | M1-02 | `{python} scripts/wed_config.py --validate templates/wed-config.json` (F3); `evals/wed_mode/test_wed_scripts.py`; K2/K6 cases | planned: validator + unittest outputs; not yet recorded | pending |
| R5 | Jev skill/script: Go endpoint, Console fallback, env-only keys, redaction, hash-only audit, fail-closed dangerous `authorizes: false`, exit codes 0/2/3; narrow surface playbook pick + L1/L2/L3; thresholds; L3 never downgraded | M2-01 / M2-03 | `evals/jev_gate/test_jev_decide.py` (22 draft tests existed before move); code/reference review; K5/K6 probes | planned: post-move unittest output + safety/secrets probes; not yet run after move | pending |
| R6 | Jev shadow: exactly 20 labelled cases (8 playbook-pick + 12 L1/L2/L3 incl. >= 3 clear L3); `--check` offline valid; `--live` key-only, exit 2 PENDING without key, never enables auto; promotion thresholds + human approval | M2-01 / M2-02 | `{python} scripts/eval_jev_shadow.py --check` (F6); live run only with key + Wed approval | baseline before move: `--check` 20 cases valid, `--live` exit 2 PENDING (no key); post-move offline output pending; live parked | pending (offline); parked (live) |
| R7 | Reflect: correction -> regression case (`error`, `category`, `rule`, `catching_test`, `check`, `fails_on_old_bug`); catching test fails on old bug and passes after; validate/run harness | M3-01 | `{python} scripts/eval_regressions.py --check` (F5); `--run`; `evals/regressions.json`; `evals/wed_mode/test_wed_scripts.py` | planned: check/run output + old-bug failure demonstration; not yet recorded | pending |
| R8 | Meditate: weekly audit with existing cleanup, backup first, branch before edits, skills-vs-memory/contradictions/expired/approval-gate audit, Wed approval before destructive/publish/register/change, report, early exit < 3 actionable items, never auto-apply | M3-02 | Skill contract + reference review | planned: review record; not yet produced | pending |
| R9 | Diagnose: transcript line evidence (`path:line`/history ref), which skill should/shouldn't fire, root-cause categories, regression case in reflect format, no code fix | M3-02 | Skill/reference review + example output | planned: review record; not yet produced | pending |
| R10 | Skill contract + receipts + anti-rationalization + Red Flags: contract fields; USED/IMITATED/UNVERIFIED receipts; no evidence = BLOCKED/UNVERIFIED; excuse -> reality + Red Flags | M3-03 | `templates/skill-contract.md`, `templates/receipt.json`, `references/contracts/*.md` review; K9 | planned: template/reference review; not yet recorded | pending |
| R11 | Two-axis review (Standards + Spec parallel; Critical blocks, no waive) + converge (spec/plan/tasks/code; gaps become new tasks) | M3-03 / M4-05 | Contract references review + convergence comparison; K10 | planned: review + convergence record; not yet produced | pending |
| R12 | Explain how/why: architecture explanation with parallel explorers; evidence from git/issues/docs/memory; verified/inference/unknown labels; source + date; no invented evidence; no edit before how -> why -> edit | M4-01 | `explain-wed-skills` SKILL/references review; K11 | planned: review record; not yet produced | pending |
| R13 | Grill updates GLOSSARY.md + ADR inline per project config; repo ADR immutability vs `domain-modeling` ADR-FORMAT resolved/documented | M4-02 | Reference/contract review + ADR note | planned: review and documented decision; not yet produced | pending |
| R14 | Packaging: `pack.json` (name/version/license/entry_skill/skills/config/python/source_kind/attribution), README, CHANGELOG, VERSION 0.1.0, SCOPE.md, `.out-of-scope`, LICENSE, changeset, `sources.lock.json` local content SHA-256 (no fabricated SHAs); LICENSE + `agents/openai.yaml` per skill; copy-only no telemetry | M4-03 | Planned `features.json` F1/F2; pack metadata review; K12 | planned: pack check + installer/no-telemetry review; not yet recorded | pending |
| R15 | Integration: installer/verifier/evals support pack skills; counts/parity/description budget/docs metrics consistent; root README index/wed-mode/Jev PENDING status/validator usage; root skill folders untouched | M4-04 | `{python} scripts/verify.py`; `{python} scripts/eval_skills.py --static`; `{python} scripts/sync-skills.py --check`; review | planned: post-integration outputs; not yet run | pending |
| R16 | Windows verifier fix: pre-existing Bash path failure resolved with regression check that fails on old bug and passes after | M0-01 | Regression check + `{python} scripts/verify.py` on Windows; K14 | baseline 2027-01-01 (pre-implementation): 448 passed, 1 failed (Windows Bash path bug); post-fix output pending | pending |
| R17 | Stale docs counts refreshed without deletion (`ten commands`/17 skills/18 skills/uv claims) | M0-02 | Docs-claims checks + review | planned: docs check outputs; not yet run | pending |
| R18 | Honest CI/status: no green claim without recorded local output; no remote CI claim without running; parked items excluded | M4-05 | Review of `verification.md`/`SESSION.md` + recorded outputs; K13 | planned: final verification record; not yet produced | pending |

## Recorded pre-implementation baseline (not post-change evidence)

Recorded during the plan-gate inspection on 2027-01-01, before the wed-mode pack implementation was integrated:

- `python scripts/verify.py` baseline: **448 passed, 1 failed** — failure is the pre-existing Windows Bash path bug in `evals/eval-pcb-numbers.sh` (path mangled to `D:Githubskillsevalseval-pcb-numbers.sh`). This is a baseline defect, not a pass; targeted for M0-01.
- Jev draft checks before the pack move: `python -m unittest discover -s evals/jev_gate` **22/22 passed**; `python scripts/eval_jev_shadow.py --check` reported **20 cases valid**; `python scripts/eval_jev_shadow.py --live` exited **2 PENDING** because no `OPENCODE_API_KEY` / `OPENCODE_GO_API_KEY` was set.
- These are baseline observations only. They are not evidence that the moved pack, new skills, scripts, regressions or integration pass. Post-change evidence is pending.

## Acceptance checklist

- [ ] Every requirement row has a check that could fail (automated gate or named manual/review check) and evidence recorded by the integrator.
- [ ] Evidence records exact command + result, or `Manual: <check>` for manual/human checks.
- [ ] Scripted and manual evidence are labelled separately.
- [ ] Fresh-context review checked the exact commit SHA and findings are recorded.
- [ ] Every status flip to `verified` is backed by recorded output.
- [ ] Parked items (live Jev shadow, remote CI/push, publish/register/delete, paid calls) are not marked verified.
- [ ] The full check suite ran once after the last edit.
- [ ] `features.json` gates were actually run (`python scripts/verify_feature.py 2027-01-01-wed-mode-system`) before claiming them green.

## `features.json`

Machine-readable gates live in `features.json` (items F1-F6, offline commands with `{python}` placeholders). They target the files expected after all milestones: pack metadata/skills, skill frontmatter/invocation flags, config validation, bootstrap check, regression check, Jev shadow check. Passing them is expected only after M0-M4 land and the integrator runs them; this artifact does not claim they ran.

## Fresh-context review

- Reviewer (fresh context, e.g. omp `reviewer` subagent): pending.
- Exact commit SHA: pending (not yet committed/frozen).
- Findings and resolutions: pending.

Self-review is not sole evidence.
