# Risks (RAID-lite)

**Feature:** 2026-12-23-real-project-a-grade
**Date:** 2026-12-23

| ID | Risk | Likelihood | Impact | Mitigation / status |
|---|---|---|---|---|
| R1 | Fabricated evidence or false rating claim | Low | High | Raw reports/JSONL preserved; independent external ratings with audit trail; current 87.0/B at M; historical ratings labelled; no Grade A claim |
| R2 | Ledgerly/kit work cross-contaminates | Low | Medium | Kit work only in `D:/Github/skills`; Ledgerly read-only at `49c3cc0`, clean; pack parity verified |
| R3 | Paid/live eval misuse or unapproved push | Low | High | Live runner opt-in; recorded artifacts only; no push; remote CI parked pending Wed confirmation |
| R4 | AntiGravity/Codex live invocation unavailable | High | Medium | Codex 0.130.0 temp-home skill load unobserved (`exec` 403); AntiGravity absent; parked not claimed verified |
| R5 | External rater anchored by prior scores | Medium | High | Isolation rules and raw reports preserved; rater 5 incidental exposure disclosed; independent table written first |
| R6 | External rating below A / new defect | Medium | High | Current 87.0/B at M, no P0; review chain recorded in `evidence/kit-review-fresh.md`; final release archive from this final frozen tree + new external rating before A claim |
| R7 | Real-menu realism gap / manual-only skills | Medium | Medium | Authoritative real-menu run 8 model-invocable skills 32/32 cases, 96/96 trials; 9 manual-only skills command-driven by `disable-model-invocation: true`, 36 manual-only cases skipped; earlier synthetic 68-case runs historical; second-model subset small with 4 unparseable and one 0/2; A/B null lift 0.0 pp |
| R8 | Stale docs/rating drift | Medium | Medium | Stale-claim detector + probes updated for current 87/B; F-07/F-08 wording clarified; checks/test fixtures; current docs point to 87/B at M and historical prior ratings |
| R9 | Harness count mislabel | Low | Low | F-07 fixed: 286/294 parsed `<skills>` entries; 362/370 listing-section `- ` bullet lines excluding 3 preamble rule bullets (total 365/373); verified from render gz artifacts |
| R10 | Date ambiguity snapshot vs release | Low | Low | F-08 fixed in README/HANDOVER/MANIFEST/NOTICE: upstream snapshot 2026-12-22, release/validation 2026-12-23 |
| R11 | Final archive/current commit ambiguity | Medium | Medium | M archive (`ee79d925...`, 3,343,790 bytes, 475 entries/files, 19 `SKILL.md`) historical/superseded; current docs name this final post-round-6 frozen commit tree + external sidecar `D:/Github/skills-2026-12-23.zip.sha256`; no old numbers current |
| R12 | Docs/evidence drift after runs | Medium | Medium | Current-state docs aligned to 87/B at M, harness/date wording, Ledgerly `49c3cc0`, SESSION 12 current (<20) + 11 older archived; docs/closure checks green |
| R13 | Release zip omits artifacts or leaks caches/secrets | Medium | Medium | M archive parity/sha uploaded in sidecar/historical evidence; final release archive built from this final post-round-6 frozen commit tree with exclusions/sidecar; no in-repo checksum authoritative |
| R14 | Review-chain process gap | Medium | Medium | Review chain/appends recorded in `evidence/kit-review-fresh.md`; L `dabdd97` append blocked R5-01/R5-04; M fixed and independently rated 87.0/B; final release archive from this final frozen tree + new external rating next |
| R15 | Provenance partial independent | Medium | Low | Post-87.0 online check: 16/17 sources verified (`mattpocock/skills` HTTP 200; 16/16 folder trees + 16/16 `SKILL.md` bodies match lock; local 17/17 body hashes match); `wedsamuel1230/hook` private/404/auth-blocked (1/17 credentialed); no full provider-independent provenance claim |
| R16 | Context economy / monolith checks | Medium | Medium | ActiveContext/SESSION/README trimmed or kept compact; `verify.py` still large lexical/regex surface; limits recorded |

## Parked / dependencies

- Remote CI/push and macOS runtime parked pending Wed confirmation/macOS host.
- Live Codex/AntiGravity runtime, human manual Ledgerly UI/spreadsheet checks parked.
- New external fresh-context rating of this final post-round-6 frozen tree + archive/sidecar is the next step; remote CI/macOS/live Codex/AntiGravity/manual UI checks parked.
