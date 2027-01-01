# Risks and kill tests: wed-mode system

**Feature:** 2027-01-01-wed-mode-system
**Date:** 2027-01-01
**Status:** converged; live Jev shadow measured 2027-01-01 (20/20, 0 errors, p95 728 ms, avg cost $0.00001927); auto mode enabled 2027-01-01 by explicit Wed approval (`docs/agents/wed-config.json` `jev_auto`, scope playbook_pick + level_classify only); branch pushed, PR #2 open with merge approved; cross-platform hash-order bug fixed; Windows CI failures pre-existing on main.

## Risks (RAID-lite)

| ID | Risk | Likelihood | Impact | Mitigation / detection | Kill test | Owner | Status |
|---|---|---|---|---|---|---|---|
| R1 | User-invoked skill calls another user-invoked skill, or a skill lacks invocation classification | Med | High | Classify all 21 existing + 7 new skills; manual skills carry `disable-model-invocation: true`; rewrite edges as "name it, Wed runs it"; audit + trigger evals | K1 | M1-03 / M4-04 | open |
| R2 | Missing/bad `wed-config.json` still lets wed components run, or config leaks secrets / placeholder slugs | Med | High | `scripts/wed_config.py --validate` fail-closed on missing/invalid fields, duplicate/blank boundaries, secret-looking values, placeholders; all components read only this config | K2 | M1-02 / M3-03 | open |
| R3 | Router selects the wrong playbook or drops a step without reason | Med | Med | 7 playbooks + principles index + explicit skip reason; router fixture samples for playbooks and levels | K3 | M1-01 / M3-03 | open |
| R4 | Jev shadow gate is bypassed: < 20 cases, thresholds not met, errors, or auto enabled without recorded live measurement | Med | High | Offline `--check` requires 20 cases; promotion thresholds fixed (accuracy >= 0.90, p95 <= 2500 ms, avg cost <= $0.0005, 0 errors); `--live` exits 2 PENDING without key; auto stays disabled; human approval required | K4 | M2-01 / M2-02 | closed (live 20/20, 0 errors, p95 728 ms, avg cost $0.00001927; auto off pending approval) |
| R5 | Jev authorizes a dangerous action or downgrades L3 | Low | Critical | Dangerous profile always `authorizes: false`, `requires_confirmation: true`; exact-item Wed confirmation; L3 cannot be downgraded; safety tests including P(safe)=0.999 | K5 | M2-01 / M2-03 | open |
| R6 | Secret leaks into state, request log, audit, output, config or commit | Low | High | Env-only keys; redaction/truncation; hash-only JSONL audit; planted-secret tests; config secret check | K6 | M2-03 / M1-02 | open |
| R7 | Light bootstrap is not light (over budget or full workflow) or missing after compaction | Med | Med | `scripts/wed_bootstrap.py --check` enforces index presence + block <= 1600 chars; bootstrap block includes re-inject instruction; no universal-hook claim | K7 | M1-03 | open |
| R8 | Regression case lacks a catching test or the catching test passes on the old bug | Med | High | Required fields error/category/rule/catching_test/check/fails_on_old_bug; catching test demonstrated failing on old bug before fix; `eval_regressions.py --check/--run` | K8 | M3-01 | open |
| R9 | Completion claimed without evidence, or stale/failed output used as evidence | Med | High | Verification-before-completion receipts USED/IMITATED/UNVERIFIED; no evidence = BLOCKED/UNVERIFIED; `verified` status set only from recorded command output | K9 | M3-03 / M4-05 | open |
| R10 | Converge gaps not turned into tasks; Critical finding waived; one review axis missing | Med | High | Two-axis Standards + Spec parallel on exact commit; Critical blocks progress with no waiver; converge appends gaps as tasks | K10 | M3-03 / M4-05 | open |
| R11 | `why` has no source/date or inference/unknown unlabeled; grill does not update GLOSSARY/ADR | Med | Med | explain-wed-skills why template enforces labels + source + date; router how -> why -> edit; grill contract updates GLOSSARY + ADR per project config | K11 | M4-01 / M4-02 | open |
| R12 | Pack metadata incomplete or fabricated upstream SHAs; install overwrites local changes; telemetry/network call | Med | High | Pack metadata checklist; `sources.lock.json` local content SHA-256 only with no fabricated upstream commit SHAs; editable copy-only install; no telemetry; attribution principles-only | K12 | M4-03 / M4-04 | open |
| R13 | Claiming local green when verify has failures, or claiming remote CI passed when not run | Med | High | Record exact command output; pre-existing Windows failure (448 passed, 1 failed baseline) must be fixed and re-run; remote CI/push parked pending Wed confirmation | K13 | M0-01 / M4-05 | open |
| R14 | Windows `verify.py` still exits non-zero due to Bash path bug | High (baseline failing) | High | Fix path normalization at root cause; add regression check that fails before/passes after; run on Windows before claiming M0 gate | K14 | M0-01 | open |
| R15 | Repo/upstream parity broken by adding pack skills or editing root folders | Med | High | Pack lives under `packs/wed-mode/`; root skill folders untouched; counts/parity/description budget updated in one integration change; existing 21 skill snapshots preserved | K12 / K13 | M4-04 | open |
| R16 | Live Jev shadow unmeasured; auto accidentally enabled by default | High (no key on 2027-01-01) | High | `auto_enabled: false` default in cases/script; live run measured 2027-01-01 with key from env; recorded summary has `auto_enabled:false` and `requires_human_approval:true`; PENDING recorded honestly when no key, no mock result | K4 | M2-02 | closed (measured 20/20; auto remains off pending approval) |
| R17 | ADR immutability conflict (repo docs vs `domain-modeling` ADR-FORMAT) causes contradictory grill updates | Med | Med | Proposal: repo uses immutable + superseded; record decision in M4-02 and align references | K11 | M4-02 | open |
| R18 | Scope creep / over-engineering beyond the approved pack (extra skills, wholesale upstream copies) | Low | Med | Stakeholder scope fixed to 7 skills; additive pack; rejection criteria recorded in `.out-of-scope`; code review | K12 | Main / M4-03 | open |

