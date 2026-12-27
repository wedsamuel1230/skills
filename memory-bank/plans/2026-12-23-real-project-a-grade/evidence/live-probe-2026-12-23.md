# Live trigger eval feasibility probe (2026-12-23)

Read-only probe of whether `omp` 19.8.9 can run the kit's live trigger eval.
No repo code edited; the smoke run used a temporary copy outside the repo.

## Environment / auth

- Harness: `omp/19.8.9` (`omp --version`), executable at `C:\Users\samue\.local\bin\omp.EXE` (from runner output).
- Date: 2026-12-23.
- Default model in `~/.omp/agent/config.yml`: `opencode-go/deepseek-v4.1-flash`
  (roles: default `opencode-go/deepseek-v4.1-flash`, smol `opencode-go/beam-contributor:auto`,
  slow/advisor `opencode-go/glm-5.3:auto`).
- `omp usage` reports two authenticated providers: **OpenCode Go** (1 account; plan
  OpenCode Go; 5h 5% used, weekly 5% used, monthly 40% used) and **GitHub Copilot**
  (1 account; monthly credits 76/200). No API keys printed.
- `omp auth-broker status`: "No auth-broker configured".
- `omp models --json` entry for `opencode-go/deepseek-v4.1-flash` (DeepSeek V4.1 Flash 1214):
  1,000,000 context, 384,000 max output, reasoning/thinking `low,high,max`,
  metadata pricing `input 0.15 / output 0.6 / cacheRead 0.003` per 1M tokens.

## Runner contract (`scripts/eval_skills.py`)

- `live_checks()` resolves `omp` with `shutil.which("omp")`, loads `overrides/descriptions.json`
  and `evals/cases.json` (`trigger_cases`), builds a skill-menu prompt per case, and invokes:
  `[omp, "--model", model, "-p", prompt]` with a 120s per-call timeout.
- `--live` requires `--model`; `--trials` defaults to 3; `--limit` caps cases.
- Writes `evals/results-live-<date>.md` in the working copy.
- Dataset: 68 trigger cases (41 train / 27 held-out; 49 trigger / 19 not-trigger), 17 skills.

## Smoke run (bounded: 1 case, 1 trial)

Command executed from a temp copy (`C:\Users\samue\AppData\Local\Temp\omp-live-probe-seypfxip\kit`):

```
python scripts/eval_skills.py --live --model opencode-go/deepseek-v4.1-flash --trials 1 --limit 1
```

Result:

- Exit code: `0`
- Elapsed: `4.03s` (Python copy + one `omp -p` call)
- stdout:
  `live: 1/1 cases at >=0.5 pass rate (1 trials/case); wrote evals/results-live-2026-12-23.md`
- stderr: empty
- Result file written: `evals/results-live-2026-12-23.md` with model
  `opencode-go/deepseek-v4.1-flash`, harness path, case `grilling-pos-en-train`
  (split train, en, expect trigger), pass rate `1/1`, choice `grilling`, per-skill avg `1.00`.
- Note: the temp copy inherited a pre-existing `evals/results-live-2026-11-30.md`
  (10/10, older format) from the repo; the smoke run wrote the separate 2026-12-23 file.

## Full-suite feasibility (68 cases x 3 trials = 204 calls, NOT run)

- Sequential runtime estimate: ~3-4s per `omp -p` call => **~10-14 minutes** (upper bound
  roughly 204 x 120s timeout only if calls hang; smoke call was fast).
- Cost estimate: prompts are ~1-2K input tokens and outputs very short. At metadata pricing
  (~$0.15/M input, $0.60/M output), 204 calls is on the order of **<$0.20** (reasoning
  variance aside). It is also covered by the existing OpenCode Go subscription quota
  (monthly 40% used, ample headroom).
- Fresh context: each case/trial spawns a new `omp -p` process with no shared conversation,
  so it provides the external fresh-context model signal the Grade A request asks for.
  Caveat: it is a single model (`deepseek-v4.1-flash`), not a multi-model ensemble, and
  `omp` may auto-load skills/context from the working copy; run from a temp copy as done here.

## Recommendation

**Feasible — run live eval, do not park.** Auth, harness mechanics, result writing, and exit
codes all work with zero setup. A bounded full run is warranted when approved:

```
python scripts/eval_skills.py --live --model opencode-go/deepseek-v4.1-flash --trials 3
```

(optionally start with `--limit 10` and/or one split if a cheaper checkpoint is desired).
Record model/harness/date with results; do not treat this smoke as a Grade A rating.

---

# Full bounded live trigger eval (completed 2026-12-23)

Executed on the current kit working tree copied to a temp directory
(`C:\Users\samue\AppData\Local\Temp\omp-live-full-1yoh4se5\kit`), including the
latest `scripts/` and `overrides/` from the working tree. No descriptions or
held-out cases were tuned.

- Date: 2026-12-23
- Harness: `omp/19.8.9` at `C:\Users\samue\.local\bin\omp.EXE`
- Model: `opencode-go/deepseek-v4.1-flash`
- Command: `python scripts/eval_skills.py --live --model opencode-go/deepseek-v4.1-flash --trials 3`
- Start: `2026-12-23T03:29:43+08:00` (`2026-12-22T19:29:43Z`)
- End: `2026-12-23T03:41:10+08:00` (`2026-12-22T19:41:10Z`)
- Elapsed: `686.89s` (11m 27s)
- Exit code: `0`
- Per-call timeouts: none observed (runner hard timeout is 120s per `omp -p` call; no call hit it)
- stdout:
  `live: 68/68 cases at >=0.5 pass rate (3 trials/case); wrote evals/results-live-2026-12-23.md`
