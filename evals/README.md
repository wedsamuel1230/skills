# Skill trigger and outcome evals

The eval suite has three layers: a deterministic static gate, deterministic kit-gate outcome checks, and an opt-in live trigger runner. Static and outcome modes use only the Python standard library, require no network and do not call a model.

## Files

- `cases.json` (schema v2): `routing_cases` cover all 10 pipeline commands; `trigger_cases` cover all 17 bundled skills with English positives, adjacent near-miss negatives, Cantonese/mixed-language prompts, explicit `expect: "trigger" | "not_trigger"` and `split: "train" | "held-out"`.
- `outcome_cases.json`: deterministic kit-gate cases run in temporary directories with `sys.executable`.
- `results-2026-12-22.md`: what was actually run on 2026-12-22; live runs were parked/unrun for that earlier revision.
- `results-live-2026-12-23.md`: recorded live trigger eval for 2026-12-23 (`opencode-go/deepseek-v4.1-flash`, `omp/19.8.9`, 3 trials/case, 68/68 cases, all 17 skills avg 1.00, single model). Kept as the historical aggregate-only artifact, preserved unedited; see `results-live-2026-12-23.NOTE.md` for the superseded/historical note (superseded for auto-trigger by `results-live-2026-12-23-rerun.md` and authoritative real-menu `results-live-2026-12-23-realmodel.md`).
- `results-live-2026-12-23-rerun.md`: raw-answer-backed official rerun (`--raw`); 68/68 cases ≥0.5, **203/204 trials** (`implement-pos-en-train` 2/3, third chose `none`; implement avg 0.92, other 16 skills 1.00; 204 raw JSONL records, 0 parse errors, 0 secrets; no cherry-pick); raw JSONL records are archived under `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/live/` (`raw-live-2026-12-23.jsonl.gz` sha256 `13c355b9...`, report `raw-live-2026-12-23.md`).
- `results-live-2026-12-23-realmodel.md`: real-menu live eval (`--real-menu --raw`), using only the 8 `SKILL.md` model-invocable skills (excluding 9 `disable-model-invocation: true` manual-only skills); 32 cases × 3 trials = 96 trials, 36 manual-only cases skipped; raw JSONL and report under `evidence/live/` (`raw-live-realmodel-2026-12-23.jsonl.gz`, `real-menu-2026-12-23.md`). This is the authoritative auto-trigger artifact; the 68-case synthetic-menu runs above remain historical.
- `results-live-copilot-gpt-4o-mini-2026-12-23.md`: second-model bounded subset (`github-copilot/gpt-4o-mini`, 12 cases × 2 trials = 24 calls; 11/12 cases ≥0.5, 18/24 correct, 2 parsed wrong, 4 unparseable, one 0/2; per-skill 0.50/0.88/0.88; limits recorded).
- `results-live-2026-12-23-realmodel-copilot.md`: second-model full real-menu live eval (`github-copilot/gpt-4o-mini`, 32 cases × 3 trials = 96 trials; 27/32 cases ≥0.5, 69/96 trials passed; 27 provider HTTP 400 prompt-token-limit failures at 12,288 cap, all 69 completed trials correct, 36 manual-only skipped; provider-limited lower bound; sha256 `8fc4fd06...`); raw JSONL gzip sha256 `30ca64b5...`, report under `evidence/live/real-menu-copilot-2026-12-23.md`.
- `results-live-2026-12-23-realmodel-glm-5.4.md`: second strong-model full real-menu live eval (`opencode-go/glm-5.4`, 32 cases × 3 trials = 96 trials; **32/32 cases ≥0.5, 95/96 trials**; 0 errors/parse/timeouts; 36 manual-only skipped; one false-positive negative `memory-bank-management-neg-en-train` trial 3 chose `memory-bank-management`, case 2/3, memory-bank-management avg 0.92, other 7 skills 1.00; sha256 `13d6405a...`), evidence copy same, raw gzip `evidence/live/raw-live-realmodel-glm-5.4-2026-12-23.jsonl.gz` sha256 `9ec91342...` (96 records/32 cases, 0 errors/`?`), report `evidence/live/real-menu-glm-5.4-2026-12-23.md`. Limits: still synthetic 8-skill menu/single prompt; two strong models now 32/32 cases.
- `eval-behaviour.sh`: compatibility wrapper for the old behaviour eval; delegates to `scripts/eval-skills.sh --live` (using `MODEL` or the default model). It exits 3 with a parked message when `omp` is absent and never silently skips.

## Commands

