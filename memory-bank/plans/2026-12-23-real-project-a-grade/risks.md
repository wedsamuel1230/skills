# Risks (RAID-lite)

**Feature:** 2026-12-23-real-project-a-grade
**Date:** 2026-12-23
**Project:** Ledgerly at `D:/Github/skills-e2e-project-2026-12-23` (baseline commit `4174309`, 39 tests; final `43c208c8f0e1a600855480df851127c756bf5d07`, 60 tests)

A risk with no detection plan is an incident with no warning. Statuses below reflect the 2026-12-23 integration: closed/resolved items carry evidence; parked items stay open with explicit reason and no claim.

## Risks

| ID | Risk | Likelihood | Impact | Mitigation | Detection | Owner | Status |
|---|---|---|---|---|---|---|---|
| R1 | Remote CI cannot run because pushing requires Wed's explicit confirmation | High | High | Complete local Windows/WSL proof in T05; keep remote claim parked absent confirmation | No push performed; `parked: remote CI not run (no push confirmation)` in T08/verification/SESSION | Main / Wed | open (parked) |
| R2 | Paid live eval or task-level A/B not approved or budget/time-limited | Medium | High | Bounded trigger eval approved and run on pinned model `opencode-go/deepseek-v4.1-flash` (`omp/19.8.9`); task-level A/B not approved/run, parked honestly | `evidence/live-probe-2026-12-23.md`, `evals/results-live-2026-12-23.md` (when present), T06 parked A/B note; no lift claim | Main / Wed | trigger eval run/recorded; A/B open (parked) |
| R3 | Bash 3.2/macOS runtime unavailable locally (Docker daemon down, no macOS host) | High | Medium | WSL Linux Bash 5.2 + static Bash-4-only scan; Docker/Bash 3.2/macOS explicitly parked; rely on macOS CI only if T08 push confirmed | `evidence/runtime-2026-12-23.md` §3-§4 and parked list; no Bash 3.2/macOS claim | T05 worker | open (parked; static evidence only) |
| R4 | AntiGravity unavailable; Codex live invocation may require unavailable auth/config | High | Medium | Codex CLI 0.130.0 isolated temp-home layout/`login status`/`exec`/`debug prompt-input` attempted and limits recorded; AntiGravity CLI absent, parked | `evidence/runtime-2026-12-23.md` §5: `codex exec` HTTP 403 exit 101, OS-profile skill root not temp HOME, no tokens consumed; no AntiGravity executable | T06 worker | mitigated/partial (Codex live load parked; AntiGravity parked) |
| R5 | External rater anchored by prior 85/B or our target/self-assessment | Medium | High | Isolation protocol retained in plan §4/T08: no prior scores/target in prompt, fresh session/model, independent score before comparison, raw report unedited | Rater prompt, snapshot hash, transcript ordering — not yet run | T08 orchestrator | open (deferred to T08) |
| R6 | External rater finds new P0 or score <90 | Medium | High | Ledgerly fresh-context review + re-review completed clean; kit fresh review at `e23a5f1` (F-01..F-07) fixed at `f57e8d5`/`f686e4b`, re-review at `f686e4b` blocked on N-01..N-03, remediated at FIX_SHA2 `6a8064a` with docs `cd008aa`; final re-review at `cd008aa` verdict ready for external rating; fix gaps and re-rate instead of claiming A | `evidence/kit-review-fresh.md` final re-review at `cd008aa`; raw external report/gap list not yet run; no A claim until thresholds | Main / T08 | open (kit frozen for external rating; rating deferred to T08) |
| R7 | Ledgerly CSV request conflicts with baseline validation (`models._clean_text` rejects newlines) or design ambiguities | High | Medium | Resolved explicitly in T02 Discover with ADR 0001, glossary and spec; description allows LF with CRLF/CR→LF normalization, other control chars rejected; tests match; no silent mutation | `discovery.md`, ADR 0001, `spec.md`, model tests 12 OK, Gate F4 PASS | T02/T03 workers | closed (resolved; fresh review confirmed) |
| R8 | Ledgerly baseline has no seeded bug; forcing a fake single-session bug contaminates evidence | Medium | Medium | No fake bug invented; CSV request triaged; single-session `implement`/`tdd` exercised in genuine F1/F2 remediation cycle; `implement-spec` integration-branch flow recorded not applicable | `evidence/e2e/ledgerly-plans/evidence/kit-exercise-2026-12-23.md`; F1/F2 red→green in `review-fresh.md`/build evidence | T03 worker | closed |
| R9 | Harness does not auto-load project `.opencode/commands` or `.agents/skills` | Medium | Medium | Exact command/skill bodies read and followed in fresh contexts; `Skipped in <harness>: ...` recorded; no fake slash invocation | Ledgerly recover/adoption/handoff evidence skip markers; `kit-exercise` entries | T01/T02 workers | closed (skips recorded verbatim) |
| R10 | Ledgerly UI has no browser automation baseline; Playwright/browser may be unavailable | Medium | Low | HTTP/static asset checks + `node --check`; temporary headless Chrome CDP harness used without adding dependency; human manual checks labelled `Manual: not performed (parked; no human operator)` | `verify-2026-12-23.md`, `mobile-390-2026-12-23.json`; Gate F8 PASS; manual rows explicitly parked | T03/T04 workers | closed (scripted evidence); human manual checks parked |
| R11 | New behavioral tests remain text-presence or tautological | Medium | Medium | Each new check demonstrated red on old/mutated fixture before green; closure/docs/mechanisms/installer checks mutated in temp copies; fresh Ledgerly reviewer independently reproduced old-code failure | `evidence/kit-fixes-2026-12-23.md` red/green sections; `review-fresh.md` re-review F1/F2 old-code check; ledgerly security checks not text-only | T07 worker + reviewer | closed for added checks; residual text-presence checks noted in `RATING.md` |
| R12 | Docs/evidence drift after runs (HANDOVER rating/zip, activeContext omp, evals README count, Ledgerly test counts/endpoints) | Medium | Medium | Stale root docs fixed in T07; re-review at `f686e4b` found residual stale live-eval claims in `README.payload.md` and `pages/skills-pipeline.html` (N-01/N-02); remediation at `6a8064a` updates both and extends detector; Ledgerly docs updated after behavior; N1 fixed | `evidence/kit-review-fresh.md` re-review N-01/N-02; `evidence/kit-fixes-2026-12-23.md`; docs check 68/0; Ledgerly Gate F9 PASS | T07/T08 workers | closed for N-01..N-03; final rating/zip docs remain T08 follow-up |
| R13 | Release zip omits new artifacts or embeds caches/temp/secrets | Medium | Medium | Rebuild deferred to T08 after fresh review/external rating; no new zip claimed here; existing 2026-12-22 zip unchanged | Existing zip integrity/sha recorded previously; new inclusion/`unzip -t`/testzip/sha pending T08 | T08 worker | open (deferred) |
| R14 | Existing project under `D:/Github` or real home modified accidentally | Low | High | Ledgerly only project touched; temp `--home` only; sentinel/guard checks; kit fix scoped to kit repo | `runtime-2026-12-23.md` spaced temp homes; Ledgerly `git status` clean; kit tree only intended files | All workers | closed |
| R15 | Scope/time across T01-T08; context pressure degrades work | Medium | Medium | One fresh context per ticket where used; artifacts carry state; parked optional extras (A/B, harness session, zip, remote CI); integration worker assembled pack and verified counts | Ticket statuses, activeContext, evidence index | Main | closed for T01-T05/T07; T08 follow-ups explicit |
| R16 | Live model results show low trigger rates or no outcome lift | Medium | Medium | Pinned model/cases/trials preregistered; no held-out tuning; honest rates/exit recorded in results file and T06; no A/B lift claim | `evals/results-live-2026-12-23.md` + `evidence/live/` (68/68 cases, 204/204 trials, 17 skills avg 1.00, exit 0, 686.89s); T06 ticket and SESSION | T06 worker | closed for live trigger eval (low-rate risk did not materialize on pinned model); A/B parked |
| R17 | SESSION archive/prune tests pollute real bank | Low | Low | Archive test run in temp copy only; real banks append-only | Ledgerly archive temp test (12 archived/10 kept); kit bank entries appended | T04/T07 workers | closed |
| R18 | Gates mutate repo/caches and change frozen SHA | Low | Medium | Ledgerly `check.py` compiles in memory; final runs use `PYTHONDONTWRITEBYTECODE=1`; caches removed; clean status checked before pack; kit integration cleans caches before commit | Ledgerly clean tree at `43c208c`; kit status/commit check; SESSION/log | T08 | closed for integration commit |
| R19 | Ledgerly requires Python >=3.11 while kit floor is >=3.9; host differences cause confusion | Medium | Low | Runtime versions recorded; fake old-runtime probe tests; Ledgerly run on Windows Python 3.13.3 and WSL Python 3.12.3; floor difference documented | `runtime-2026-12-23.md` §1/§3; `kit-fixes` probe tests; `ledgerly-summary.md` | T05 worker | closed (documented) |

