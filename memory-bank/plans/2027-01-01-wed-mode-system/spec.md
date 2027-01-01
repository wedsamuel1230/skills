# Spec: wed-mode system

**Feature:** 2027-01-01-wed-mode-system
**Date:** 2027-01-01
**Status:** approved at plan gate; implementation in progress on `feat/wed-mode-system`

## Goal

Add an additive wed-mode pack that gives the kit a manual playbook router, one setup-once repo config, an explicit invocation axis, a typed Jev decision layer limited to playbook pick and L1/L2/L3 classification (shadow-only, never authorizing), a reflect/meditate/diagnose discipline loop, how/why evidence mode, and pack metadata — without editing upstream root skill folders or claiming unverified results.

## Deliverables by milestone

### M0 — Readiness

- Fix the pre-existing Windows Bash path failure in the PCB numbers eval path handling in the verifier; add a regression check that fails on the old bug and passes after the fix (K14).
- Refresh stale document counts without deleting files: `PIPELINE.md` / `README.payload.md` ("ten commands"), `HANDOVER.md` (17 skills/10 commands), `memory-bank/projectbrief.md` (17 skills), `.omp/skills/verify-skills-kit/SKILL.md` (18 skills/10 commands/uv); align with the actual counts after integration.
- Create this dated plan artifact set under `memory-bank/plans/2027-01-01-wed-mode-system/` with `features.json` gates.

### M1 — Foundation (router, config, invocation axis, bootstrap)

- Additive pack root `packs/wed-mode/` with `pack.json`, `README.md`, `CHANGELOG.md`, `VERSION`, `SCOPE.md`, `.out-of-scope`, `LICENSE`, `changeset/0001-initial.md`, `sources.lock.json`; each skill gets `LICENSE` (MIT) and `agents/openai.yaml` (`interface.display_name`, `short_description`, `default_prompt`).
- `wed-mode` (manual): reads `references/principles/index.md`; matches exactly one of 7 playbooks (`pcb-review`, `fyp-debug`, `stt-tts`, `competition`, `repo-cleanup`, `ig-audit`, `generic`); copies playbook steps verbatim into todo; skipped steps keep an explicit skip reason; routes to existing skills; references `references/playbooks/*.md`, `references/bootstrap.md`, and `references/contracts/{anti-rationalization,verification-receipts,skill-contract,two-axis-review,converge}.md` (each playbook names gates, owner, verification surface, and what must be logged).
- `setup-wed-skills` (manual): inspects repo, confirms with Wed, writes one `docs/agents/wed-config.json`; uses `templates/wed-config.json` and `python scripts/wed_config.py --validate`; idempotent default behavior; never writes an unconfirmed model slug; no secrets; edits existing config rather than duplicating; all wed components read only this config.
- `scripts/wed_config.py` (stdlib, Python >= 3.9): config schema and validator CLI (`--validate [PATH]`, `--show-defaults`, `--write-template PATH`); fails non-zero on missing/invalid fields, duplicate/blank `dangerous_boundaries`, secret-looking values, or unconfirmed placeholder model slugs; importable `load_config` / `validate_config`.
- `scripts/wed_bootstrap.py` (stdlib): prints only the light bootstrap block (wed-mode index + L1/L2/L3, not the full workflow); `--check` validates referenced index exists and block length is <= 1600 chars; no file writes by default; resolves `packs/wed-mode/skills/wed-mode/references/{principles/index,bootstrap}.md` in kit or payload layout and fails if missing.
- Invocation audit: classify all existing 21 skills plus the 7 new skills; no user-invoked skill calls another user-invoked skill.

### M2 — Jev via OpenCode Go (playbook pick + L1/L2/L3 only)

