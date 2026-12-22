# Risks (RAID-lite)

**Feature:** 2026-12-22 mega-improvement
**Date:** 2026-12-22

## Assumptions

- Wed's 2026-12-22 full-pipeline instruction is the approval basis; live-harness questions stay parked.
- Upstream repos (Matt `6634aff`, hook if reachable) remain available for pinning.
- Python >=3.9 is present or installable on target machines.

## Risks

| ID | Risk | Likelihood | Impact | Mitigation | Detection | Owner | Status |
|---|---|---|---|---|---|---|---|
| R1 | CRLF working tree breaks `.sh`/wrappers on Windows; PS policy blocks `install.ps1` | High | High | `.gitattributes` LF + explicit `.ps1`; wrappers probe runtimes; docs show `Unblock-File`/one-shot bypass | Windows CI smoke + clean browser-download test | Wed | open |
| R2 | Private `wedsamuel1230/hook` unreachable for SHA pin | Medium | Medium | Pin if reachable; else record reason + current hash in `sources.lock.json` and skip sync | `sync-skills.py --check` + lockfile review | Wed | open |
| R3 | Live eval budget unavailable; trigger/outcome evidence incomplete | High | Medium | Static + deterministic outcome gates run free; live 3-trial runner opt-in; mark parked | Results file + verify | Wed | open |
| R4 | Harness path drift (Codex/AntiGravity) | Medium | Medium | Canonical targets + legacy documented; single target table | Docs/installer checks; live tests later | Wed | open |
| R5 | Description overrides drift from sync or exceed 5,000-char budget | Medium | Medium | `overrides/descriptions.json` source of truth; `--check` parity + budget in `eval_skills.py --static` | Static eval + sync `--check` | Wed | open |
| R6 | Historical 2026-11-30 features/checks reference 18 skills or `uv` | High | Medium | Keep old feature folder intact; new plan uses 17-skill/stdlib checks; verify handles legacy safely | `verify_feature.py` on new feature + kit checks | Wed | open |
| R7 | Parallel workers edit overlapping docs/files | Medium | Medium | File-disjoint ticket scopes; docs final sync in T09/Verify | Git status/diff review | Wed | open |
| R8 | Symlink in upstream copied as dangling link | Low | Medium | `sync-skills.py` `symlinks=False` or explicit fail/report | Sync tests + `--check` | Wed | open |
| R9 | `--force` deletes outside expected roots | Low | High | Guard deletion to known skill roots; temp `--home` tests | Installer tests | Wed | open |

## Issues

- None blocking Plan. Windows host currently has no `py` launcher; installer must still fail with actionable guidance.

## Dependencies

- T02 depends on T01; T03 on T01+T02; T04/T05/T06/T08/T09 on T07; T10 on T01-T09.
- CI requires remote push by Wed (not done by workers); local verification precedes push.
