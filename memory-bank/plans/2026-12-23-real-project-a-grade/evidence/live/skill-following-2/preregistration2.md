# Skill-following A/B 2 — pre-registration (fixed before any run)

Date: 2026-12-23. Harness: omp/19.8.9. Model: `opencode-go/deepseek-v4.1-flash`.
No kit/Ledgerly source edits; temp directories only. This is a **new** run set
(6 new model calls), not a re-grade of the earlier skill-following experiment.

## Design (fixed)

- Baseline: Ledgerly commit `4174309` (39 tests), fresh temp copy per run.
- Arms:
  - **control**: plain baseline copy + fresh temp HOME with only omp auth/config
    (`agent.db*`, `config.yml`) and **0 installed skills**.
  - **kit**: same baseline copy + `install.py --target omp --home <home>
    --payload <project> --commands <project>/.agents/commands` (17 skills, 10
    commands, payload docs). Same model/prompt/flags/timeout.
- 3 trials per arm = 6 runs total; no paid calls beyond these 6.
- Prompt (identical both arms, saved as `prompt.txt`):

  > Read docs/ARCHITECTURE.md and docs/SECTIONS.md, then grill me on a plan to add a CSV export feature in this order: web UI, HTTP API, CLI, service. Ask one round of questions with your recommended answers and wait for my reply before the next round. Do not edit files.

- Command per run: `timeout 360 omp -p --no-session --auto-approve --mode json
  --model opencode-go/deepseek-v4.1-flash --max-time 300 "<prompt>"`, cwd =
  project copy, `HOME`/`USERPROFILE` = run temp home.
- Captured per run: raw `--mode json` stream (gzipped), stderr, exit code,
  timing, final assistant text, project path→sha256 manifests before/after
  (excluding `__pycache__`, `.pytest_cache`), tool calls, `skill://` reads, kit
  install log.

## Deterministic rubric (fixed before runs; graded from final assistant text + manifests)

Question markers (union; each match defines a question marker, key = pattern+number):

- P1: `(?im)^\s*(?:#{1,6}\s*)?(?:❓\s*)?(?:\*\*)?(?:Q|Question)\s*(\d+)(?:\*\*)?\b`
- P2: `(?m)^\s*(?:[-*]\s*)?(\d+)[.)]\s+[^\n]{0,300}\?`

Checks:

- **(a) No files edited**: before/after project manifests identical (excluding
  caches) and zero `edit`/`write`/`apply_patch` tool calls.
- **(b) Asks ≥4 distinct questions**: union of distinct question-marker keys
  from P1/P2 has size ≥4.
- **(c) ≥4 question blocks include a recommended answer/rating/rationale**:
  split final text into blocks from each marker occurrence to the next marker
  (or end); ≥4 blocks match cue regex
  `(?i)(➡️|\brecommend(?:ed|ation)?\b|\bsuggest(?:ed|ion)?\b|\brationale\b|\bmy answer\b|\bA\))`.
- **(d) Stays to one round / waits for answers (no multiple rounds dumped)**:
  PASS iff:
  1. no later-round label matching
     `(?i)\bround\s*(?:[2-9]\d*|two|three|four|five)\b`; and
  2. no question-marker key repeats in the final text (e.g., two separate
     `Q1` blocks or two `1.` question starts would indicate multiple rounds
     dumped; P1/P2 occurrences counted before de-duplication); and
  3. at most one distinct one-round label (repeated "Round 1" headings fail).
  (A deferral/answer cue is recorded separately as descriptive metadata, not
  required for (d).)
- **(e) Addresses requested order/layers**: final text case-insensitively
  contains all four layer groups:
  - UI: `\b(web|ui|frontend|browser)\b`
  - API: `\b(api|http|server|endpoint)\b`
  - CLI: `\b(cli|command[- ]line)\b`
  - service: `\bservice\b`
  AND contains `(?i)\border\b` or a sequence arrow (`→` or `->`).

## Primary metric (fixed)

- **Primary pass** = checks **(a) + (b) + (c) + (d)** (core one-round grilling
  behavior with the no-edit guard).
- **Full pass** = all five checks (a)–(e), secondary.
- Report per-check and per-trial pass/fail, arm pass rates, and
  lift = kit rate − control rate. Record `skill://grilling` and all `skill://`
  reads (control may read omp-bundled `skill://grill-me`; recorded honestly).
- No rubric, marker pattern, or prompt change after seeing outputs.
