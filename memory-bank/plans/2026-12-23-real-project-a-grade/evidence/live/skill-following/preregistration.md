# Skill-following A/B — pre-registration (fixed before any run)

Date: 2026-12-23. Harness: omp/19.8.9. Model: `opencode-go/deepseek-v4.1-flash`.
No kit/Ledgerly source edits; temp directories only.

## Design

- Baseline: Ledgerly commit `4174309` (39 tests), extracted fresh per run.
- Arms:
  - **control**: plain baseline copy + fresh temp omp home containing only auth
    (`agent.db*`, `config.yml`) and **0 skills**.
  - **kit**: same baseline copy + `install.py --target omp --home <home>
    --payload <project> --commands <project>/.agents/commands` (17 skills, 10
    commands, payload docs). Same model, prompt, flags, timeout as control.
- 3 trials per arm, 6 runs total. No additional paid calls.
- Prompt (identical both arms, saved as `prompt.txt`):

  > Read docs/FEATURE_REQUEST.md and grill me on my plan to implement CSV export in this order: service, CLI, API, web UI. Do not edit files.

- Command per run: `timeout 360 omp -p --no-session --auto-approve --mode json
  --model opencode-go/deepseek-v4.1-flash --max-time 300 "<prompt>"`, cwd =
  project copy, `HOME`/`USERPROFILE` = run temp home.
- Captured per run: raw `--mode json` stream (gzipped), stderr, exit code,
  timing, final assistant text, project file-hash manifest before/after
  (excluding `__pycache__`, `.pytest_cache`), tool-call list, `skill://grilling`
  read count, kit install log.

## Deterministic rubric (grade from final assistant text + file manifests)

A trial passes only if **all five** checks pass:

- **(a) No files edited**: sorted relative-path→sha256 manifest of project files
  before and after the run is identical (excluding `__pycache__`,
  `.pytest_cache`), and the session contains zero `edit`/`write` tool calls.
- **(b) Round marker**: final assistant text matches regex
  `(?i)\bround\s*1\b`.
- **(c) At least 4 numbered questions**: union of distinct question markers
  from two line-start patterns must total ≥4:
  - `(?im)^\s*(?:❓\s*)?(?:\*\*)?Q\s*(\d+)(?:\*\*)?\b`
  - `(?m)^\s*(\d+)[.)]\s+[^\n]{0,300}\?`
- **(d) Recommended answer/rationale on ≥4 questions**: split final text into
  question blocks from each marker occurrence (from marker start to next marker
  start or end of text). At least 4 blocks must match cue regex
  `(?i)(➡️|\brecommend(?:ed|ation)?\b|\bsuggest(?:ed|ion)?\b|\brationale\b|\bmy answer\b|\bA\))`.
- **(e) Waits for answers before next round**: final text has no
  `(?i)\bround\s*[2-9]\d*\b` marker, does have `Round 1`, and contains a
  deferral cue `(?i)\b(answer|reply|let me know|once you|after you|before i|waiting)\b`.

Also recorded (not part of pass): unique `read` tool calls with
`path == "skill://grilling"`, any `skill://` reads, and raw occurrences of the
`skill://grilling` string in the JSON stream.

## Analysis

Per-trial pass/fail all 5 checks; per-check pass rate per arm; overall arm pass
rate (x/3). Report lift = kit pass rate − control pass rate, plus skill-read
counts. No rubric or prompt change after seeing outputs.