```bash
python scripts/eval_skills.py --static     # default when no mode is given
python scripts/eval_skills.py --outcome
python scripts/eval_skills.py --live --model <model> [--trials 3] [--limit N] [--raw PATH] [--real-menu]
./scripts/eval-skills.sh --static          # runtime-probing thin wrapper
./evals/eval-behaviour.sh                  # live compatibility wrapper
```

`scripts/eval-skills.sh` probes `python3`, `python`, `py -3`, then `uv run --no-project python`, verifying version >= 3.9 by execution before delegating. It returns the eval runner's exit code.

Exit codes for `eval_skills.py`:

- `0`: selected checks passed.
- `1`: one or more checks failed.
- `2`: `--outcome` dependencies are missing (reported `PENDING`, never faked as pass).
- `3`: `omp` is absent from `PATH` when running `--live`; no harness call is made.

## Static gate (`--static`)

Fails closed on any of these:

1. `overrides/descriptions.json` is missing, not a JSON object, or does not cover exactly the bundled skills (17).
2. A description is empty, over 1024 chars, lacks an explicit `Do not use for ...` boundary, lacks a Cantonese/mixed trigger phrase (`廣東話：...` or `Cantonese: ...`), or a manual-only skill (`disable-model-invocation: true`) loses its manual wording.
3. Total decoded description length exceeds 5,000 chars (current total: 4,543).
4. Any root `SKILL.md` `description:` line is not a double-quoted JSON scalar or differs from `overrides/descriptions.json`.
5. `cases.json` is not schema v2, routing cases do not cover all 10 commands, a referenced command/skill artifact is missing, a trigger is absent from its routing prompt, or case ids/prompts duplicate.
6. A trigger case has an invalid skill, `expect`, `kind`, `split`, or `language`; a positive does not expect `trigger`; a near-miss negative is labelled `trigger`; or a `yue`/`mixed` prompt has no CJK text.
7. Any of the 17 skills lacks an English positive, a near-miss negative, a Cantonese/mixed case, a `train` case, or a `held-out` case.
8. `yue` or `mixed` prompts are absent overall, or train/held-out ratio leaves the ~60/40 band (0.55-0.65) for trigger cases or overall.
9. `outcome_cases.json` is invalid, has fewer than three cases, unsupported fixtures, duplicate ids, or malformed expected fields.

The check runs per-skill contract and parity checks, so failures name the skill. It does not use git and does not re-hash skill bodies; upstream body hashes belong to the supply-chain lockfile/verify checks. In payload layout, generated project-local `verify-*` skills under `.agents/skills/` are excluded from bundled-skill count, description, parity and trigger coverage checks; repo layout remains strict and counts every root skill folder.

## Deterministic outcome gate (`--outcome`)

Each case is executed in a fresh `tempfile.TemporaryDirectory` by copying repo scripts/templates into the temp fixture repo (so repo-root resolution is sandboxed) and calling `sys.executable`. The seven cases in `outcome_cases.json` are:

- `verify-feature-pending-fails-closed`: `verify_feature.py` fails closed on `passes:false` (non-zero exit).
- `verify-feature-passing-list-check`: `verify_feature.py` accepts a list check with the `{python}` placeholder, executes it when `passes:true`, and exits zero.
- `verify-feature-missing-gate-fails-closed`: `verify_feature.py` fails closed on a missing `check` gate.
- `new-verification-skill-sections-and-evidence`: `new_verification_skill.py demo` generates `verify-demo/SKILL.md` with Launch, Doctor, Drive, Evidence and Cleanup sections and scripted vs human/hardware evidence wording.
- `new-verification-skill-missing-app`: `new_verification_skill.py` with no app name exits non-zero.
- `new-verification-skill-quoted-app`: an app name containing a double quote generates a valid double-quoted JSON/YAML description scalar containing the exact app name.
- `new-verification-skill-newline-app`: an app name containing a newline is rejected with a non-zero exit and no `SKILL.md` is created.

If a required script or template is absent, the case prints `PENDING <id>: missing dependency: ...` and the run exits 2. This keeps unfinished dependencies visible instead of reporting a false pass. No model, network, or paid call is used.

## Live trigger eval (`--live`)

Opt-in only. Requires `omp` on `PATH` and an explicit `--model <model>`. It runs every trigger case `--trials` times (default 3), shows the model all bundled skill names and their effective descriptions from `overrides/descriptions.json`, and asks for one skill name or `none`:

- positive case passes when the model chooses its target skill;
- near-miss negative passes when the model does not choose that target skill (it may choose an adjacent skill or `none`).

