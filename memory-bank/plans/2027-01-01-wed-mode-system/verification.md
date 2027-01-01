# Verification (traceability)

**Feature:** 2027-01-01-wed-mode-system
**Date:** 2027-01-01
**Branch:** `feat/wed-mode-system`
**Status:** verified locally — full suite green after review fixes; live Jev shadow and remote CI/push parked (not claimed).

Scripted evidence on 2027-01-01 after final edits:
- `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py` -> **477 passed, 0 failed** (exit 0)
- `python scripts/eval_skills.py --static` -> **99/99**
- `python scripts/verify_feature.py 2027-01-01-wed-mode-system` -> **F1–F6 PASS**
- `python -m unittest discover -s evals/wed_mode -p 'test_*.py'` -> **22 passed**
- `python -m unittest discover -s evals/jev_gate -p 'test_*.py'` -> **24 passed**
- `python scripts/eval_regressions.py --run` -> **3/3**
- `python scripts/eval_jev_shadow.py --check` -> **20 valid**; `--live` (2027-01-01, `jev-1.16`, OpenCode Go) -> **20/20 correct, 0 errors, p50 610 ms, p95 728 ms, avg cost $0.00001927, promotion_pass=true, auto_enabled=false, requires_human_approval=true**; summary `evals/results-jev-shadow-2027-01-01.json` (flags recorded at measurement time before approval)
- `python scripts/wed_config.py --validate docs/agents/wed-config.json` -> OK
- `python scripts/wed_bootstrap.py --check` -> 712 chars <= 1600

## Traceability

