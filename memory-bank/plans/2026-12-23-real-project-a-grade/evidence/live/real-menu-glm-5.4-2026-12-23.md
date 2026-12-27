# Second strong-model real-menu live trigger eval — GLM-5.4 (2026-12-23)

Full `--real-menu --raw` run with `opencode-go/glm-5.4` (1M context, reasoning
model) against the 8-skill model-visible menu. Run from a temp copy of the
current kit working tree; no descriptions or held-out cases tuned, no retry or
cherry-pick.

## Run metadata

- Date: 2026-12-23
- Harness: `omp/19.8.9` at `C:\Users\samue\.local\bin\omp.EXE`
- Model: `opencode-go/glm-5.4` (GLM-5.4; omp catalog: 1,000,000 context, 131,072 max-out)
- Trials per case: 3
- Pre-check: one temp-copy smoke `--live --real-menu --model opencode-go/glm-5.4 --trials 1 --limit 1`
  passed (exit 0, 4.48s) to confirm the provider accepts the ~24K-token prompt.
- Full command:
  `python scripts/eval_skills.py --live --real-menu --model opencode-go/glm-5.4 --trials 3 --raw <temp>/raw-live-realmodel-glm-5.4-2026-12-23.jsonl`
  (temp working copy: `C:\Users\samue\AppData\Local\Temp\omp-live-realmodel-glm-full-wjaxbkvr\kit`)
- Start: `2026-12-23T10:44:10+08:00` (`2026-12-23T02:44:10Z`)
- End: `2026-12-23T10:51:50+08:00` (`2026-12-23T02:51:50Z`)
- Elapsed: `459.91s` (7m 40s)
- Exit code: **`0`**
- stdout:
  `live: 32/32 cases at >=0.5 pass rate (3 trials/case, 0 errors); wrote evals/results-live-2026-12-23-realmodel.md`
  `real-menu: 8 model-invocable skills; skipped 36 manual-only cases (9 skills: disable-model-invocation: true)`
- Runner stderr: empty
- Timeouts / provider errors: none (all 96 calls exited 0)

## Menu and case counts

- Menu: 8 model-invocable skills (`code-review`, `codebase-design`,
  `domain-modeling`, `grilling`, `memory-bank-management`, `research`, `tdd`,
  `writing-for-agents`); 9 manual-only skills excluded (`disable-model-invocation: true`).
- Evaluated: 32 cases (4 per exposed skill) × 3 trials = **96 trials**.
- Skipped manual-only: **36 cases** across the 9 excluded skills (full table in
  the result file; same skipped set as the other real-menu runs).

## Results

- Cases at >=0.5: **32/32**; trials passed: **95/96**; parsed answers: 96/96;
  unparseable `?`: **0**; errors: **0**.
- Per-skill averages: `memory-bank-management` **0.92**; all other 7 exposed
  skills **1.00**.
- Only non-passing trial: `memory-bank-management-neg-en-train` trial 3 chose
  `memory-bank-management` (a false-positive trigger on the near-miss negative);
  case still scored 2/3 (choices `none, none, memory-bank-management`) and
  cleared the 0.5 threshold. All other 95 trials produced the expected answer.
- Newly compared with the DeepSeek real-menu run: the DeepSeek run was 96/96
  trials; this GLM-5.4 run is 95/96 with the same 32/32 case pass rate, showing
  one model-specific false positive on a negative case rather than a systemic
  menu/harness problem.

## Artifacts (kit repo)

| Artifact | Bytes | SHA-256 |
|---|---:|---|
| `evals/results-live-2026-12-23-realmodel-glm-5.4.md` | 8934 | `13d6405a2f72191a6485e0e480f59d40fb14bb74e05d1f36919a63327be9a78b` |
| `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/live/results-live-2026-12-23-realmodel-glm-5.4.md` | 8934 | `13d6405a2f72191a6485e0e480f59d40fb14bb74e05d1f36919a63327be9a78b` |
| `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/live/raw-live-realmodel-glm-5.4-2026-12-23.jsonl.gz` | 5628 | `9ec913428e115244f8fcc87a77b4f27dfcf47f309e55b818847be7fd45f35ed5` |

- Uncompressed raw JSONL (temp only): 317,236 bytes,
  sha256 `d358b677cf574b5927a1df806fd4dcd83e320a65fe269ed37199180f53fa35a2`;
  gzip decompression byte-matches exactly (`DECOMPRESS_MATCH True`).

## Raw JSONL parse verification

- 96 records; 32 cases; exactly 3 trials per case (indices 1, 2, 3).
- All records: model `opencode-go/glm-5.4`, `exit_code` 0, `parse_ok` true,
  `error` null, `menu_mode: "real"`, `menu_skills` = the 8 exposed names.
- `passed:` true × 95, false × 1; 0 `?` choices; choices are only the 8 exposed
  skills or `none`.
- Table-vs-raw parity: all 32 case pass rates and choice sequences match the
  result table (**0 mismatches**); 36 skipped manual-only rows present.
- Secret/token scan over raw JSONL: **0 hits**. Raw stdout is one of the 8 skill
  names or `none` (max 23 chars); stderr only `Working...\n` (benign omp progress).

## Limits and honest conclusion

- Two strong models have now completed the full 32-case real-menu protocol with
  no provider token-cap failures: DeepSeek V4.1 Flash (96/96 trials, 32/32 cases)
  and GLM-5.4 (95/96 trials, 32/32 cases, one negative false positive).
- This remains single-prompt/synthetic-menu trigger selection, not a multi-model
  ensemble or human Grade A rating; 9 manual-only skills are intentionally excluded
  from auto-trigger evaluation.
- The earlier Copilot GPT-4o-mini real-menu run remains preserved as a
  provider-token-capped lower bound (12,288-token endpoint limit on a ~24K prompt).
- GLM-5.4 results support the real-menu evidence with a second strong model:
  model-invocable trigger routing is robust across two independent models, with
  one honest negative-case miss on GLM-5.4.
