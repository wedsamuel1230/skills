# Kit polish evidence — 2026-12-23

Scope at polish pass: kit repo only (`memory-bank/activeContext.md`, `HANDOVER.md`, `README.md`, `install.py`, `scripts/verify.py`); Ledgerly, rating score and git history untouched. R2/R3 follow-ups below updated current metrics, corrected second-model aggregate/zip architecture and added current-state stale-claim checks; raw rater reports untouched.

## Metrics at polish pass (historical snapshot)

This table records the state when the polish pass finished. Later closure and R2 fixes changed several files; **current actual metrics** are in the next table.

| File | Before | After | Change |
|---|---|---|---|
| `memory-bank/activeContext.md` | 34 lines / 7,079 B | 33 lines / 2,594 B | -1 line / -4,485 B (-63%) |
| `HANDOVER.md` | 166 lines / 9,173 B | 127 lines / 8,142 B | -39 lines (-23%) / -1,031 B (-11%) |
| `README.md` | 240 lines / 13,400 B | 242 lines / 13,926 B | +2 lines / +526 B (installer cwd notes) |
| `memory-bank/SESSION.md` | 231 lines / 30,120 B | unchanged | 11 entries at polish pass (<20 threshold; not archived) |
| `memory-bank/archive/sessions-2026.md` | absent | absent | not created (threshold rule) |
| `scripts/verify.py` | 3,625 lines | 3,675 lines / 136,097 B | +50 lines (mixed-claim detector, probes, installer UX checks) |
| `install.py` | 20,577 B | 21,803 B | +1,226 B (stderr notes, usage text) |

## Historical metrics at final HEAD F (2026-12-23; superseded)

| File | Actual at final HEAD F (historical) |
|---|---|
| `memory-bank/activeContext.md` | 35 lines / 3,930 B |
| `HANDOVER.md` | 127 lines / 9,324 B |
| `README.md` | 244 lines / 14,901 B |
| `memory-bank/SESSION.md` | 332 lines / 46,332 B; **16 entries** (<20 threshold; no archive) |
| `memory-bank/archive/sessions-2026.md` | absent (threshold not reached) |
| `scripts/verify.py` | 3,702 lines / 137,007 B (includes R2 eval-reference check) |
| `install.py` | 600 lines / 21,803 B |

## Historical metrics at round-3 integration commit H (pre-final-review, 2026-12-23)

| File | Current actual |
|---|---|
| `memory-bank/activeContext.md` | 32 lines / 4,103 B |
| `HANDOVER.md` | 127 lines / 9,613 B |
| `README.md` | 244 lines / 15,486 B |
| `memory-bank/SESSION.md` | 352 lines / 50,022 B; **17 entries** (<20 threshold; no archive) |
| `memory-bank/archive/sessions-2026.md` | absent (threshold not reached) |
| `scripts/verify.py` | 3,816 lines / 142,554 B (includes R2 eval-reference and R3 stale-current/snapshot checks) |
| `install.py` | 600 lines / 21,803 B |

## Final frozen-tree metrics (after final review append/R3 wording fixes, 2026-12-23)

| File | Final actual |
|---|---|
| `memory-bank/activeContext.md` | 32 lines / 4,025 B |
| `HANDOVER.md` | 127 lines / 9,733 B |
| `README.md` | 244 lines / 15,636 B |
| `README.payload.md` | 62 lines / 5,114 B |
| `memory-bank/SESSION.md` | 373 lines / 53,449 B; **18 entries** (<20 threshold; no archive) |
| `scripts/verify.py` | 3,878 lines / 146,750 B (adds R3 summary-only/pending-final-review checks and probes) |
| `install.py` | 600 lines / 21,803 B |

## Changes

- **activeContext:** rewritten as terse single current state (33 lines): repo context, 2026-12-22 closure, 2026-12-23 validation/evidence status, parked items and recovery instructions; historical SHA chain moved to plan/evidence references.
- **HANDOVER:** trimmed to 127 lines while keeping start-here, install, learning path, first exercise, checks, sync, honest rules, current state, parked items and where-next; kept `2026-12-22` date and valid references; no zip parked claim.
- **Live-claim heuristic:** `live_claim_problems()` now checks `MIXED_STALE_CLAIM_RE` before historical/recorded skip words, flagging mixed current-state claims such as `The live eval was recorded; it remains parked.` without flagging plural parked subjects (`task-level A/B ... remain parked`) in current docs. Added four mixed-claim negative probes (including historical-prefixed and plural-recorded phrasing).
- **Installer UX (semantics unchanged):** `install.py` prints a stderr note for `--target all` (warns project target writes `.agents/` under `$PWD`) and standalone `--target project` (cwd destination, 10 wrappers, 10 raw commands; payload omits wrappers); usage and `README.md` clarify the same. Added two behavioral checks in `verify.py --check installer`.
- **Accepted tradeoff (not rewritten):** repeated procedure wording across `RULES.md`, `PIPELINE.md` and both playbooks remains; `verify.py` checks pin several of those phrases, so the duplication is documented here rather than edited in this low-risk polish.

## Memory-bank archive rule check

`memory-bank-management` says archive only when `SESSION.md` has `>20` entries (`archive_sessions.py --threshold 20 --keep 10`). At polish pass the bank had 11 entries; final HEAD F had 16; after the final review-append entry it has **18 entries** (still below 20), so archiving is not compliant/required and `memory-bank/archive/sessions-2026.md` was not created. `SESSION.md` entries are append-only.