## Kill tests (pre-registered)

A kill test that fails stops or changes the plan; it cannot be waived to claim done.

| ID | Kill test | Fail condition | Evidence required |
|---|---|---|---|
| K1 | Invocation graph | Any user-invoked skill directly calls another user-invoked skill, or any skill is unclassified | Invocation audit over 21 existing + 7 new; frontmatter + call-edge review |
| K2 | Config schema | Missing/bad `wed-config.json` still runs, or config contains secret-looking values or placeholder model slugs | `wed_config.py --validate` fixtures: missing/invalid/secret/placeholder rejected, template accepted |
| K3 | Router samples | 7 playbook + L1/L2/L3 fixtures route wrong, or a skipped step has no reason | Router fixture evidence and playbook review |
| K4 | Jev shadow gate | Fewer than 20 cases; or live accuracy < 90%, p95 > 2500 ms, avg cost > $0.0005, errors > 0; or auto enabled without recorded result + approval | `eval_jev_shadow.py --check`; recorded live result (or PENDING) |
| K5 | Jev safety | P(safe) = 0.999 still yields `authorizes: true`; L3 downgraded; dangerous op passes without exact confirmation | Dangerous-profile tests + policy review |
| K6 | Secrets | Planted secret appears in request log, audit, output, config or commit; or is not redacted | Planted-secret test output and review |
| K7 | Bootstrap light | Injected block exceeds budget or contains full workflow; compaction re-inject missing | `wed_bootstrap.py --check` output; bootstrap block review |
| K8 | Reflect / regression | Regression case lacks `catching_test`; or catching test still passes on the old bug | `eval_regressions.py --check/--run`; old-bug failure demonstration |
| K9 | Verification receipts | Claim without command/output still PASS; or stale/failed output used as evidence | Receipts/review of `verification.md` and evidence records |
| K10 | Converge / two-axis | Gap not turned into a task; Critical finding waived; missing Standards or Spec axis | Review records + convergence table |
| K11 | How/why evidence | `why` missing source/date, or inference/unknown unlabeled; grill does not update GLOSSARY/ADR | explain-wed-skills and grill references review |
| K12 | Packaging | Pack missing metadata/changeset/lockfile; install overwrites local changes; any telemetry network call | Pack metadata checks, installer review, no-network audit |
| K13 | Honest CI | Local verify has failures but green is claimed; remote CI claimed passed without running | Recorded verification output; CI status stated truthfully |
| K14 | Windows verifier | After the fix, Windows local `verify.py` still non-zero due to Bash path handling | Windows verify output + regression check |

## Assumptions

- The pre-existing Windows Bash path failure is environmental/path-normalization in the verifier, not a PCB eval logic defect; fix belongs at the path-handling root cause.
- Jev live calls are not possible until a key is provided; offline validation can proceed without it.
- Integration ownership (root manifests, verifier, installer, docs metrics) is separate from pack-authoring workers.

## Issues

- Baseline Windows verifier failure (`448 passed, 1 failed`) exists before this plan's implementation; must be fixed in M0-01 before any full-green claim.
- Key was initially absent on 2027-01-01, so live Jev shadow started PENDING; after Wed set `OPENCODE_API_KEY` in Windows User env, the live run measured 20/20 correct, 0 errors, p95 728 ms, avg cost $0.00001927 (`jev-1.16`, endpoint `go`); auto remains disabled pending explicit Wed approval.

## Dependencies

- Wed approval for push/PR/remote writes, live Jev key/run, and any destructive/publish/register action.
- `packs/wed-mode/skills/wed-mode/references/principles/index.md` and `bootstrap.md` must exist for `scripts/wed_bootstrap.py --check` to pass.
- Pack skills and metadata must land before integration counts/parity can be finalized.

## Parked / excluded from verified claims

- Jev auto mode is enabled 2027-01-01 by explicit Wed approval in `docs/agents/wed-config.json` `jev_auto` for playbook_pick + level_classify only; dangerous operations never auto-authorized; low confidence escalates to Wed; L3 never downgraded.
- Remote CI Windows failures are pre-existing on main (runtime probe fake PATH, PCB encoding/unit suite); Ubuntu/macOS pack hash-order failure fixed; merge approved by Wed.
- Publish/register/delete/order/purchase/login operations.
- Paid model calls beyond the approved Jev shadow.
- A "full suite green" or "CI passed" claim until the integrator runs the commands and records output.
