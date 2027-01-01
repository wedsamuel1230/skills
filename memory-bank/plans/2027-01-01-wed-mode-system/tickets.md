# Tickets: wed-mode system

**Feature:** 2027-01-01-wed-mode-system
**Date:** 2027-01-01
**Branch:** `feat/wed-mode-system` (local only; no push)
**Status:** published; execution in progress; evidence pending integration. No checkbox below is claimed as verified until recorded in `verification.md` or a later evidence artifact.

## M0 — Readiness

### M0-01 Fix Windows Bash-path failure in verifier

**Blocked by:** none.
**Files:** `scripts/verify.py` (or `scripts/verify_core.py` path handling for `eval-pcb-numbers.sh`), regression check/probe.

**Acceptance criteria**
- [ ] Pre-existing Windows failure (`448 passed, 1 failed`; `/bin/bash: ...evalseval-pcb-numbers.sh: No such file or directory`) is fixed at the path-normalization root cause.
- [ ] A regression check fails on the old behaviour and passes after the fix (K14).
- [ ] No skip or false pass introduced.

### M0-02 Refresh stale doc counts without deletion

**Blocked by:** none (counts finalized with M4-04).
**Files:** `PIPELINE.md`, `README.payload.md`, `HANDOVER.md`, `memory-bank/projectbrief.md`, `.omp/skills/verify-skills-kit/SKILL.md` (only where stale counts/wording are wrong).

**Acceptance criteria**
- [ ] "ten commands" / "17 skills" / "18 skills" / stale `uv` claims are replaced with current accurate wording or regenerated counts.
- [ ] No file deleted; historical rater/evidence documentation untouched.
- [ ] Docs-claims checks still pass once updated.

### M0-03 Plan artifacts and feature gates

**Blocked by:** none.
**Files:** `memory-bank/plans/2027-01-01-wed-mode-system/{discovery,spec,tickets,plan,principles,risks,verification,convergence}.md`, `features.json`.

**Acceptance criteria**
- [ ] All required plan artifacts exist and are non-blank.
- [ ] `features.json` uses `{python}` list checks for pack/script invariants.
- [ ] Evidence that has not been run is marked pending; no green claim.

## M1 — Foundation

### M1-01 Add pack layout + `wed-mode` router skill

**Blocked by:** M0-03.
**Files:** `packs/wed-mode/skills/wed-mode/{SKILL.md,LICENSE,agents/openai.yaml}`, `references/principles/index.md`, `references/playbooks/{pcb-review,fyp-debug,stt-tts,competition,repo-cleanup,ig-audit,generic}.md`, `references/bootstrap.md`, `references/contracts/{anti-rationalization,verification-receipts,skill-contract,two-axis-review,converge}.md`.

**Acceptance criteria**
- [ ] `wed-mode` is manual (`disable-model-invocation: true`) with the exact approved description.
- [ ] Reads principles index; matches exactly one of 7 playbooks; copies steps verbatim; skipped steps keep explicit skip reason; routes to existing skills.
- [ ] User-invoked skills never call another user-invoked skill (name it, tell Wed to run it); model-invoked may be called.
- [ ] L1/L2/L3 rules, L3 never downgraded, dangerous ops exact-item confirmation, Jev limits, router rule how -> why -> edit, light bootstrap, non-mandatory workflow stated.
- [ ] Contract references cover anti-rationalization + Red Flags, receipts USED/IMITATED/UNVERIFIED, skill contract fields, two-axis review, converge.
- [ ] Relative links within the skill resolve; LICENSE + `agents/openai.yaml` present.

### M1-02 `setup-wed-skills` + config validator

**Blocked by:** M0-03.
**Files:** `packs/wed-mode/skills/setup-wed-skills/{SKILL.md,LICENSE,agents/openai.yaml}`, `scripts/wed_config.py`, `templates/wed-config.json`.