## Checks run at polish pass (historical)

- `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py` -> **314 passed, 0 failed** (exit 0).
- `PYTHONDONTWRITEBYTECODE=1 python scripts/verify_feature.py 2026-12-22-mega-improvement` -> **11/11 PASS** (exit 0).
- `PYTHONDONTWRITEBYTECODE=1 python scripts/eval_skills.py --static` -> **66/66 checks passed, 0 failed** (exit 0).
- `PYTHONDONTWRITEBYTECODE=1 python scripts/eval_skills.py --outcome` -> **7 passed, 0 failed, 0 pending** (exit 0).
- `PYTHONDONTWRITEBYTECODE=1 python scripts/sync-skills.py --check` -> **OK: 17 bundled skills, 2 sources, 17 description overrides, 0 pending pin(s)** (exit 0).
- `PYTHONDONTWRITEBYTECODE=1 python scripts/validate_memory_bank.py .` -> **valid, 0 failed** (exit 0; count included external evidence files present in tree).
- `bash -n` on `install.sh`, `scripts/*.sh`, `evals/*.sh` -> all OK (exit 0).
- `PYTHONPYCACHEPREFIX=<tmp> python -m py_compile install.py scripts/*.py` -> OK; temp caches removed; repo `__pycache__` cleaned.

## Historical checks run after closure/R2 edits (2026-12-23)

- `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py --check docs` -> **69 passed, 0 failed**; mutated temp state (copied second-model results file absent) -> **68 passed, 1 failed** on `README and evals/README referenced results files exist` with all three references listed; restored -> **69 passed, 0 failed**.
- `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py` -> **315 passed, 0 failed** (exit 0; includes feature gates F1-F11).
- `PYTHONDONTWRITEBYTECODE=1 python scripts/eval_skills.py --static` -> **66/66 checks passed, 0 failed**; `--outcome` -> **7 passed, 0 failed, 0 pending**.
- `PYTHONDONTWRITEBYTECODE=1 python scripts/sync-skills.py --check` -> **OK: 17 bundled skills, 2 sources, 17 description overrides, 0 pending pin(s); lockfile bodies and descriptions match** (exit 0).
- `PYTHONDONTWRITEBYTECODE=1 python scripts/validate_memory_bank.py .` -> **89 passed, 0 failed** (exit 0).
- `bash -n` on `install.sh`, `scripts/*.sh`, `evals/*.sh` -> all OK; `PYTHONPYCACHEPREFIX=<tmp> python -m py_compile` changed Python files -> OK; caches removed.

## Current checks run after round-3 edits (2026-12-23)

- `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py --check docs` -> **73 passed, 0 failed** (new stale-current, historical snapshot marker and negative/allowed probe checks); red before docs fixes: **70 passed, 3 failed** (stale current docs, unmarked snapshots, Bash probe).
- `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py` -> **319 passed, 0 failed** (exit 0; includes feature gates F1-F11).
- `PYTHONDONTWRITEBYTECODE=1 python scripts/verify_feature.py 2026-12-22-mega-improvement` -> **11 PASS** (exit 0).
- `PYTHONDONTWRITEBYTECODE=1 python scripts/eval_skills.py --static` -> **66/66 checks passed, 0 failed**; `--outcome` -> **7 passed, 0 failed, 0 pending**.
- `PYTHONDONTWRITEBYTECODE=1 python scripts/sync-skills.py --check` -> **OK: 17 bundled skills, 2 sources, 17 description overrides, 0 pending pin(s); lockfile bodies and descriptions match** (exit 0).
- `PYTHONDONTWRITEBYTECODE=1 python scripts/validate_memory_bank.py .` -> **94 passed, 0 failed** (exit 0).
- `bash -n` on `install.sh`, `scripts/*.sh`, `evals/*.sh` -> all OK; `PYTHONPYCACHEPREFIX=<tmp> python -m py_compile` changed Python files -> OK; caches removed.

## Remaining notes / issues

- `SESSION.md` is 373 lines / 53,449 B with 18 entries in the final frozen tree (<20), so archiving is not compliant/required by the skill threshold rule; rewriting entries would violate append-only continuity.
- Final round-3 state: current external fresh-context re-rating **86.5/100 (B)** at `4253dd7` recorded (historical 84.0/B at `f95dfe4`, 85/B at `25a8f63`); stale current-state docs/snapshots corrected and current-state stale-claim checks extended; A/B/harness raw artifacts preserved under `evidence/live/artifacts/` (194 files, manifest/sha256, secret scan clean; limits recorded); final review append committed in this frozen tree; final release archive built from this frozen commit tree with external sidecar `D:/Github/skills-2026-12-23.zip.sha256` (outside archive; no old archive hash/size claimed current; no in-repo checksum relied on). Next step is a new external fresh-context rating.
- Raw rater reports remain unedited: `evidence/rater/raw-report-2026-12-23.md` (sha256 `af6cedfbf09b08b1d4a4d17af7946969dbe3c5d602b9479f962907acbeb04718`, historical) and `evidence/rater/raw-report-2026-12-23-rerating.md` (sha256 `ec9f0974cb18e2f6ee06e99d8b4638268f2a3d4ee08cc1ce5b4936da952e9688`, current).
- No git commit or push performed in this remediation.