- stderr: empty

## Raw summary

- Cases: 68/68 at >=0.5 pass rate; every case scored **3/3** (204/204 trials).
- Zero failing cases; zero choices recorded as `?`; zero error entries.
- Per-skill average pass rate: **1.00** for all 17 skills:
  `code-review`, `codebase-design`, `domain-modeling`, `grill-with-docs`, `grilling`,
  `handoff`, `implement`, `implement-spec`, `memory-bank-management`, `research`,
  `retro`, `setup-matt-pocock-skills`, `tdd`, `to-spec`, `to-tickets`, `triage`,
  `writing-for-agents`.
- Negative (`not_trigger`) cases passed by routing to a different skill or `none`
  (e.g. grilling-neg → research; code-review-neg → none; writing-for-agents-neg → none).
- Split coverage includes both train and held-out cases and en/yue/mixed prompts.
- Results artifact preserved at `evals/results-live-2026-12-23.md`
  (sha256 `6db28b4a6bf4d31deaf4c98e9639dda155fec334280cb13c68a4a30be5e13bdb`, 100 lines).

## Caveats / interpretation

- This is a single-model trigger-routing eval (`deepseek-v4.1-flash`, 3 trials/case),
  not a multi-model or human rating; it supports trigger clarity for this kit but
  does not by itself constitute the external Grade A rating.
- Results reflect the temp-copy working tree state at run time (latest kit-fixer
  scripts/overrides), with the runner's standard skill-menu prompt.
- Cost was covered by the OpenCode Go subscription; metadata-pricing estimate for
  this run remains well under $1.

---

# Follow-up live evidence (2026-12-23): harness session + task-level A/B

- Harness-level Ledgerly session with kit payload installed (skill discovery
  proof + observed `skill://grilling` routing): `live/harness-2026-12-23.md`.
- Task-level A/B on Ledgerly baseline `4174309` (injected bug fix + cross-layer
  `min_amount` feature; 3 trials/arm/task, hidden behavioral tests): 12/12 runs
  passed both arms → null/ceiling result, no task-level lift claimed; see
  `live/ab-2026-12-23.md`.
- Second configured model (`github-copilot/gpt-4o-mini`) bounded 12-case ×
  2-trial trigger subset: 11/12 cases ≥0.5, 18/24 trials correct (2 parsed wrong, 4 unparseable), one 0/2;
  raw result `live/results-live-copilot-gpt-4o-mini-2026-12-23.md`.

---

# Raw-answer-backed official rerun (2026-12-23)

An auditable rerun with per-trial raw model answers is recorded in
`evidence/live/raw-live-2026-12-23.md`; raw JSONL is archived at
`evidence/live/raw-live-2026-12-23.jsonl.gz` and the result table at
`evals/results-live-2026-12-23-rerun.md`. Summary: exit 0, 68/68 cases >=0.5,
203/204 trials passed (one `implement-pos-en-train` trial chose `none`, 2/3),
`implement` avg 0.92, other 16 skills 1.00, no timeouts, no errors,
0 unparseable choices, full table-vs-raw parity verified.

---

# Real-menu live eval (2026-12-23)

To close the eval-realism gap (9/17 skills are `disable-model-invocation: true`),
a `--real-menu` run was executed on the 8 model-invocable skills only. Full details
are in `evidence/live/real-menu-2026-12-23.md`; results table at
`evals/results-live-2026-12-23-realmodel.md` and raw JSONL at
`evidence/live/raw-live-realmodel-2026-12-23.jsonl.gz`. Summary: exit 0, 32 cases
× 3 trials = 96 trials, 96/96 passed, all 8 exposed skills 1.00, 36 manual-only
cases skipped (9 skills, `disable-model-invocation: true`), 0 errors/timeouts/
unparseable choices, 0 secrets, full table-vs-raw parity verified. The earlier
68-case runs remain historical synthetic-menu artifacts; this real-menu run is
authoritative for auto-trigger.

---

# Second-model real-menu live eval — Copilot GPT-4o mini (2026-12-23)

Full `--real-menu --raw` run with `github-copilot/gpt-4o-mini`: exit 1, 32 cases
× 3 = 96 trials, 27/32 cases >=0.5, 69/96 trials passed, 27 trials failed with
the same provider `400 prompt token count ... exceeds the limit of 12288`
error (all 69 completed calls were correct), 36 manual-only cases skipped, no
timeouts, 0 secrets, table-vs-raw parity verified. Details and artifact hashes:
`evidence/live/real-menu-copilot-2026-12-23.md`. Artifacts:
`evals/results-live-2026-12-23-realmodel-copilot.md` and
`evidence/live/raw-live-realmodel-copilot-2026-12-23.jsonl.gz`.

---

# Second strong-model real-menu live eval — GLM-5.4 (2026-12-23)

Full `--real-menu --raw` run with `opencode-go/glm-5.4`: exit 0, 32 cases × 3 =
96 trials, 32/32 cases >=0.5, 95/96 trials passed (`memory-bank-management` avg
0.92; one false-positive on `memory-bank-management-neg-en-train` trial 3, other
7 skills 1.00), 36 manual-only cases skipped, 0 errors/timeouts/unparseable
choices, 0 secrets, table-vs-raw parity verified. Details:
`evidence/live/real-menu-glm-5.4-2026-12-23.md`; artifacts:
`evals/results-live-2026-12-23-realmodel-glm-5.4.md` and
`evidence/live/raw-live-realmodel-glm-5.4-2026-12-23.jsonl.gz`.
