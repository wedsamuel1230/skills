# Kit polish evidence — 2026-12-23

Scope: kit repo only (`memory-bank/activeContext.md`, `HANDOVER.md`, `README.md`, `install.py`, `scripts/verify.py`); Ledgerly, `evidence/live/*`, rating score and git history untouched.

## Before / after metrics

| File | Before | After | Change |
|---|---|---|---|
| `memory-bank/activeContext.md` | 34 lines / 7,079 B | 33 lines / 2,594 B | -1 line / -4,485 B (-63%) |
| `HANDOVER.md` | 166 lines / 9,173 B | 127 lines / 8,142 B | -39 lines (-23%) / -1,031 B (-11%) |
| `README.md` | 240 lines / 13,400 B | 242 lines / 13,926 B | +2 lines / +526 B (installer cwd notes) |
| `memory-bank/SESSION.md` | 231 lines / 30,120 B | unchanged | 11 entries (<20 threshold; not archived) |
| `memory-bank/archive/sessions-2026.md` | absent | absent | not created (threshold rule) |
| `scripts/verify.py` | 3,625 lines | 3,675 lines / 136,097 B | +50 lines (mixed-claim detector, probes, installer UX checks) |
| `install.py` | 20,577 B | 21,803 B | +1,226 B (stderr notes, usage text) |

## Changes

- **activeContext:** rewritten as terse single current state (33 lines): repo context, 2026-12-22 closure, 2026-12-23 validation/evidence status, parked items and recovery instructions; historical SHA chain moved to plan/evidence references.
- **HANDOVER:** trimmed to 127 lines while keeping start-here, install, learning path, first exercise, checks, sync, honest rules, current state, parked items and where-next; kept `2026-12-22` date and valid references; no zip parked claim.
- **Live-claim heuristic:** `live_claim_problems()` now checks `MIXED_STALE_CLAIM_RE` before historical/recorded skip words, flagging mixed current-state claims such as `The live eval was recorded; it remains parked.` without flagging plural parked subjects (`task-level A/B ... remain parked`) in current docs. Added four mixed-claim negative probes (including historical-prefixed and plural-recorded phrasing).
- **Installer UX (semantics unchanged):** `install.py` prints a stderr note for `--target all` (warns project target writes `.agents/` under `$PWD`) and standalone `--target project` (cwd destination, 10 wrappers, 10 raw commands; payload omits wrappers); usage and `README.md` clarify the same. Added two behavioral checks in `verify.py --check installer`.
- **Accepted tradeoff (not rewritten):** repeated procedure wording across `RULES.md`, `PIPELINE.md` and both playbooks remains; `verify.py` checks pin several of those phrases, so the duplication is documented here rather than edited in this low-risk polish.

## Memory-bank archive rule check

`memory-bank-management` says archive only when `SESSION.md` has `>20` entries (`archive_sessions.py --threshold 20 --keep 10`). Current bank has **11 entries**, so archiving is not compliant/required and `memory-bank/archive/sessions-2026.md` was not created. `SESSION.md` was left append-only and untouched.

## Checks run (after final edit)

- `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py` -> **314 passed, 0 failed** (exit 0).
- `PYTHONDONTWRITEBYTECODE=1 python scripts/verify_feature.py 2026-12-22-mega-improvement` -> **11/11 PASS** (exit 0).
- `PYTHONDONTWRITEBYTECODE=1 python scripts/eval_skills.py --static` -> **66/66 checks passed, 0 failed** (exit 0).
- `PYTHONDONTWRITEBYTECODE=1 python scripts/eval_skills.py --outcome` -> **7 passed, 0 failed, 0 pending** (exit 0).
- `PYTHONDONTWRITEBYTECODE=1 python scripts/sync-skills.py --check` -> **OK: 17 bundled skills, 2 sources, 17 description overrides, 0 pending pin(s)** (exit 0).
- `PYTHONDONTWRITEBYTECODE=1 python scripts/validate_memory_bank.py .` -> **valid, 0 failed** (exit 0; count included external evidence files present in tree).
- `bash -n` on `install.sh`, `scripts/*.sh`, `evals/*.sh` -> all OK (exit 0).
- `PYTHONPYCACHEPREFIX=<tmp> python -m py_compile install.py scripts/*.py` -> OK; temp caches removed; repo `__pycache__` cleaned.

## Remaining notes / issues

- `SESSION.md` remains large (231 lines); archiving is disallowed at 11 entries by the skill threshold rule, and rewriting entries would violate append-only continuity.
- Plan artifacts (`verification.md`, `risks.md`, `tickets.md`) still phrase the external rating/zip as deferred/pending; left untouched because this polish does not update the recorded rating score or rating artifacts.
- External raw rater report (`evidence/rater/raw-report-2026-12-23.md`) and `evidence/bash32-2026-12-23.md` are untracked files from other work; not modified here.
- No git commit or push performed.
