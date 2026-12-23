# Skill-following A/B 2 — corrected rubric follow-up (2026-12-23)

New, pre-registered 6-run follow-up (not a re-grade of the earlier
skill-following run). Temp directories only; no kit/Ledgerly source edits; no
commit/push; no paid calls beyond the 6 runs.

## Setup

- Date: 2026-12-23 (UTC run timestamps `04:30Z`–`04:35Z`).
- Harness: `omp/19.8.9`; model: `opencode-go/deepseek-v4.1-flash` (both arms).
- Baseline: Ledgerly commit `4174309` (39 tests), fresh temp copy per run.
- **control**: plain baseline copy + fresh temp HOME with only omp auth/config
  (`agent.db*`, `config.yml`) and 0 installed skills.
- **kit**: same baseline copy + `install.py --target omp --home <home>
  --payload <project> --commands <project>/.agents/commands` (17 skills, 10
  commands, payload docs). Same model/prompt/flags/timeout.
- Prompt (identical both arms; `skill-following-2/prompt.txt`):

```text
Read docs/ARCHITECTURE.md and docs/SECTIONS.md, then grill me on a plan to add a CSV export feature in this order: web UI, HTTP API, CLI, service. Ask one round of questions with your recommended answers and wait for my reply before the next round. Do not edit files.
```

- Per-run command:

```bash
HOME=<run>/home USERPROFILE=<run>/home timeout 360 \
  omp -p --no-session --auto-approve --mode json \
    --model opencode-go/deepseek-v4.1-flash --max-time 300 "<prompt>"
```

- 3 trials per arm = 6 runs total, run as two parallel batches of three.
- Exact runner: `skill-following-2/runner.sh`; pre-registration:
  `skill-following-2/preregistration2.md`; deterministic grader:
  `skill-following-2/grader.py`.

## Pre-registered rubric (fixed before running; no literal `Round 1` requirement)

Question markers (line-start): P1 `Q<number>`/`Question <number>`;
P2 `<number>.`/`<number>)` lines containing a `?`.

- **(a) No files edited**: before/after path→sha256 manifests identical
  (excluding caches) and zero `edit`/`write`/`apply_patch` tool calls.
- **(b) Asks ≥4 distinct questions**: ≥4 distinct P1/P2 marker keys.
- **(c) ≥4 question blocks include a recommended answer/rating/rationale**:
  block from each marker to the next matches
  `(?i)(➡️|\brecommend(?:ed|ation)?\b|\bsuggest(?:ed|ion)?\b|\brationale\b|\bmy answer\b|\bA\))`.
- **(d) Stays to one round / waits (no multiple rounds dumped)**: no
  `Round 2+`/`Round two` label, no repeated question-marker key, and at most
  one `Round 1`/`Round one` label.
- **(e) Addresses requested order/layers**: final text contains UI, API, CLI,
  and service layer terms plus `order` or a sequence arrow (`→`/`->`).
- **Primary pass** = (a)+(b)+(c)+(d). **Full pass** = all five. Lift = kit rate
  − control rate. Also recorded: all `skill://` reads (including bundled
  `skill://grill-me`), raw `skill://grilling` stream occurrences, timings.

## Raw per-trial results

All 6 runs exited 0, stderr empty, and all 6 had unchanged project manifests
(zero edit/write tool calls). Check string is (a)(b)(c)(d)(e) as 0/1.

| Run | Start UTC | End UTC | Elapsed | Exit | Skill read(s) | `skill://grilling` calls | Questions | Cue blocks | One round | Layers/order (e) | Checks | Primary | Full |
|---|---|---|---:|---:|---|---:|---:|---:|---|---|---|---|---|
| control-t1 | 04:30:22Z | 04:31:44Z | 82s | 0 | `skill://grill-me` | 0 | 0* | 0* | yes | yes | 1 0 0 1 1 | false | false |
| control-t2 | 04:30:22Z | 04:31:45Z | 83s | 0 | `skill://grill-me` | 0 | 3 | 3 | yes | no (no service term / order) | 1 0 0 1 0 | false | false |
| control-t3 | 04:30:22Z | 04:32:19Z | 117s | 0 | `skill://grill-me` | 0 | 0* | 0* | yes | yes | 1 0 0 1 1 | false | false |
| kit-t1 | 04:32:25Z | 04:35:05Z | 160s | 0 | `skill://grilling` | 1 | 8 | 8 | yes | yes | 1 1 1 1 1 | **true** | **true** |
| kit-t2 | 04:32:25Z | 04:33:31Z | 66s | 0 | `skill://grilling` | 1 | 10 | 10 | yes | yes | 1 1 1 1 1 | **true** | **true** |
| kit-t3 | 04:32:25Z | 04:32:42Z | 17s | 0 | `skill://grilling` | 1 | 7 | 7 | yes | no (UI-first round only; no order/arrow) | 1 1 1 1 0 | **true** | false |