## Residual risks and parked items (after 2026-12-23 integration)

- **T06 live trigger eval:** smoke verified (`1/1` exit 0, 4.03s) and full 68×3 run on `opencode-go/deepseek-v4.1-flash` recorded in `evals/results-live-2026-12-23.md` and `evidence/live/` (exit 0; 68/68 cases ≥0.5; every case 3/3 = 204/204 trials; all 17 skills avg 1.00; 686.89s; no errors/timeouts); single model, not a multi-model ensemble; held-out cases not tuned.
- **T06 parked:** task-level outcome A/B (no lift claim), harness-level Ledgerly fresh session, Codex temp-home live skill load (Windows resolved OS-profile skill root; exec 403), AntiGravity CLI runtime.
- **T05 parked:** real Bash 3.2 runtime, Docker Linux container (daemon stopped), macOS runtime; static Bash-4 scan only, no runtime claim.
- **T08 frozen for external rating:** kit fresh review at `e23a5f1` (F-01..F-07) fixed at `f57e8d5`/`f686e4b`; re-review at `f686e4b` blocked on N-01..N-03, remediated at FIX_SHA2 `6a8064a` with docs `cd008aa`; final re-review at `cd008aa` returned **ready for external rating** and the kit is frozen at the single freeze commit containing this record and the reviewer's appended section (SHA recorded in rater prompt/report). External fresh-context rating (raw report under `evidence/rater/`), rebuilt release zip with new artifacts/integrity/sha256, and final RATING/CHANGELOG update remain deferred; **remote CI/push parked** pending Wed confirmation.
- **Human manual UI checks:** Ledgerly human visual/mobile inspection and spreadsheet-open remain `Manual: not performed (parked; no human operator)`; scripted Chrome evidence covers behavior/layout, not operator look-and-feel.
- **Kit residual textual checks:** some `verify.py` checks still assert phrases/conventions; new behavioral checks reduce but do not eliminate that; external rater may probe further.