Any missing/unparseable choice (`?`) or non-zero harness exit is a failed trial for both positive and negative cases. It writes per-case choices, error counts and per-skill average pass rates to `evals/results-live-<YYYY-MM-DD>.md` and exits non-zero if any case's pass rate is below 0.5. This is an opt-in harness check, not part of CI.

Pass `--raw PATH` to also write one JSONL record per trial for independent audit: case id, skill, expect, split, lang, trial index, model, argv, exit code, raw stdout/stderr, parsed choice, parse/error status and pass/fail. Without `--raw`, results output and behavior are unchanged.

Pass `--real-menu` to evaluate the menu the real harness exposes: skills whose `SKILL.md` frontmatter has `disable-model-invocation: true` are excluded from the prompt and their trigger cases are skipped and listed with counts/reasons. It writes `evals/results-live-<YYYY-MM-DD>-realmodel.md`, keeps the normal output format/trial records (raw records add `menu_mode`/`menu_skills`), and without the flag the synthetic 17-skill behavior is unchanged.

The original recorded 2026-12-23 run (`results-live-2026-12-23.md`) passed 68/68 cases at 3/3 trials on pinned `opencode-go/deepseek-v4.1-flash` (`omp/19.8.9`); it is one model on a synthetic menu and is preserved as the historical aggregate-only artifact; see `results-live-2026-12-23.NOTE.md` (superseded for auto-trigger by the raw-backed rerun and authoritative real-menu evidence; no historical file edit). The official raw-answer-backed rerun (`results-live-2026-12-23-rerun.md`, `--raw`) recorded 68/68 cases ≥0.5 and **203/204 trials** — `implement-pos-en-train` 2/3 (third trial chose `none`), implement avg 0.92, other 16 skills 1.00; 204 raw JSONL records, 0 parse errors, 0 secrets; original untouched and no cherry-pick. Round-2 evidence adds a second-model subset (`results-live-copilot-gpt-4o-mini-2026-12-23.md`: 11/12 cases ≥0.5, 18/24 correct, 2 parsed wrong, 4 unparseable, one 0/2), a harness-level omp session observing `skill://grilling` loaded/followed (`evidence/live/harness-2026-12-23.md`; counts corrected to 286/294 parsed `<skills>` entries and 362/370 total rendered `- ` bullet lines in the full render minus 3 preamble rule bullets, not restricted to `<skills>`, total 365/373), and a task-level A/B (12 runs, 6/6 vs 6/6, **0.0 pp lift** ceiling; `evidence/live/ab-2026-12-23.md`). Post-87.0/B second-model full real-menu (`results-live-2026-12-23-realmodel-copilot.md`, `evidence/live/real-menu-copilot-2026-12-23.md`, raw gzip sha256 `30ca64b5...`): 32 cases ×3 = 96 trials, 27/32 cases ≥0.5, 69/96 trials passed, 27 provider HTTP 400 prompt-token-limit failures (12,288 cap), all 69 completed trials correct, 36 manual-only skipped — provider-limited lower bound. Provenance current (`evidence/provenance-2026-12-23.md`, `evidence/hook-upstream-diff-2026-12-23.md`): 17/17 commits/folder trees verified online (16 `mattpocock/skills` + private `wedsamuel1230/hook` via existing authenticated `gh`, no credentials recorded); 16/17 upstream-identical bodies; hook is an intentional local fork (6 shared content diffs, 17 CRLF/LF-only, local `LICENSE`/`agents/openai.yaml`, upstream 4 committed `.pyc`, both absent `templates.obsidian/`; `body_sha256` local snapshot; `sync-skills.py --check` offline/local-only; Option B in NOTICE/MANIFEST/README).

