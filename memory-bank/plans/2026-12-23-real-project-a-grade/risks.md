# Risks (RAID-lite)

**Feature:** 2026-12-23-real-project-a-grade
**Date:** 2026-12-23

| ID | Risk | Likelihood | Impact | Mitigation / status |
|---|---|---|---|---|
| R1 | Fabricated evidence or false rating claim | Low | High | Raw reports/JSONL/artifacts preserved unedited; independent external ratings with audit trail; current 83.0/B at AB `ca02cf9`; historical ratings labelled; no Grade A claim |
| R2 | Ledgerly/kit work cross-contaminates | Low | Medium | Kit work only in `D:/Github/skills`; Ledgerly read-only at `49c3cc0`, clean; pack 28/28 normalized-content parity (24/28 raw-byte; 4 EOL-only) |
| R3 | Paid/live eval misuse or unapproved push | Low | High | Live runner opt-in; recorded artifacts only; no push; remote CI parked pending Wed confirmation |
| R4 | Codex/AntiGravity live invocation unavailable | High | Medium | Codex temp-home skill load unobserved; AntiGravity absent; parked not claimed verified |
| R5 | External rater anchoring | Medium | High | Isolation rules; raw reports preserved; rater-9/rater-10/rater-11 prior-value exposure disclosed; independent table written before prior ratings; raw reports unedited in tree/evidence |
| R6 | External rating below A / new defect | Medium | High | Current 83.0/B at AB (rater-11, confidence 0.80, no P0); F1–F10 tracked; convergence gate current; next external rating after final frozen commit before A claim |
| R7 | Eval realism ceiling | Medium | Medium | Real-menu 8 skills/32 cases: DeepSeek 32/32/96 trials; GLM-5.4 32/32, **95/96 trials**, one false-positive, 0 errors; copilot provider-limited 27/32/69/96 (27 token-limit failures); 9 manual-only skills excluded (`disable-model-invocation: true`); still synthetic menu/single prompt; task A/B 0.0 pp lift; no clean capability claim |
| R8 | Skill-following evidence overclaim | Medium | Medium | #1 `evidence/live/skill-following-ab-2026-12-23.md`: overall null 0/3 vs 0/3 (0.0 lift; rubric not changed; single model/n=3/structural regex; kit `skill://grilling` vs bundled control `skill://grill-me`); #2 `skill-following-ab-2-2026-12-23.md`: primary 0/3 vs 3/3, full 0/3 vs 2/3, **caveat** bold-numbered markers sensitivity ~+33 pp; no general/task-outcome claim |
| R9 | Harness count mislabel | Low | Low | Precise wording: 286/294 parsed `<skills>`; 362/370 total rendered `- ` bullet lines in full render minus 3 preamble rule bullets (total 365/373; not restricted to `<skills>`); verified from render gz |
| R10 | Date ambiguity snapshot vs release | Low | Low | README/HANDOVER/MANIFEST/NOTICE: upstream snapshot 2026-12-22; release/validation 2026-12-23 |
| R11 | Archive/current commit ambiguity | Medium | Medium | Exact archive metadata only in external sidecar `D:/Github/skills-2026-12-23.zip.sha256`; current docs stay generic; old archives historical/superseded in `docs/rating-history.md` |
| R12 | Stale docs/rating/provenance drift | Medium | Medium | Current AB/83.0 and 17/17 commits/trees, 16/17 upstream-identical bodies, hook intentional local fork; historical 87.5/Z, 86/W; SESSION-INDEX/e2e stale claims fixed; techContext/docs-trim/archive source refreshed; checks/probes updated; no concrete archive numbers current |
| R13 | Release zip omits artifacts or leaks caches/secrets | Medium | Medium | Final archive verified against AB with external sidecar; rebuild from next frozen tree with exclusions/sidecar; no in-repo checksum authoritative |
| R14 | Review-chain process gap | Medium | Medium | Review chain/appends in `evidence/kit-review-fresh.md`; AB rated 83.0/B by rater-11; historical Z 87.5/B by rater-10 and W 86.0/B by rater-9; F1–F10 tracked; convergence `convergence.md` required; next rating after final frozen commit |
| R15 | Provenance overclaim | Medium | Low | 17/17 commits/folder trees verified online (16 Matt + private hook via authenticated `gh`); only 16/17 upstream-identical bodies; `memory-bank-management` intentional local fork documented Option B; `body_sha256` local snapshot; `sync-skills.py --check` offline/local-only; no full independent body claim |
| R16 | Context economy / doc regrowth | Medium | Medium | F4-05: activeContext/README/HANDOVER/RATING/RATING-EVIDENCE re-trimmed to targets with history in `docs/`; plan/verification/SESSION/page remain dense; no fresh-context re-measurement |
| R17 | Upstream `memory-bank-management` divergence | Low | Medium | Upstream body references `uv run scripts/...` and missing `templates.obsidian/`; local fork fixes; kit never auto-runs skill scripts and own scripts are stdlib-only; documented NOTICE/README/hook-upstream-diff |
| R18 | Installer first-write pollution (F4-01) | Medium | Medium | Fixed post-W: explicit `--dest`/`--commands`/`--payload` paths resolving to filesystem roots or both configured and actual OS home directories (`HOME`/`USERPROFILE`/`Path.home`) refused before writing; legitimate subdirectories under home allowed; docs/checks updated |
| R19 | Sensor monolith (F4-04) | Medium | Medium | `scripts/verify.py` remains 148,861 B / 4,039 lines after the partial split (`verify_core.py`, `verify_docs.py`, `verify_real_project.py`, `check_docs_claims.py`, `context_budget.py`); lexical/regex checks and hard-coded artifact constants remain; further responsibility extraction and a file-length gate remain open |
| R20 | implement-spec temp-only exercise | Low | Low | `evidence/implement-spec-2026-12-23.md` PASS on temp Ledgerly clone, **not production**; T1→T2 fresh sessions, 44 tests, 46-46 contract, `check.py` OK; 37 artifacts + MANIFEST = 38 files/678,598 B preserved; tracker/PR/code-review skipped |

## Parked / dependencies

- Remote CI/push and macOS runtime parked pending Wed confirmation/macOS host.
- Codex/AntiGravity runtime, human manual Ledgerly UI/spreadsheet checks parked.
- Next external fresh-context rating after final frozen commit + archive/sidecar; parked items unchanged; historical 87.5/B at Z and 86.0/B at W retained.