- `packs/wed-mode/skills/jev-decision-gate/` (model-invoked): `SKILL.md`, `references/{api,decision-points}.md`, `scripts/jev_decide.py`, `LICENSE`, `agents/openai.yaml`; root draft `jev-decision-gate/` removed after move.
- `scripts/jev_decide.py` (stdlib): OpenCode Go System One endpoint (`POST https://opencode.ai/inference/go/systemone/v1/systemone`), Bearer `OPENCODE_API_KEY` (fallback `OPENCODE_GO_API_KEY`) from env only, model `jev-1.16` default; Console fallback; env-only keys; secret redaction and long-string truncation; hash-only JSONL audit (SHA-256 of prepared state+questions, never raw state or key); fail-closed dangerous profile with `authorizes: false` and `requires_confirmation: true`; exit codes 0 decision, 2 invalid request, 3 unavailable (fallback, never approval).
- Decision surface is narrow: **playbook pick** (choice over the 7 playbooks + `ask`/`other`) and **L1/L2/L3 classify** (choice over L1/L2/L3). Nothing else is auto-decided. Unknown/low confidence escalates to Wed.
- Thresholds fixed: `noul` p >= 0.7 yes / p <= 0.3 no / middle escalate; `choice` top p >= 0.75 else escalate; `score` confidence >= 0.65 else escalate; dangerous profile `safe` p >= 0.95 -> `advise_allow`, p <= 0.05 -> `advise_block`, else `confirm`, always advice only.
- Fallback chain: Go Jev -> Console Jev -> main LLM -> human. Mock/fixtures are never used for real decisions. Missing key/timeout/rate limit/401/429/invalid response -> fallback; never treat as approval.
- Shadow mode: `evals/jev_shadow_cases.json` has exactly 20 labelled generic single-choice cases (8 playbook-pick + 12 L1/L2/L3 including at least 3 clear L3); promotion gate `min_cases: 20`, accuracy >= 0.90, p95 latency <= 2500 ms, average cost <= $0.0005, no errors, `auto_enabled: false`, `requires_human_approval: true`.
- `scripts/eval_jev_shadow.py`: `--check` validates cases offline; `--live` needs a key, calls the real endpoint once per case, writes `evals/results-jev-shadow-<date>.json`, never enables auto; without a key exits 2 PENDING and sends nothing.
- `evals/jev_gate/test_jev_decide.py` unit tests reference the moved pack script path.
- Dangerous ops: install/delete/purchase/login/publish/register/order/push/remote writes always need exact-item Wed confirmation; Jev never authorizes even with P(safe) = 0.999.
- Secrets never appear in state, output, audit, commit or repo files.

### M3 — Discipline loop

- `reflect-wed-skills` (manual): correction -> regression case with `error`, `category`, `rule`, `catching_test`; recorded in `evals/regressions.json` via `templates/regression-case.json`; the catching test must fail on the old bug before the fix and pass after; validate with `python scripts/eval_regressions.py --check` and run with `--run`; exclude one-off noise.
- `meditate-wed-skills` (manual): weekly audit with existing cleanup; back up first; create a branch before edits; audit skills vs memory, contradictions, expired notes, missing/weak approval gates; require Wed approval before destructive/register/publish/change actions; report actions taken and open questions; early exit if fewer than 3 actionable items; never auto-apply skill changes; read `docs/agents/wed-config.json` paths.
- `diagnosing-wed-skills` (manual): read transcript line evidence (`path:line` or history ref); identify which skill should have fired and which should not; categorize root cause (description/trigger, invocation-boundary violation, missing contract, missing check, wrong playbook/route); output a regression case in the reflect format and hand off to `reflect-wed-skills`; do not fix code in the diagnosis step.
- `scripts/eval_regressions.py` (stdlib): loads `evals/regressions.json` (or `--path`); validates schema (`version: 1`, `cases` list, each with non-empty `id`, `error`, `category`, `rule`, `catching_test`, `check` list using `{python}`, `fails_on_old_bug`); `--check` validates only; `--run` executes each check with `{python}` replaced by `sys.executable`, reports PASS/FAIL, exits non-zero on any failure; no network; importable `validate_cases`.
- Templates: `templates/regression-case.json`, `templates/skill-contract.md` (trigger, negative scope, invocation type, prerequisites, inputs, output evidence, verdict PASS/FAIL/BLOCKED, dangerous boundary, schedule/stage), `templates/receipt.json` (`status` one of USED/IMITATED/UNVERIFIED, `claim`, evidence command/output, timestamp).
- Skill contract, anti-rationalization excuse -> reality table with Red Flags for major skills, receipts, two-axis review (Standards + Spec parallel; Critical blocks progress; no waive), and converge (compare spec/plan/tasks/code; gaps become new tasks) live in `packs/wed-mode/skills/wed-mode/references/contracts/`.
- Skill eval: positive/negative trigger examples for each new skill, run in CI, failures reported honestly. Verification-before-completion: no evidence = BLOCKED/UNVERIFIED.

### M4 — Knowledge, glossary/ADR, packaging, integration

- `explain-wed-skills` (model-invoked): `how` (architecture explanation with parallel explorers, `references/how.md` template) and `why` (evidence from git/issues/docs/memory; label verified vs inference vs unknown; cite source + date; `references/why.md` template); do not edit unless router says edit after how -> why; no invented evidence.
- Router rule how -> why -> edit; grill contract updates the project `GLOSSARY.md` + ADR inline via configured paths (FYP, STT, PCB each use their own config); resolves the repo README vs `domain-modeling` ADR-FORMAT conflict (proposal: repo uses immutable + superseded).
- Packaging: `packs/wed-mode/` metadata complete as above; `sources.lock.json` is `source_kind: local` with per-skill `content_sha256` filled by the integrator (no fabricated upstream commit SHAs; upstream attribution is principles-only MIT); editable copy first; install never auto-overwrites local changes; no telemetry; no network call on install/use of wed-mode.
- Integration: installer/verifier/evals support pack skills; update all counts/parity lists/description budget/docs metrics in one change; root README gets index, wed-mode entry, Jev shadow status (PENDING/no auto), and validator/eval usage; bootstrap pointers added without claiming universal hooks.