**Current recorded rating: 83.0/100 (B) at frozen commit AB `ca02cf9209097beda0d08ddb42d4dd7b6764f48a` (rater-11, 2026-12-23; raw report `evidence/rater/raw-report-2026-12-23-final-verdict-6.md`, 24,419 B sha256 `209049c5...`; prompt/metadata `prompt-2026-12-23-final-verdict-6.md`/`metadata-2026-12-23-final-verdict-6.md`; W12.5/I14.5/V17.5/S13.5/C7.0/Cont8.5/Docs7.0/Eval2.5; confidence 0.80; no P0); historical 87.5/B at Z `7e3bfa3` (rater-10 raw `final-verdict-5.md`, 33,258 B sha256 `43875817...`), 86.0/B at W `8b0644e4c36b2bbd1e4df3b60e2322a7278adbc4` (rater-9 raw `final-verdict-4.md`, 25,711 B sha256 `d1f5da11...`), prior 88.5/B at T, 87.0/B at R, 85.0/B at P, 87.0/B at M and earlier ratings are historical (`docs/rating-history.md`; AB is rated tree, next external fresh-context rating follows final frozen commit; no Grade A claim).** Post-rating round-7 real-menu and provenance evidence: `opencode-go/glm-5.4` full real-menu (`evals/results-live-2026-12-23-realmodel-glm-5.4.md` sha256 `13d6405a...`; raw gzip `9ec91342...`; report `evidence/live/real-menu-glm-5.4-2026-12-23.md`) recorded 32 cases ×3 = 96 trials, **32/32 cases ≥0.5, 95/96 trials**, 0 errors/parse/timeouts, 36 manual-only skipped; one false-positive negative (`memory-bank-management-neg-en-train` trial 3 chose `memory-bank-management`, case 2/3, skill avg 0.92, other 7 skills 1.00); two strong models now complete 32/32 cases (DeepSeek 96/96, GLM 95/96) but still synthetic 8-skill menu/single prompt. Provider-limited full real-menu `github-copilot/gpt-4o-mini` (`evals/results-live-2026-12-23-realmodel-copilot.md` sha256 `8fc4fd06...`; raw gzip `30ca64b5...`): 32×3=96 trials, 27/32 cases ≥0.5, 69/96 passed, 27 HTTP 400 token-limit failures, all completed correct. `implement-spec` temp-clone exercise PASS (`evidence/implement-spec-2026-12-23.md`: T1→T2 fresh sessions, 39 baseline→41→44 tests, 46/46 contract, `check.py` OK; not production Ledgerly; 37 artifacts + MANIFEST preserved at `evidence/implement-spec/` = 38 files/678,598 B, MANIFEST sha `9c2bee77...`). Provenance current (`evidence/provenance-2026-12-23.md`, `evidence/hook-upstream-diff-2026-12-23.md`): 17/17 commits/folder trees verified online (16 `mattpocock/skills` + private `wedsamuel1230/hook` via existing authenticated `gh`, no credentials recorded); 16/17 upstream-identical bodies; hook is an intentional local fork (6 shared content diffs, 17 CRLF/LF-only, local `LICENSE`/`agents/openai.yaml`, upstream 4 committed `.pyc`, both absent `templates.obsidian/`; `body_sha256` local snapshot; `sync-skills.py --check` offline/local-only; Option B in NOTICE/MANIFEST/README). Round-8/9 post-R/T fixes: archive metadata in current docs is generic with external sidecar authoritative; README distinguishes standalone `--target project` from `--payload`; rater-8 R8-02/R8-03 fixes (generic gate pointer, precise harness bullet wording) in `evidence/kit-fixes-2026-12-23.md`.
Rater-8 verdict at T: `evidence/rater/raw-report-2026-12-23-final-verdict-3.md` (20,059 B, sha256 `5ec4d6aa897a1908354d36c46a4088494f075d08a37344cec43b9ad315ffbdf1`); criteria W14.0/I14.0/V17.5/S13.5/C8.5/Cont9.0/Docs8.5/Eval3.5; R8-02/R8-03 fixes in `evidence/kit-fixes-2026-12-23.md`; no new rating from fixes.
## Skill-following A/B evidence (post-R, 2026-12-23; no rating change)

`memory-bank/plans/2026-12-23-real-project-a-grade/evidence/live/skill-following-ab-2026-12-23.md` (sha256 `962bc29ccdf465cf41984d4faf1c980fe2643c6910a55cdb50e3b64b441c3897`; 89 files/1.4 MB under `evidence/live/skill-following/`; prereg `6f228664...`, results `d129aaa4...`) records a bounded 2-arm×3-trial test on Ledgerly `4174309` with `omp/19.8.9`/DeepSeek: control 0-skill home vs kit payload/17 skills; all 6 exit 0, no edits. The pre-registered rubric (not changed) grades all five checks: overall **control 0/3 vs kit 0/3 (null, 0.0 lift)** because neither arm emitted literal `Round 1`; subchecks: ≥4 numbered questions/recommendation blocks kit 3/3 vs control 0/3, waits/no Round2 0/3 both, no edits 3/3 both; kit read `skill://grilling` 3/3, control read omp-bundled `skill://grill-me` 3/3 (control not skill-free). Limits: single model, one task, n=3, structural regex rubric, control has adjacent bundled skill; no general/capability lift claim.

## Skill-following follow-up 2 (2026-12-23; corrected pre-registered rubric; no rating change)