**Acceptance criteria**
- [ ] `setup-wed-skills` is manual with the exact approved description; inspects repo, confirms with Wed, writes one `docs/agents/wed-config.json`; idempotent; never writes unconfirmed model slugs; no secrets; edits existing config instead of duplicating.
- [ ] `scripts/wed_config.py` is stdlib-only, Python >= 3.9, importable without side effects, with `--validate [PATH]`, `--show-defaults`, `--write-template PATH?`.
- [ ] Validator rejects missing/invalid fields, duplicate/blank dangerous boundaries, secret-looking values, and placeholder model slugs; `templates/wed-config.json` validates.
- [ ] Default dangerous boundaries include install/delete/purchase/login/publish/register/order/push/remote_write.

### M1-03 Invocation audit + light bootstrap

**Blocked by:** M1-01, M1-02.
**Files:** `scripts/wed_bootstrap.py`, `references/bootstrap.md` alignment, invocation classification audit (plan/evidence), `packs/wed-mode/skills/wed-mode/references/principles/index.md`.

**Acceptance criteria**
- [ ] All 21 existing + 7 new skills are classified user-invoked or model-invoked; no unclassified skill; no user-invoked -> user-invoked call edge (K1).
- [ ] `scripts/wed_bootstrap.py` prints only the light block (index + L1/L2/L3, not full workflow); `--check` validates referenced index and block <= 1600 chars; no writes by default; fails if files missing (K7).
- [ ] Compaction re-injection documented in portable bootstrap block; no false claim of universal host hooks.

## M2 — Jev via OpenCode Go

### M2-01 Jev pack skill, execution script, shadow cases, tests

**Blocked by:** M1-01.
**Files:** `packs/wed-mode/skills/jev-decision-gate/{SKILL.md,LICENSE,agents/openai.yaml,scripts/jev_decide.py,references/api.md,references/decision-points.md}`; remove root `jev-decision-gate/`; `evals/jev_shadow_cases.json`; `scripts/eval_jev_shadow.py`; `evals/jev_gate/test_jev_decide.py`.

**Acceptance criteria**
- [ ] Root draft moved into pack; `git status` no longer shows root `jev-decision-gate/`; existing robust script behaviour kept (Go endpoint, Console fallback, env-only keys, redaction, hash-only audit, fail-closed dangerous with `authorizes: false`).
- [ ] Decision surface narrowly playbook pick + L1/L2/L3; low confidence -> Wed; L3 never downgraded; dangerous ops exact-item Wed confirmation and Jev never authorizes.
- [ ] Shadow cases exactly 20 generic single-choice cases: 8 playbook-pick + 12 L1/L2/L3 including >= 3 clear L3; `--check` validates offline; `--live` requires key, exits 2 PENDING without a key, never enables auto, writes `evals/results-jev-shadow-<date>.json`.
- [ ] Promotion thresholds recorded: 20 cases, accuracy >= 0.90, p95 <= 2500 ms, avg cost <= $0.0005, 0 errors, human approval required.
- [ ] Unit tests reference moved pack script; tests are deterministic and offline.

### M2-02 Live Jev shadow measurement (parked until key + approval)

**Blocked by:** M2-01; `OPENCODE_API_KEY` available; Wed approval for live run.
**Files:** `evals/results-jev-shadow-<date>.json` (only from a real run), evidence record.

**Acceptance criteria**
- [ ] Real 20-case live run executed with recorded accuracy, p95 latency, average cost, errors; auto stays disabled unless thresholds pass and human approves.
- [ ] If no key/approval: recorded as PENDING (exit 2), nothing sent, no fabricated result; auto remains disabled.

### M2-03 Jev safety and secrets tests

**Blocked by:** M2-01.
**Files:** `evals/jev_gate/test_jev_decide.py` (safety/redaction cases), evidence.

**Acceptance criteria**
- [ ] P(safe) = 0.999 still returns `authorizes: false`; L3 cannot be downgraded; dangerous op cannot pass without exact confirmation (K5).
- [ ] Planted secret never appears in prepared request log, audit, output or commit; redaction proven (K6).
- [ ] Fallback chain and exit 3 never treated as approval; mock/fixture never used for real decisions.

## M3 — Discipline loop

### M3-01 `reflect-wed-skills` + regression harness

**Blocked by:** M1-01, M1-02.
**Files:** `packs/wed-mode/skills/reflect-wed-skills/{SKILL.md,LICENSE,agents/openai.yaml,references/...}`, `templates/regression-case.json`, `scripts/eval_regressions.py`, `evals/regressions.json`.