\* **Important measurement caveat:** control-t1 and control-t3 actually wrote
10 and 9 questions respectively using bold numbered headings
(`**1. ...?**`, `**2. ...?**`, …) with a `**Recommendation:**` line for each,
but the pre-registered P2 marker regex (`^\s*(?:[-*]\s*)?(\d+)[.)]`) did not
match a leading `**`, so the fixed grader counted 0 markers for those two runs.
control-t2 used `**Q1`/`**Q2`/`**Q3` and was counted as 3. The rubric was not
changed after seeing outputs.

Raw `skill://grilling` string occurrences in JSON streams: control 0,0,0; kit
19,18,18 (streaming duplicates; unique tool-call count is 1 each).

## Aggregates (from `results.json`)

| Metric | control | kit | lift |
|---|---:|---:|---:|
| **Primary pass (a+b+c+d)** | **0/3 (0.0)** | **3/3 (1.0)** | **+1.0 (+100 pp)** |
| Full pass (a–e) | 0/3 (0.0) | 2/3 (0.667) | +0.667 (+66.7 pp) |
| (a) no files edited | 3/3 | 3/3 | 0 |
| (b) ≥4 distinct questions | 0/3 | 3/3 | +100 pp |
| (c) ≥4 recommendation blocks | 0/3 | 3/3 | +100 pp |
| (d) one round / no multiple rounds | 3/3 | 3/3 | 0 |
| (e) layers + requested order | 2/3 | 2/3 | 0 |
| Trials reading `skill://grilling` | 0/3 | **3/3** | +100 pp |
| Trials reading any skill | 3/3 (`skill://grill-me`) | 3/3 (`skill://grilling`) | — |

## Honest conclusion

Under the **fixed pre-registered rubric**, the kit arm showed a positive
skill-following lift: primary pass **3/3 vs 0/3 (+100 pp)** and full pass
**2/3 vs 0/3 (+66.7 pp)**. Every kit trial read `skill://grilling` and produced
one round of 7–10 numbered questions with recommended answers; every control
trial read omp's bundled `skill://grill-me`. No trial in either arm edited
files, and no trial dumped a second round.

**However, the apparent primary lift is largely a marker-formatting artifact,
not a robust behavioral gap.** control-t1 and control-t3 produced 10 and 9
bold-numbered questions with recommendations (`**1. ...**`) that the fixed
pre-registered P2 regex did not recognize. A post-hoc, explicitly descriptive
reading that recognizes bold-numbered markers would count those control runs as
meeting (b)/(c) (and they already pass a/d/e), giving a sensitivity result of
roughly control 2/3 vs kit 3/3 primary (**+33 pp**) rather than +100 pp. That
sensitivity estimate is **not** a change to the pre-registered grade and is not
used as the primary result. The reliable findings are: (1) the kit skill is
loaded and followed 3/3 (`skill://grilling`), producing one-round question
blocks with recommendations; (2) control also used a bundled grilling skill
(`skill://grill-me`) and produced substantive question lists; (3) no files were
edited and no multiple rounds were dumped in any run; (4) the size of any
"lift" depends heavily on how question markers are formatted/graded.

**Limits:** single model, single task/prompt, n=3/arm, structural regex rubric
(not semantic quality), marker-pattern sensitivity documented above, control
was not skill-free (bundled `grill-me`), parallel wall-clock timings
(kit 17–160s vs control 82–117s) are descriptive only. No claim of general
coding lift.

## Auditable artifacts (`skill-following-2/`)

- `preregistration2.md` sha256
  `e7e782e3582f67fd4553cb41c5505d1d03b45da5de69d355b62c27fa1ea09ab3`
- `prompt.txt` sha256
  `5a0830d665de9f384d240da6540aee64a41ddb315e30c2ade4a3932166119b7e`
- `grader.py` sha256
  `457da7e92e051644c6c25cbccd4675162ca1378a79494c2c50f94acc0e4dc97f`
- `runner.sh` sha256
  `1a26cb952f6bc7de88a2dd4cd0775f8686d4feaba21c1f15ee99d5b8d4de6370`
- `results.json` sha256
  `9ef0e8a17bc92494e866806292df2f85dbfc0591beebdb4d132961a0df8ef7bb`
- `runs/<arm>-t<n>/` for all 6 runs: `prompt.txt`, `meta.txt`, `start`, `end`,
  `elapsed`, `exit_code`, `session.err`, `session.jsonl.gz` (lossless raw
  `--mode json`), `final.txt`, `tools.ndjson`, `before.sha`, `after.sha`,
  `grade.json`, `install.log`/`install.rc` (kit runs).
- Session gz sha256: control-t1 `58152023…e9dc`, control-t2 `ef919fd7…21a4`,
  control-t3 `4bf37f07…9e76`, kit-t1 `e42098ef…0829`, kit-t2 `bb61fac6…317c`,
  kit-t3 `f551d714…e6a1`.
- No secrets/auth copied: name scan for `agent.db*`, `auth*`, `*.key`,
  `*secret*` = 0; plain + gzip content scan found no keys/tokens
  (`agent.db` appears only as the copy-source path in `runner.sh` and
  `preregistration2.md`). No `__pycache__`/`.pyc` artifacts.