`memory-bank/plans/2026-12-23-real-project-a-grade/evidence/live/skill-following-ab-2-2026-12-23.md` (sha256 `91bc0fc0d73330c1eaeb352c8aa2c95ee6f6da3aa1a557dd2f697d21313d2307`; 89 files/1,122,448 B under `evidence/live/skill-following-2/`) records a new pre-registered 6-run follow-up on Ledgerly `4174309` (`omp/19.8.9`, DeepSeek, payload install vs zero-skill temp HOME; prompt fixed; all 6 exit 0/no edits/one round). Under the fixed pre-registered rubric (not changed after outputs): **primary pass (a+b+c+d) control 0/3 vs kit 3/3 (+100 pp)**; **full pass (a–e) control 0/3 vs kit 2/3 (+66.7 pp)**; kit read `skill://grilling` 3/3, control read bundled `skill://grill-me` 3/3 (control not skill-free). **Caveat:** control-t1/t3 wrote 10/9 questions using bold numbered headings not matched by the pre-registered marker regex; a post-hoc descriptive sensitivity recognizing bold-numbered markers puts control ~2/3 primary (~+33 pp), not a change to the pre-registered primary grade. Limits: single model/task, n=3, structural regex rubric, adjacent control skill; no general or task-outcome lift claim. The earlier first A/B remains historical/null under its own old rubric.

## Train/held-out rule

`trigger_cases` are split 41 train / 27 held-out (60/40); each skill has at least one train and one held-out case. Routing cases are 6 train / 4 held-out. **Held-out cases are for scoring only and must not be edited to fit descriptions**; tune wording only against train cases and validate against held-out prompts. Prompts vary phrasing, formality, and language (`en`, `yue`, `mixed`). Negative cases are near-misses in the same domain as overlapping skills (for example spec vs tickets, glossary/ADR vs interview, code review vs debugging, skill/AGENTS docs vs human API docs).

## Description overrides

`overrides/descriptions.json` is the source of truth for local descriptions. Each bundled root `SKILL.md` has only its `description:` frontmatter line replaced by the JSON double-quoted scalar of the override value; skill bodies remain upstream snapshots. Every description states what the skill does and when to use it, names an explicit `Do not use for ...` boundary, and includes a short Cantonese/mixed trigger phrase. Total length is kept under the 5,000-character budget.

## What is NOT proven

- **Live trigger evidence is bounded to synthetic menus/prompts.** Two strong models now complete the full real-menu protocol: `opencode-go/deepseek-v4.1-flash` 32/32 cases/96/96 trials and `opencode-go/glm-5.4` 32/32 cases/95/96 trials (one false-positive negative, 0 errors); 9 manual-only skills are excluded by `disable-model-invocation: true`; the gpt-4o-mini run is provider-limited (27/32 cases, 69/96). This remains a small synthetic single-prompt trigger menu, not task-outcome/S-level proof; task-level A/B showed 0.0 pp lift and 0 skill reads in kit runs; first skill-following A/B old rubric was null 0/3 vs 0/3; follow-up 2 pre-registered primary 0/3 vs 3/3 (+100 pp) and full 0/3 vs 2/3 (+66.7 pp), with control-t1/t3 bold-numbered-markers caveat reducing post-hoc descriptive sensitivity to ~+33 pp (not primary); live Codex/AntiGravity and remote CI remain parked.
- Static checks do not call a model, so they cannot prove that an agent will choose a skill or command. They are a schema/coverage/parity contract.
- **Codex omits skill descriptions by default** in the initial model-visible list (names and locations only; see the 2026-12-22 primary-sources research finding 7-8). Descriptions and Cantonese phrases do not guarantee Codex auto-trigger; explicit `$skill-name` invocation and self-describing skill names matter there.
- Cantonese/mixed-language rates were 1.00 in the single-model DeepSeek run; the gpt-4o-mini subset includes mixed/yue cases but is small; cross-harness and full multi-model rates remain unmeasured/parked.
- Outcome cases verify repo kit-gate behavior, not skill lift or model outcomes; they do not run `install.py`, CI, or network calls.
- Actual harness behavior on Codex, Claude Code, Antigravity and omp installations is not claimed beyond the recorded `omp/19.8.9` runs until tested on target machines/models.
- The `implement-spec` exercise PASS (`evidence/implement-spec-2026-12-23.md`) ran on a temp Ledgerly clone (T1→T2, fresh sessions, 44 tests/46-46 contract); it is not production Ledgerly, and tracker/PR/code-review-agent steps were skipped as recorded.