## Invocation axis

| Kind | Rule | Skills |
|---|---|---|
| user-invoked (manual) | `disable-model-invocation: true`; human-triggered orchestration; may name another user-invoked skill and ask Wed to run it, never call it directly; may call model-invoked skills | existing 9: `grill-with-docs`, `to-spec`, `to-tickets`, `implement`, `implement-spec`, `retro`, `handoff`, `setup-matt-pocock-skills`, `triage`; new 5: `wed-mode`, `setup-wed-skills`, `reflect-wed-skills`, `meditate-wed-skills`, `diagnosing-wed-skills` |
| model-invoked | auto-triggered reusable discipline; may be called by user-invoked or model-invoked skills | existing 12: `grilling`, `domain-modeling`, `research`, `tdd`, `code-review`, `memory-bank-management`, `codebase-design`, `writing-for-agents`, `easyeda-api`, `easyeda-format`, `easyeda-agent`, `pcb-layout-design`; new 2: `explain-wed-skills`, `jev-decision-gate` |

Any user-invoked -> user-invoked call edge found by audit is rewritten as "name it and ask Wed to run it".

## Setup-once config

`docs/agents/wed-config.json` is the single per-repo config, written once by `setup-wed-skills` and read by all wed components:

```json
{
  "version": 1,
  "tracker": "local",
  "labels": {"discipline": "wed/discipline", "stage": "wed/stage", "risk": "wed/risk"},
  "docs": {"adr": "docs/adr", "glossary": "docs/glossary.md", "domain": "docs/domain"},
  "model_roles": {"code": "...", "judgment": "...", "review": "..."},
  "dangerous_boundaries": ["install", "delete", "purchase", "login", "publish", "register", "order", "push", "remote_write"]
}
```

Validation rejects missing/invalid fields, blank/duplicate dangerous boundaries, secret-looking values anywhere, and unconfirmed placeholder model slugs (`<...>`, TBD, todo). No secret is ever stored in config. Editing an existing config is preferred over creating a duplicate.

## Jev shadow gate

- Exactly 20 labelled cases; offline validation and live measurement are separate.
- Promotion requires 20 cases, accuracy >= 0.90, p95 latency <= 2500 ms, average cost <= $0.0005, 0 errors, and explicit human approval; `auto_enabled` stays false until then.
- `--live` without a key is PENDING (exit 2), never faked. Live results are recorded only from a real run.
- Threat model: Jev is advisory for closed questions only; it never authorizes dangerous actions, never downgrades L3, and never supplies facts that can be read/run locally.

## Discipline loop

- Correction -> regression case -> catching test fails on old bug and passes after fix -> validation via `eval_regressions.py`.
- Weekly meditation audits and reports; edits happen only on a branch after backup and with required Wed approval.
- Diagnosing works from transcript line evidence and outputs a regression case without editing code.
- Receipts distinguish USED / IMITATED / UNVERIFIED; absence of command output or evidence is BLOCKED/UNVERIFIED, not PASS.
- Two-axis review: Standards and Spec run in parallel on an exact commit; Critical findings block progress and cannot be waived.
- Converge: compare spec, plan, tasks, code; every gap becomes a new task, not a waiver.

## How/why

- `how`: architecture explanation with parallel explorers and references templates.
- `why`: evidence from git/issues/docs/memory with verified / inference / unknown labels and source + date.
- Router rule: how -> why -> edit; edits only when the router reaches edit after how and why.

## Packaging

- Additive `packs/wed-mode/` with manifest/index, README, CHANGELOG, VERSION 0.1.0, SCOPE.md, `.out-of-scope`, MIT LICENSE, changeset, and `sources.lock.json`.
- Local pack lockfile records local version and content SHA-256 per skill; no fabricated upstream commit SHAs. Upstream repos are MIT principles-only attribution.
- Editable copy first; no auto-update that overwrites local changes; no telemetry.
- Root README index entry, wed-mode entry, Jev shadow status (PENDING/no auto), validator/eval usage documented by integration.

## Out of scope / parked

- Live Jev shadow run (needs `OPENCODE_API_KEY` + Wed approval; currently PENDING).
- Push, PR, GitHub issue updates, remote CI runs.
- Publish/register/delete/order/purchase/login actions (exact-item Wed confirmation required anyway).
- Paid model calls beyond the approved Jev shadow run; wholesale upstream skill installation; editing root skill folders in place.
- Claiming a green full suite or CI before the integrator runs verification and records output.