| Req ID | Requirement | Ticket | Check / evidence | Status |
|---|---|---|---|---|
| R1 | Invocation axis: 28 skills classified; user-invoked never calls user-invoked; manual flags | M1-03 | `verify.py --check mechanisms`: 14 user-invoked / 14 model-invoked, call-edge checker, F2 | verified |
| R2 | wed-mode router: principles index, 7 playbooks, verbatim copy, skip reasons, route, how->why->edit, L1/L2/L3, L3 never downgraded, dangerous exact-item, Jev never authorizes | M1-01 | skill/reference inspection; router samples 10 cases covering 7 playbooks + L1/L2/L3; playbook files checked | verified |
| R3 | Light bootstrap: index + L1/L2/L3 only, <=1600 chars, re-inject after compaction, no false hook claim | M1-03 | `scripts/wed_bootstrap.py --check` -> 712 chars; F4; router test bootstrap check | verified |
| R4 | Setup-once config schema/validator; placeholders/secrets/duplicates rejected; template accepted | M1-02 | `wed_config.py --validate` on repo config + template; regression 1; `evals/wed_mode` suite | verified |
| R5 | Jev skill/script: Go+Console fallback, env-only key, redaction, hash-only audit, fail-closed dangerous `authorizes:false`, probabilities range-checked, exit codes | M2-01 / M2-03 | `evals/jev_gate` 24 tests; review fixes: pack-relative command, input-error decision block, range validation, dangerous fallback human | verified |
| R6 | Jev shadow: 20 labelled cases (8 playbook + 12 level, >=3 L3); `--check` offline; `--live` key-only/PENDING; promotion gate then explicit approval | M2-01 / M2-02 | `eval_jev_shadow.py --check` 20 valid; live 20/20 correct, 0 errors, p95 728 ms, avg cost $0.00001927, promotion_pass true; summary file exists; `docs/agents/wed-config.json` `jev_auto` enabled 2027-01-01 by Wed approval, scope playbook_pick + level_classify only; invalid enabled config rejected by tests | verified (auto enabled by explicit approval; dangerous ops never auto; low confidence escalates; L3 never downgraded) |
| R7 | Reflect: correction -> regression case with error/category/rule/catching test/check/fails_on_old_bug; validate/run; catching test fails on old bug | M3-01 | `eval_regressions.py --check` and `--run` 3/3; 3 cases incl. old Windows path bug; `evals/wed_mode` tests | verified |
| R8 | Meditate: weekly audit, backup first, branch before edits, contradictions/expired/approval gates, Wed approval, early exit <3, never auto-apply | M3-02 | `meditate-wed-skills` SKILL + `references/audit-checklist.md` reviewed | verified (manual review) |
| R9 | Diagnose: transcript path:line/history evidence, should/shouldn't fire, root-cause categories, regression case output, no code fix | M3-02 | `diagnosing-wed-skills` SKILL + `references/root-causes.md` reviewed | verified (manual review) |
| R10 | Skill contract + receipts + anti-rationalization + Red Flags | M3-03 | contract checks in `verify.py --check mechanisms`; templates skill-contract/receipt/regression-case | verified |
| R11 | Two-axis review (Standards + Spec parallel; Critical blocks) + converge gaps become tasks | M3-03 / M4-05 | contract checks; fresh-context two-axis review of f281298; this convergence comparison | verified |
| R12 | Explain how/why: parallel explorers, evidence from git/issues/docs/memory, VERIFIED/INFERENCE/UNKNOWN, source+date, no edit before how->why->edit | M4-01 | contract checks; `explain-wed-skills` SKILL + how/why references | verified |
| R13 | Grill updates GLOSSARY.md + ADR inline per project; ADR immutability conflict resolved | M4-02 | `grill-glossary-adr.md` contract; ADR 0010 notes immutable/supersede rule | verified |
| R14 | Packaging: pack.json, README, CHANGELOG, VERSION, SCOPE, `.out-of-scope`, LICENSE, changeset, local content-hash lockfile (no fabricated SHAs), per-skill LICENSE/openai.yaml, copy-only/no telemetry | M4-03 | `verify.py --check mechanisms` pack checks + hash verification; installer checks; 24 supply-chain checks | verified |
| R15 | Integration: installer/verifier/evals/context budget/docs support pack; 28 skills/12 commands; README index/wed-mode/Jev PENDING/validator; root skill folders untouched | M4-04 | full `verify.py` 477/0; static 99/99; installer 68/0; supply-chain 24/0; context 14/0; docs 158/0 | verified |
| R16 | Windows verifier fix with regression check failing on old bug | M0-01 | `evals/regressions.json::regression-windows-bash-path` (3/3 PASS); full verify PCB eval passes | verified |
| R17 | Stale docs counts refreshed (ten commands/17/18-skill/uv claims) | M0-02 | docs checks 158/0; grep/refresh of PIPELINE/README.payload/HANDOVER/projectbrief/.omp skill | verified |
| R18 | Honest CI/status; no remote CI claim; parked excluded | M4-05 | local full verify 477/0 recorded in `memory-bank/logs/2027-01-01.md`; remote CI/push parked | verified locally |

## Fresh-context two-axis review

- Reviewed commit: `f281298ae24cc3768af9361fd7be0d344ead143d` (parent `c47c2ab1aa24e8b64cd619be18c71414d81100ad`).
- Standards axis (`StandardsReview`): **no Critical findings**; Major: Jev SKILL command path wrong; Minor: dangerous CLI input-error decision block, probability range check, dangerous success fallback, stale ADR budget wording, hard-coded pass counts.
- Spec axis (`SpecReview`): **no Critical findings**; Minor: full-suite evidence missing in artifact, K14 explicit regression case optional.
- Resolution: all findings fixed after the reviewed commit; full `verify.py` 477/0 and unit suites (22+24), regressions 3/3 re-run after fixes. Follow-up commit records the fixes and this traceability.

## Parked / not claimed

- Jev auto mode is enabled in this repo (2027-01-01, Wed approval) for `playbook_pick` + `level_classify` only; low confidence still escalates, L3 is never downgraded and dangerous operations are never auto-authorized; live shadow result is recorded (2027-01-01: 20/20 correct, 0 errors, p95 728 ms, avg cost $0.00001927).
- Branch `feat/wed-mode-system` was pushed; PR #2 is open with merge approved by Wed 2027-01-01 after the cross-platform pack hash-order fix; remote CI Windows failures are pre-existing on main (see main run 52148015537); merge/install actions are recorded in SESSION.
- PCB live/hardware tickets, manual Ledgerly UI checks, paid evals and new external rating remain parked.
