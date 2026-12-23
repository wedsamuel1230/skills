# Second-model real-menu live trigger eval — GitHub Copilot GPT-4o mini (2026-12-23)

Full `--real-menu --raw` run with a second model (`github-copilot/gpt-4o-mini`)
against the 8-skill model-visible menu. Run from a temp copy of the current kit
working tree; no descriptions or held-out cases tuned, no retry/cherry-pick.

## Run metadata

- Date: 2026-12-23
- Harness: `omp/19.8.9` at `C:\Users\samue\.local\bin\omp.EXE`
- Model: `github-copilot/gpt-4o-mini` (GPT-4o mini; omp catalog shows 128K context / 4096 max-out)
- Trials per case: 3
- Command:
  `python scripts/eval_skills.py --live --real-menu --model github-copilot/gpt-4o-mini --trials 3 --raw <temp>/raw-live-realmodel-copilot-2026-12-23.jsonl`
  (temp working copy: `C:\Users\samue\AppData\Local\Temp\omp-live-realmodel-copilot-na_j2zvn\kit`)
- Start: `2026-12-23T09:31:29+08:00` (`2026-12-23T01:31:29Z`)
- End: `2026-12-23T09:36:17+08:00` (`2026-12-23T01:36:17Z`)
- Elapsed: `287.62s` (4m 48s)
- Exit code: **`1`** (5 cases below 0.5 pass rate)
- stdout:
  `live: 27/32 cases at >=0.5 pass rate (3 trials/case, 54 errors); wrote evals/results-live-2026-12-23-realmodel.md`
  `real-menu: 8 model-invocable skills; skipped 36 manual-only cases (9 skills: disable-model-invocation: true)`
  plus 5 `FAIL` case lines listed below.
- Runner stderr: empty (per-trial provider errors are captured in raw records)
- Timeouts: none (no 120s per-call timeout); 27 provider HTTP-400 failures.

## Menu and case counts

- Menu: same 8 model-invocable skills (`code-review`, `codebase-design`,
  `domain-modeling`, `grilling`, `memory-bank-management`, `research`, `tdd`,
  `writing-for-agents`); 9 manual-only skills excluded (`disable-model-invocation: true`).
- Evaluated: 32 cases (4 per exposed skill) × 3 trials = **96 trials**.
- Skipped manual-only: **36 cases** across 9 skills (same skipped table as the
  2026-12-23 DeepSeek real-menu run; included in the result file).

## Results as scored by the harness

- Cases at >=0.5: **27/32**; trials passed: **69/96**; trials failed: **27/96**.
- Parsed answers: 69/96 (all 69 correct: **69/69 completed trials passed**); unparseable `?`: 27/96.
- Errors recorded: 54 strings across 27 trials (each failed trial logged both
  `exit 1` and `unparseable/missing choice`).
- Per-skill averages: `code-review` 0.67, `codebase-design` 0.75,
  `domain-modeling` 0.75, `grilling` 0.83, `memory-bank-management` 0.67,
  `research` 0.83, `tdd` 0.67, `writing-for-agents` 0.58.
- Failing cases (<0.5):
  - `domain-modeling-yue-held`: 1/3 (`?, domain-modeling, ?`)
  - `tdd-pos-en-extra-train`: 1/3 (`?, ?, tdd`)
  - `memory-bank-management-pos-en-extra-held`: 0/3 (`?, ?, ?`)
  - `codebase-design-yue-held`: 1/3 (`?, ?, domain-modeling`)
  - `writing-for-agents-neg-en-train`: 0/3 (`?, ?, ?`)

### Failure cause (exact provider error)

All 27 failed trials exited 1 with empty stdout and stderr containing:

`400 prompt token count of <N> exceeds the limit of 12288 (type=model_max_prompt_tokens_exceeded)`

- Observed prompt token counts: 23,905–24,902; provider limit: 12,288.
- This is the GitHub Copilot GPT-4o-mini endpoint's prompt-token cap (stricter than
  the 128K context shown in the omp catalog), not a model answer or harness crash.
- The failure stderr also includes a local omp log path
  (`C:\Users\samue\.omp\logs\http-400-requests\...`); no credentials/tokens.
- Of the 69 trials that actually completed, all 69 produced a valid, expected
  answer; the 0.58–0.83 per-skill rates are driven entirely by the 27 API-400
  trials being scored as unparseable failures.

## Artifacts (kit repo)

| Artifact | Bytes | SHA-256 |
|---|---:|---|
| `evals/results-live-2026-12-23-realmodel-copilot.md` | 8665 | `8fc4fd06d2d9040ea598a367a6149b9016132a08e431ea297ee09b117475a9ff` |
| `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/live/results-live-2026-12-23-realmodel-copilot.md` | 8665 | `8fc4fd06d2d9040ea598a367a6149b9016132a08e431ea297ee09b117475a9ff` |
| `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/live/raw-live-realmodel-copilot-2026-12-23.jsonl.gz` | 6540 | `30ca64b5f0d1b7f82f76d65a8d47930f73236eb04c97f410dfa18ca1cf89eb12` |

- Uncompressed raw JSONL (temp only): 324,250 bytes,
  sha256 `d0ca420be8acfd545ce30255232cacdda8ca0e87699771af78e8652365bb2495`;
  gzip decompression byte-matches exactly (`DECOMPRESS_MATCH True`).

## Raw JSONL parse verification

- 96 records; 32 cases; exactly 3 trials per case (indices 1, 2, 3).
- All records: model `github-copilot/gpt-4o-mini`, `menu_mode: "real"`,
  `menu_skills` = 8 exposed skills.
- Exit codes: 0 × 69, 1 × 27; `passed:` true × 69, false × 27; `parse_ok:` true × 69,
  false × 27; `error: null` × 69, `exit 1; unparseable/missing choice` × 27;
  `choice: "?"` × 27.
- All 27 non-zero trials are the same 12288-token provider limit error; no other
  error category, no timeouts.
- Table-vs-raw parity: all 32 case pass rates and choice sequences match the
  result table (**0 mismatches**); 36 skipped manual-only rows present.
- Secret/token scan over raw JSONL: **0 hits**; successful stdout is one of the 8
  skill names or `none`; failure stderr is the provider error + local log path above.

## Limits and honest conclusion

- This is a **second-model, full 32-case real-menu run**, but the Copilot GPT-4o-mini
  endpoint rejected 27/96 calls (28%) at the 12,288-token prompt limit before any
  answer was produced. Under the harness's fail-closed rule those are failures, so
  the scored rates (27/32 cases, 69/96 trials) are a **provider-limited lower bound**,
  not a clean capability measurement.
- Among completed calls the model was 69/69 on expected answers, including
  train/held-out/yue/mixed cases; but the sample is incomplete and the five failing
  cases are failure-to-respond cases, not observed wrong skill choices.
- No retry/truncation/cherry-pick was performed. A fair GPT-4o-mini trigger comparison
  would require a shorter prompt/menu or a provider route without the 12K cap; that
  remains unmeasured.
- Together with the DeepSeek real-menu run (32/32 cases, 96/96 trials, exit 0),
  this establishes two-model **mechanics** for the real-menu path while honestly
  recording that the second model is capped by provider prompt limits on this task.
