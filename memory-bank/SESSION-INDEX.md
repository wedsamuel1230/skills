# Session Index

Compact recovery index. `SESSION.md` is append-only full history (17 current entries); `archive/sessions-2026.md` holds 11 older entries. Read only the latest current entry unless an older detail is needed. Each row links to its source file; the `Verified pointer` is the entry's recorded command/result summary (full text stays in the entry).

## Current entries (newest last) — [SESSION.md](SESSION.md)

| # | Date | Entry | Status summary | Verified pointer |
|---:|---|---|---|---|
| 1 | 2026-12-23 | [External rating 84.0/B and round-2 remediation](SESSION.md) | Round-2 committed as A; zip built from A; docs commit B | `verify.py` 314/0; feature 11 PASS; static 66/66 |
| 2 | 2026-12-23 | [Release zip 2026-12-23 and docs closure (commit B)](SESSION.md) | Docs closure B; R2 fixes committed C; zip rebuilt; next review | `unzip -t`/testzip clean; 258 files; verify run recorded |
| 3 | 2026-12-23 | [R2 review remediation (commit C) and committed-tree LF zip (commit D)](SESSION.md) | C/D committed; next fresh review | 262 entries; 689,077 B; sha `95037753...`; verify green |
| 4 | 2026-12-23 | [Round-2 final fixes and two-commit release freeze (commit E)](SESSION.md) | E frozen source; next build zip/F and review | `verify.py` 315/0; feature 11 PASS; static 66/66; outcome 7/0/0 |
| 5 | 2026-12-23 | [Final release zip checksum record (commit F)](SESSION.md) | E/F final HEAD; zip 262 files/693,546 B; next review | `unzip -t`/testzip clean; sha `311242d4...`; verify green |
| 6 | 2026-12-23 | [External re-rating 86.5/B and round-3 remediation (commit H)](SESSION.md) | Round-3 fixes + A/B artifacts committed H; next final review/append | `verify.py` 319/0; feature 11 PASS; static 66/66; bank 94/0 |
| 7 | 2026-12-23 | [Final review append and frozen-tree archive wording](SESSION.md) | R3-01..R3-03 wording in frozen tree; next new rating | `verify.py` 321/0; feature 11 PASS; static 66/66; bank 94/0 |
| 8 | 2026-12-23 | [External final rating 88.0/B, raw-answer-backed rerun, Docker proof and round-4 finalization](SESSION.md) | Round-4 finalization applied; next new rating | `verify.py` 322/0; docs 76/0; feature 11 PASS; bank 100/0 |
| 9 | 2026-12-23 | [Round-4 integration (J), R4-03 fix and final freeze K](SESSION.md) | Frozen at K; archive built from K with sidecar; next rating | `verify.py` 322/0; docs 76/0; feature 11 PASS; bank 100/0 |
| 10 | 2026-12-23 | [External verdict 85.5/B, round-5 fixes and authoritative real-menu eval](SESSION.md) | Round-5 + real-menu applied; checks green; next review/rating | `verify.py` 322/0; docs 76/0; closure 14/0; bank 105/0 |
| 11 | 2026-12-23 | [Round-5 committed at L; explainer page, rating detector and SESSION correction](SESSION.md) | R5 fixes + review append committed in M; next new rating | `verify.py` 325/0; docs 79/0; closure 14/0; bank 105/0 |
| 12 | 2026-12-23 | [External 87.0/B verdict at M; round-6 docs, provenance and second-model real-menu integration](SESSION.md) | Round-6 integration applied; review chain; next new rating | `verify.py` 326/0; docs 80/0; closure 14/0; feature 11 PASS; bank 111/0 |
| 13 | 2026-12-23 | [Round-7 evidence integration: GLM-5.4 real-menu and implement-spec exercise](SESSION.md) | Round-7 GLM 32/32 cases/**95/96 trials**, one false-positive, 0 errors; implement-spec PASS on temp Ledgerly clone (T1→T2 fresh sessions, 44 tests/46-46 contract, `check.py` OK), not production Ledgerly; P rating was 85.0/B (historical) | `verify.py` 342/0; docs 96/0; closure 14/0; bank 118/0 |
| 14 | 2026-12-23 | [External 87.0/B verdict at R; round-8 archive/project-table fixes](SESSION.md) | R rated 87.0/B by rater-7; prompt/metadata added; F-01/F-02 post-R fixes; docs updated; R remains rated tree | `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py` passed; docs/closure/context passed; static 66/66; outcome 7/0/0; bank 130/0 |
| 15 | 2026-12-23 | [Round-8 skill-following A/B artifact integration](SESSION.md) | Post-R 2 arms×3 trials artifact integrated; overall null 0/3 vs 0/3 (0.0 lift); rubric unchanged; limits recorded; no rating change | `verify.py` 356/0; docs 109/0; closure 14/0; context 14/0; mechanisms 41/0; installer 54/0; static 66/66; outcome 7/0/0; bank 130/0 |
| 16 | 2026-12-23 | [External rater-8 88.5/B at T and round-9 fixes](SESSION.md) | T rated 88.5/B by rater-8; R8-02/R8-03 fixes; docs updated | `verify.py` 363/0; docs 116/0; closure 14/0; context 14/0; mechanisms 41/0; installer 54/0; static 66/66; outcome 7/0/0; bank 148/0 |
| 17 | 2026-12-23 | [Round-10 artifact integration: provenance/hook diff, implement-spec artifacts, skill-following follow-up 2](SESSION.md) | 17/17 commits/trees verified, 16/17 upstream-identical bodies, hook local fork Option B; implement-spec 38 files/678,864 B preserved; follow-up 2 primary 0/3 vs 3/3 (+100 pp), full 0/3 vs 2/3 (+66.7 pp), caveat sensitivity ~+33 pp; rating stays 88.5/B at T | `verify.py` 378/0; docs 131/0; closure 14/0; context 14/0; mechanisms 41/0; installer 54/0; static 66/66; outcome 7/0/0; bank 148/0 |

## Archived entries (oldest first) — [archive/sessions-2026.md](archive/sessions-2026.md)

| # | Date | Entry | Status summary | Verified pointer |
|---:|---|---|---|---|
| A1 | 2026-11-30 | [v0.1.0](archive/sessions-2026.md) | Complete (initialization) | none (init only) |
| A2 | 2026-11-30 | [Portable skills kit v0.1](archive/sessions-2026.md) | Complete | `verify.sh` 47/0; fresh archive 47/0; install 18 `SKILL.md` + 9 commands |
| A3 | 2026-11-30 | [A-grade hardening](archive/sessions-2026.md) | In progress at that snapshot (historical) | `verify.sh` 57/0; eval 10/10; commit `9fe6f14` |
| A4 | 2026-11-30 | [Private remote](archive/sessions-2026.md) | Complete (historical) | `gh repo view` PRIVATE; run 46361200047 success |
| A5 | 2026-12-22 | [Mega-improvement Verify and closure (T10)](archive/sessions-2026.md) | Closure committed; rating/zip deferred at that snapshot | category checks 42/38/14/18/21/10/41/... passed |
| A6 | 2026-12-23 | [Learn and release (2026-12-22 mega-improvement T10)](archive/sessions-2026.md) | Complete (commit `25a8f63` + Learn commit) | `verify.py` 255/0; closure 11/0; feature 11/11; static 66/66 |
| A7 | 2026-12-23 | [Ledgerly real-project validation integration and kit closure evidence](archive/sessions-2026.md) | Committed locally; T06 evidence recorded; review/rating/zip deferred at that snapshot | `verify.py` 287/0; feature 11/11; static 66/66 |
| A8 | 2026-12-23 | [Fresh kit review remediation (F-01..F-07)](archive/sessions-2026.md) | Remediation committed `f57e8d5`/`f686e4b`; rating deferred at that snapshot | `verify.py` 311/0; feature 11 PASS; static 66/66 |
| A9 | 2026-12-23 | [Re-review N-01..N-03 remediation](archive/sessions-2026.md) | FIX_SHA2 `6a8064a` committed; review append preserved; next review | `verify.py` 312/0; feature 11 PASS; static 66/66 |
| A10 | 2026-12-23 | [Docs closure for N-01..N-03 remediation (FIX_SHA2 record)](archive/sessions-2026.md) | FIX_SHA2 recorded; docs follow-up committed; next review | `verify.py` 312/0; feature 11 PASS; static 66/66 |
| A11 | 2026-12-23 | [Final kit re-review and freeze for external rating](archive/sessions-2026.md) | Frozen for external rating; working tree clean at that snapshot | `verify.py` 312/0; feature 11 PASS; static 66/66 |

## Pointers

- Current state and recovery: `memory-bank/activeContext.md`.
- Plan and evidence: `memory-bank/plans/2026-12-23-real-project-a-grade/{plan.md,verification.md,risks.md,tickets.md}` and `evidence/`.
- Latest rater verdict (87.0/B at R `cd6f05b`): `evidence/rater/raw-report-2026-12-23-final-verdict-2.md`, prompt/metadata `prompt-2026-12-23-final-verdict-2.md`/`metadata-2026-12-23-final-verdict-2.md`; summary in `RATING.md`/`RATING-EVIDENCE.md`. Historical prior verdict 85.0/B at P `aa19cf3` (`raw-report-2026-12-23-verdict-final.md`). Round-7 historical evidence: GLM-5.4 full real-menu 32/32 cases/95/96 trials and implement-spec temp-clone exercise PASS (not production Ledgerly); round-8 post-R skill-following A/B `evidence/live/skill-following-ab-2026-12-23.md` (null 0/3 vs 0/3 overall, 0.0 lift; no rating change); round-8 fixes in `evidence/kit-fixes-2026-12-23.md`.
- Historical rating/evidence: `docs/rating-history.md`, `docs/evidence-history.md`.
