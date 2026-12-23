# Risks (RAID-lite)

**Feature:** 2026-12-23-real-project-a-grade
**Date:** 2026-12-23

| ID | Risk | Likelihood | Impact | Mitigation / status |
|---|---|---|---|---|
| R1 | Fabricated evidence or false rating claim | Low | High | Raw reports/JSONL preserved; independent external ratings with audit trail; current 85.0/B at P; historical ratings labelled; no Grade A claim |
| R2 | Ledgerly/kit work cross-contaminates | Low | Medium | Kit work only in `D:/Github/skills`; Ledgerly read-only at `49c3cc0`, clean; pack parity verified |
| R3 | Paid/live eval misuse or unapproved push | Low | High | Live runner opt-in; recorded artifacts only; no push; remote CI parked pending Wed confirmation |
| R4 | AntiGravity/Codex live invocation unavailable | High | Medium | Codex 0.130.0 temp-home skill load unobserved (`exec` 403); AntiGravity absent; parked not claimed verified |
| R5 | External rater anchored by prior scores | Medium | High | Isolation rules and raw reports preserved; rater 5 incidental exposure disclosed; rater-6 independent table written before RATING/RATING-EVIDENCE; raw report preserved unedited |
| R6 | External rating below A / new defect | Medium | High | Current 85.0/B at P (rater-6, high confidence, no P0); next external fresh-context rating after this final frozen tree before A claim |
| R7 | Eval realism ceiling | Medium | Medium | Authoritative real-menu 8 skills/32 cases: DeepSeek 32/32 cases/96/96 trials; GLM-5.4 32/32 cases/95/96 trials, 0 errors, one false-positive negative (`memory-bank-management-neg-en-train` trial 3; skill 0.92, other 7 skills 1.00); 9 manual-only skills command-driven (`disable-model-invocation: true`), 36 cases skipped; copilot provider-limited (27/32 cases, 69/96 trials, 27 token-limit failures); still synthetic 8-skill menu/single prompt; A/B 0.0 pp lift, 0 skill reads in kit runs; earlier synthetic runs historical (rater-6 F-03) |
| R8 | Stale docs/rating drift | Medium | Medium | Current 85.0/B at P; historical 87.0/B at M etc. in `docs/rating-history.md`; stale-claim detector updated for current 85.0/P and old 87.0; counts replaced by pointers/check (rater-6 F-01) |
| R9 | Harness count mislabel | Low | Low | F-07 fixed: 286/294 parsed `<skills>` entries; 362/370 listing-section `- ` bullet lines excluding 3 preamble rule bullets (total 365/373); verified from render gz artifacts |
| R10 | Date ambiguity snapshot vs release | Low | Low | F-08 fixed in README/HANDOVER/MANIFEST/NOTICE: upstream snapshot 2026-12-22, release/validation 2026-12-23 |
| R11 | Archive/current commit ambiguity | Medium | Medium | P archive inspected by rater-6 (`9b3a8bc4...`, 3,345,140 B, 483 files, 19 `SKILL.md`) + external sidecar; M (`ee79d925...`)/K/88-rater historical/superseded; P is rated tree; next external fresh-context rating after this final frozen tree |
| R12 | Docs/evidence drift after runs | Medium | Medium | Current docs aligned to 85.0/B at P, rater-6 prompt/metadata, Ledgerly `49c3cc0`, SESSION 13 current + 11 archived + `SESSION-INDEX.md`, round-7 GLM/implement-spec references; docs/closure checks green; docs-trim note records runs |
| R13 | Release zip omits artifacts or leaks caches/secrets | Medium | Medium | P archive parity 483/483, no caches/secrets/nested archives, sidecar truthful; final rebuild with exclusions/sidecar after this final frozen tree; no in-repo checksum authoritative |
| R14 | Review-chain process gap | Medium | Medium | Review chain/appends in `evidence/kit-review-fresh.md`; L `dabdd97` blocked R5-01/R5-04; M fixed; P rated by rater-6 85.0/B; next external fresh-context rating after this final frozen tree |
| R15 | Provenance partial independent | Medium | Low | Online check: 16/17 sources verified (`mattpocock/skills` HTTP 200; 16/16 trees + 16/16 bodies match lock; local 17/17 bodies match); `wedsamuel1230/hook` private/404/auth-blocked (1/17 credentialed); no full provider-independent claim |
| R16 | Context economy / monolith checks | Medium | Medium | Rater-6 F-04/F-05: activeContext <=2 KB, `SESSION-INDEX.md`, trimmed README/RATING/RATING-EVIDENCE with history in `docs/`; `verify.py` still ~4.1k lines lexical/regex surface; limits recorded |
| R17 | Upstream `memory-bank-management` divergence | Low | Medium | F-02: upstream snapshot references `uv run scripts/...` and missing `templates.obsidian/`; bodies copied verbatim, never auto-run skill scripts, kit scripts stdlib-only; documented in `NOTICE.md`/`README.md`; 1/17 upstream credentialed |
| R18 | `implement-spec` integration flow untested | Medium | Medium | Round-7 temp-clone exercise PASS (`evidence/implement-spec-2026-12-23.md`): T1→T2 vertical graph, two fresh `omp` sessions (T1 commit `7e7405e`/merge `10a3e1b`; T2 commit `492424c`/merge `00f5b77`), 39 baseline → T1 41 tests/15-15 contract → T2/final 44 tests/46-46 contract + `check.py` OK; closes exercise gap on temp clone, not production Ledgerly; tracker/PR/code-review-agent steps skipped as recorded |

## Parked / dependencies

- Remote CI/push and macOS runtime parked pending Wed confirmation/macOS host.
- Live Codex/AntiGravity runtime, human manual Ledgerly UI/spreadsheet checks parked.
- New external fresh-context rating after this final frozen tree + archive/sidecar is the next step; parked remote CI/macOS/live Codex/AntiGravity/manual UI unchanged.