**Acceptance criteria**
- [ ] `reflect-wed-skills` is manual with exact description; correction -> regression case fields error/category/rule/catching_test; recorded in `evals/regressions.json`; catching test must fail on old bug and pass after; validate `--check` and run `--run`; exclude one-off noise.
- [ ] `scripts/eval_regressions.py` stdlib-only: schema validation (`version: 1`, cases list, required non-empty fields, `check` list with `{python}`, `fails_on_old_bug`), `--check`, `--run` executing via `sys.executable`, non-zero on failure, no network.
- [ ] `evals/regressions.json` has version 1 with 1-2 sample regression cases with cross-platform checks passing now and documented old-bug expectation.
- [ ] `evals/wed_mode/test_wed_scripts.py` covers config validation, bootstrap, regression validator/run; deterministic tempfile-based.

### M3-02 `meditate-wed-skills` + `diagnosing-wed-skills`

**Blocked by:** M3-01.
**Files:** `packs/wed-mode/skills/meditate-wed-skills/`, `packs/wed-mode/skills/diagnosing-wed-skills/`.

**Acceptance criteria**
- [ ] Both are manual with exact approved descriptions and self-contained references.
- [ ] Meditate: weekly audit with existing cleanup; backup first; branch before edits; audit skills vs memory, contradictions, expired notes, approval gates; Wed approval before destructive/register/publish/change; report; early exit if < 3 actionable items; never auto-apply skill changes; reads `docs/agents/wed-config.json` paths.
- [ ] Diagnose: transcript line evidence (`path:line` or history ref), which skill should/shouldn't fire, root-cause categories, outputs regression case in reflect format, hands off to `reflect-wed-skills`, does not fix code.

### M3-03 Skill contract, receipts, anti-rationalization, two-axis review, converge, eval coverage

**Blocked by:** M1-01, M3-01.
**Files:** `templates/skill-contract.md`, `templates/receipt.json`, `packs/wed-mode/skills/wed-mode/references/contracts/*.md`, eval trigger positive/negative examples for new skills (integration), verification-before-completion references.

**Acceptance criteria**
- [ ] Contract fields present: trigger, negative scope, invocation type, prerequisites, inputs, output evidence, verdict PASS/FAIL/BLOCKED, dangerous boundary, schedule/stage.
- [ ] Receipts template uses USED/IMITATED/UNVERIFIED with claim, evidence command/output, timestamp; no evidence means BLOCKED/UNVERIFIED (K9).
- [ ] Anti-rationalization table + Red Flags for major skills are grounded in real failures, not long ban lists.
- [ ] Two-axis review Standards + Spec parallel; any Critical finding blocks progress and cannot be waived (K10).
- [ ] Converge compares spec/plan/tasks/code and appends gaps as new tasks (K10).
- [ ] New skills have positive/negative trigger examples in evals; failures reported honestly.

## M4 — Knowledge, glossary/ADR, packaging, integration

### M4-01 `explain-wed-skills` (how/why)

**Blocked by:** M1-01.
**Files:** `packs/wed-mode/skills/explain-wed-skills/{SKILL.md,LICENSE,agents/openai.yaml,references/how.md,references/why.md}`.

**Acceptance criteria**
- [ ] Model-invoked with exact approved description; `how` = architecture explanation + parallel explorers + template; `why` = evidence from git/issues/docs/memory labeled verified/inference/unknown, source + date, template; no edits unless router says edit after how -> why; no invented evidence (K11).

### M4-02 Grill -> GLOSSARY/ADR contract and ADR conflict resolution

**Blocked by:** M1-02, M4-01.
**Files:** grill contract references in pack/skill docs; repo ADR note (`docs/adr/README.md` or equivalent) and glossary path wiring via project config.

**Acceptance criteria**
- [ ] Grill updates project `GLOSSARY.md` + ADR inline using configured paths (FYP/STT/PCB each own config).
- [ ] Repo README vs `domain-modeling` ADR-FORMAT conflict resolved/documented (proposal: immutable + superseded).
- [ ] Router rule how -> why -> edit enforced in `wed-mode` and `explain-wed-skills` references.

### M4-03 Pack metadata, licenses, lockfile