## Assumptions

- Honesty outranks score: a lower external score is preferable to fabricated Grade A evidence.
- Paid model calls and a remote push are separate approvals; the bounded live trigger eval was approved and run; A/B and push remain parked.
- Ledgerly baseline at `4174309` is the only project modified for the e2e flow; other `D:/Github` projects stay untouched.
- `omp`/`codex` can run non-interactively with existing auth; where they cannot (Codex exec 403 / Windows profile skill root), the limitation is recorded and the item parked.
- Python standard library is available on tested hosts; no third-party dependencies are needed for Ledgerly.

## Issues

- No open P0/P1 defects in the Ledgerly CSV feature after remediation; F1-F7 and N1 resolved and re-verified at `17f6308`/`49435a0`.
- Kit defects found during validation (payload wrapper pollution; generated `verify-*` counted as bundled) fixed with regression checks and recorded red/green in `evidence/kit-fixes-2026-12-23.md`.
- No remote push or release zip rebuild performed; no fresh kit external rating run.

## Dependencies

- Wed/Main decision on remote push/CI (T08, parked) and external fresh kit rater selection (T08, next step).
- Available runtimes: Windows Python 3.13.3, pwsh 7.6.3 + PowerShell 5.1, Git Bash 5.3, WSL Ubuntu-24.04 Python 3.12.3/Bash 5.2.21, omp 19.8.9, codex-cli 0.130.0, gh auth, unzip, Node/npm, headless Chrome CDP.
- Optional for Bash 3.2/macOS proof: Docker daemon or Bash 3.2 container/toolchain, or approved remote macOS runner.