**Blocked by:** M1-01, M1-02, M3-01, M3-02, M4-01, M2-01 (files present).
**Files:** `packs/wed-mode/pack.json`, `README.md`, `CHANGELOG.md`, `VERSION`, `SCOPE.md`, `.out-of-scope`, `LICENSE`, `changeset/0001-initial.md`, `sources.lock.json`; per-skill `LICENSE` + `agents/openai.yaml`; `changeset/0001-initial.md`; `sources.lock.json` content hashes filled by integrator.

**Acceptance criteria**
- [ ] `pack.json`: name wed-mode, version 0.1.0, license MIT, description, entry_skill wed-mode, skills list of all 7, config docs/agents/wed-config.json, python >=3.9, source_kind local, attribution URLs (MIT principles-only inspiration).
- [ ] Pack README covers purpose, editable copy-only install, wed-mode entry, config, Jev shadow PENDING/no auto, validator/eval usage; CHANGELOG, VERSION 0.1.0, SCOPE.md, `.out-of-scope`, MIT LICENSE, changeset exist.
- [ ] `sources.lock.json` local schema with per-skill `content_sha256` filled; no fabricated upstream commit SHAs (K12).
- [ ] Each skill folder has LICENSE (root MIT copy) and `agents/openai.yaml` with display_name/short_description/default_prompt.

### M4-04 Integration: installer, verifier, evals, counts, root README

**Blocked by:** M1-01, M1-02, M1-03, M2-01, M3-01, M3-02, M3-03, M4-01, M4-03.
**Files:** `install.py` and wrappers if pack skills are installed/payloaded; `scripts/verify.py` / `scripts/verify_docs.py` / `scripts/eval_skills.py` / `scripts/sync-skills.py` counts and parity; `overrides/descriptions.json` if needed for new skills; `README.md`, `MANIFEST.md`, `NOTICE.md`, docs metrics, `sources.json`/lock only if required; `templates/AGENTS.md` bootstrap pointer.

**Acceptance criteria**
- [ ] Pack skills are discoverable/installed copy-only (editable copy, never overwrite local changes, no telemetry) and all counts/parity/description budget are consistent in one change.
- [ ] Root README adds index, wed-mode entry, Jev shadow status (PENDING/no auto), validator/eval usage.
- [ ] Existing 21 root skill folders and upstream snapshots remain untouched; local descriptions only via `overrides/descriptions.json`.
- [ ] New skills have trigger eval coverage; `evals/cases.json`/static/outcome checks consistent.
- [ ] Invocation boundaries enforced across all 28 skills (12+9 existing, 2+5 new).

### M4-05 Verification, fresh-context review, convergence, memory

**Blocked by:** all M0–M4-04.
**Files:** `memory-bank/plans/2027-01-01-wed-mode-system/{verification,convergence}.md`, evidence artifacts, `memory-bank/SESSION.md`, `memory-bank/activeContext.md`, `memory-bank/logs/2027-01-01.md`, `memory-bank/master-plan.md` if needed.

**Acceptance criteria**
- [ ] Deterministic gates run and recorded with exact commands + outputs: `python scripts/verify.py`, `python scripts/verify_feature.py 2027-01-01-wed-mode-system`, `python scripts/wed_config.py --validate templates/wed-config.json`, `python scripts/wed_bootstrap.py --check`, `python scripts/eval_regressions.py --check`, `python scripts/eval_jev_shadow.py --check`, unit tests for jev gate and wed scripts.
- [ ] Fresh-context review on exact commit; findings recorded; Critical blocks.
- [ ] Converge step compares spec/plan/tasks/code; gaps appended as tasks; `convergence.md` only flips to `Status: converged` after comparison.
- [ ] Parked items (live Jev shadow, remote CI/push, publish/register/delete) explicitly excluded from verified claims; no green claim without output.
- [ ] Memory bank updated honestly; no commit/push beyond local branch.

## Frontier

Start M0-01 / M0-02 / M0-03. M1 starts once plan artifacts exist (M0-03). M2 starts once pack layout and `wed-mode` references exist (M1-01). M3 depends on M1-01/M1-02; M4 integration depends on all pack skills and metadata. M2-02 (live Jev) is parked until a key and Wed approval exist.
