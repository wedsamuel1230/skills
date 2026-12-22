# Tickets: Ledgerly real-project validation

**Feature:** 2026-12-23-real-project-a-grade
**Date:** 2026-12-23
**Project:** `D:/Github/skills-e2e-project-2026-12-23` (Ledgerly, baseline commit `4174309`, 39 tests passing)
**Status (2026-12-23 frozen round-3 tree):** T01-T07 and T08's review/rating loop are executed and evidenced; kit fresh review/re-review chain closed at `cd008aa` (`ready for external rating`); current external fresh-context re-rating recorded **86.5/100 (B)** on `4253dd7` (raw report `evidence/rater/raw-report-2026-12-23-rerating.md`, prompt/metadata alongside; historical 84.0/B at `f95dfe4` and plain-agent 85/B at `25a8f63`); round-2/R2 evidence recorded through frozen source commit E (18/24 second-model, results in `evals/`, metadata, eval-reference check). At the 86.5 re-rating the inspected archive was an earlier build from E and is historical/superseded; round-3 fixes and the final review append are committed in this frozen tree (stale docs corrected, A/B/harness artifacts preserved under `evidence/live/artifacts/` with manifest/sha256 and secret scan clean, final release archive built from this frozen commit tree with external sidecar `D:/Github/skills-2026-12-23.zip.sha256` outside the archive, pointer updates); next step is a new external fresh-context rating; conditional remote CI/push, macOS/Docker, Codex/AntiGravity and human manual checks remain parked; no Grade A claim.
**Graph:** T01 → T02 → T03 → T04 → T05 → T06 → T08; T07 runs in parallel after T01 and must finish before T06/T08. T08 includes the conditional remote-CI step.

Work the frontier: any ticket whose blockers are done. One fresh context per ticket. Read `RULES.md` and this ticket, not the chat. Record evidence under `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/` in the kit repo and follow the ticket's acceptance criteria exactly. Never modify pre-existing projects under `D:/Github`; never install against the real home; never push without Wed's confirmation; never claim a live/remote result that was not run.

## T01 — Ledgerly adoption, setup and recovery

**Blocked by:** none
**Owned files:** `D:/Github/skills-e2e-project-2026-12-23/**` (Ledgerly only), evidence under this plan's `evidence/`
**Goal:** Adopt the kit payload into the existing new Ledgerly baseline, verify no-clobber and completeness, configure the repo with `/setup`, and record a Recover report.

Acceptance criteria:

- [x] Baseline recorded: `git -C D:/Github/skills-e2e-project-2026-12-23 log --oneline -1` is `4174309 Initial Ledgerly baseline`; `python scripts/check.py` passes with 39 tests before adoption; output saved in `evidence/e2e/`.
- [x] Payload adopted from temp home only: `python install.py --target project --payload D:/Github/skills-e2e-project-2026-12-23 --home <temp>` from the kit repo; record output.
- [x] Pre-existing Ledgerly sentinels are preserved (README.md, docs/*, data/.gitkeep); test no-clobber on a temp copy with sentinel README/AGENTS/bank; record diff/checks.
- [x] Present in Ledgerly after adoption: 17 skills under `.agents/skills`, 10 commands under `.opencode/commands` and `.agents/commands`, 12 templates, `single-session.md`, `multi-session.md`, `RULES.kit.md`, `PIPELINE.md`, payload `scripts/` incl. `find_python.sh`, evals, bank skeleton; `verify.py`/`sync-skills.py` are documented kit-only omissions.
- [x] `python scripts/validate_memory_bank.py D:/Github/skills-e2e-project-2026-12-23` passes on the adopted bank; record count.
- [x] Ledgerly still passes `python scripts/check.py` after adoption (39 tests) and `git status` shows only intended adoption files.
- [x] `/setup` run in a fresh context (or exact command body with `Skipped in <harness>: ...` recorded): local-markdown tracker, triage labels, domain/docs choices recorded under `docs/agents/`; record artifact.
- [x] `/recover` run in a fresh context: reports current task, blockers, last verified, next action from the bank; record transcript/report.
- [x] Evidence pack started under `evidence/e2e/` (baseline logs, adoption log, tree, setup/recover outputs).

**Status: done.** Evidence: `evidence/e2e/ledgerly-plans/evidence/adoption-2026-12-23.md`, `.../recover-2026-12-23.md`, `.../discover-define-plan-2026-12-23.md`; commits `16c0d67` (adoption + setup), `73c67ef` (adoption evidence), `c8b8cf6` (recover), `1b9de06` (fixed payload verification), `01cdf8e` (plan artifacts). Kit fix found here: `--target project --payload` polluted `.agents/skills` with wrappers; fixed in `install.py` and covered by `verify.py` (see `evidence/kit-fixes-2026-12-23.md`). Baseline `4174309` 39 tests green before and after adoption; payload from temp `--home`; `docs/agents/` written by `/setup`; 17 bundled skills + 10 commands in both command dirs + 12 templates; bank validator 9/0 at adoption; evidence pack assembled in `evidence/e2e/`. Recover transcript notes `Skipped in this harness` for interactive autoload.

---

## T02 — CSV Discover, Define, Plan

**Blocked by:** T01
**Owned files:** Ledgerly `memory-bank/plans/2026-12-23-csv-export/{discovery.md,research/*,spec.md,tickets.md,plan.md,principles.md,risks.md,tdd.md}`, `GLOSSARY.md`/ADRs if written; evidence
**Goal:** Run triage on the seeded CSV request and complete multi-session Discover, Define and Plan in one unbroken context.

Acceptance criteria:

- [x] `triage` applied to `docs/FEATURE_REQUEST.md`; triage brief/classification and route recorded (multi-session).
- [x] `/discover` run using `grilling`, `grill-with-docs`, `domain-modeling`, `research`; `discovery.md` records problem, users, constraints, current state, unknowns/research questions with owners, alternatives, decision log.
- [x] Frontier resolved or parked with owner; at least the design questions from `docs/FEATURE_REQUEST.md` are settled or parked: description-newline validation vs CSV newline requirement, CLI `-o FILE` confirmation stream/wording, UI export filter source (typed inputs vs applied), fixed `Content-Disposition` filename, scope of extra filters.
- [x] Research note(s) in `research/` cite primary sources with URLs or mark guesses `[INFERENCE]`; no uncited speculation.
- [x] Glossary terms/ADR recorded for the CSV contract and the newline decision via `domain-modeling`/`grill-with-docs`.
- [x] `codebase-design` used to identify the service seam shared by CLI/HTTP/UI; seam recorded in spec/plan.
- [x] `/define` produces `spec.md` with problem, solution, seams, acceptance criteria derived from the request; no re-interviewing.
- [x] `/plan` produces vertical `tickets.md` slices with blocking edges and owner approval, plus `plan.md`, `principles.md`, `risks.md`, `tdd.md` as required. Slices cover service, CLI, HTTP, web, tests, docs; each fits one fresh context.
- [x] `python scripts/validate_memory_bank.py D:/Github/skills-e2e-project-2026-12-23` passes; record artifacts/transcripts.

**Status: done.** Evidence: `evidence/e2e/ledgerly-plans/evidence/discover-define-plan-2026-12-23.md`; `evidence/e2e/ledgerly-plans/{discovery,spec,tickets,plan,principles,risks,tdd}.md`, `research/*.md`, `GLOSSARY.md`, ADRs `0001`/`0002`; validator passed (21/0 at build close; 31/0 final). Design decisions settled: description `\n` accepted with CRLF/CR→LF normalization (other control chars rejected), CLI CSV confirmation `Exported CSV to FILE` on stderr, UI Visible Filters at click time, fixed filename `ledgerly-transactions.csv`, extra filters out of scope. Commits `01cdf8e` (plan) and `c4c0640`→`dd570cf` (build). Triage brief/classification recorded under `.scratch/csv-export/` and `discover-define-plan` evidence.

---

## T03 — CSV Build across service, CLI, HTTP, web, tests, docs

**Blocked by:** T02
**Owned files:** Ledgerly `ledgerly/service.py`, `ledgerly/cli.py`, `ledgerly/server.py`, `web/index.html`, `web/app.js`, `web/styles.css`, `tests/test_*.py`, `README.md`, `docs/ARCHITECTURE.md`, `docs/SECTIONS.md`, `docs/FEATURE_REQUEST.md`, `activeContext.md`; evidence
**Goal:** Implement CSV Feature A through the ticket graph with TDD and fresh implementers, preserving baseline behavior.

Acceptance criteria:

- [x] Work the CSV ticket frontier in blocker order; use `implement-spec` on an integration branch with one fresh implementer per ticket (or `/build` + `implement` for the final docs ticket/any genuine small follow-up); record fresh context/commit per ticket.
- [x] Each behavior change follows red→green→refactor at the highest seam: record failing test before implementation, then passing narrow test; no test asserts private call counts/names.
- [x] Service: one shared CSV formatter using stdlib `csv`; exact header `id,date,account_id,kind,category,description,amount`; same filters/order as `list_transactions`; major-unit two-decimal amounts (`0.05`, `1234.50`); `\n`, UTF-8 no BOM, trailing newline incl. empty header-only; comma/quote/line-break quoting resolved per T02 and round-trips with `csv.reader`; invalid filters raise `ValidationError`; `export_snapshot` unchanged.
- [x] CLI: `export --format {json,csv}` default json; CSV filters `--account/--category/--kind/--from/--to`; stdout pure CSV with no extra noise; `-o FILE` writes UTF-8 LF and confirmation goes to stderr/avoided per T02; invalid filters exit 2 with stderr `error:`; default/JSON export and JSON output modes unchanged.
- [x] HTTP: `GET /api/transactions/export.csv` before static catch-all; `200` with `Content-Type: text/csv; charset=utf-8`, attachment `Content-Disposition`, no BOM, no JSON wrapper; same query filters; invalid filters `400 {error}`; storage `500`; unsupported methods follow 405/JSON; `Cache-Control: no-store`; `/api/transactions` and existing endpoints unchanged; static/traversal/body limits/concurrency tests stay green.
- [x] Web UI: Export CSV control near filters; filters reflect documented T02 choice; download via Blob/object URL or direct URL without page reload/raw page; accessible error in existing transactions error area; disabled while preparing; fit existing styles; no external libs; `node --check web/app.js`; manual or browser evidence (label manual; do not add dependency without approval).
- [x] Tests added in every affected layer covering request acceptance: formatting/amounts/header, quotas/quoting, filters, empty, invalid, CLI stdout/file/JSON regression/exit 2, HTTP headers/body/filters/empty/400/existing endpoints, UI manual/browser steps; existing 39 tests still pass; new count recorded.
- [x] Docs updated: README CLI export options/example, API endpoint table, web UI section, test count; ARCHITECTURE CSV flow/ownership/content type; SECTIONS ownership/test counts/change recipe; FEATURE_REQUEST status/approved deviations after implementation; no unsupported claims.
- [x] `python scripts/check.py` passes; `python -m unittest discover -s tests -v` green; `git status` clean except intended commits; `activeContext.md` names next action (Verify).
- [x] If Verify later finds a genuine small single-session defect, apply single-session playbook (`triage` if incoming) via `/build` + `implement` with red/green; do not invent a bug if none exists.

**Status: done.** Evidence: `evidence/e2e/ledgerly-plans/evidence/build-2026-12-23.md`; commits `c4c0640` (service/models, red→green 29 tests), `5ef558f` (CLI, 13→55 tests), `caf0762` (HTTP), `ab02976` (web UI with headless Chrome CDP), `3cddd4c` (docs; `FEATURE_REQUEST` updated after implementation), `dd570cf` (build closeout, 59 tests). Real implementation used `/build` + sequential worker on local `main`; `implement-spec` fresh-implementer-per-ticket integration-branch flow was not used and is documented as not-applicable in `kit-exercise-2026-12-23.md`; `implement`/`tdd` exercised in the F1/F2 remediation cycle. Feature commits `c4c0640d2db107d2b9749ae63d26ccb50f7607e0`, `5ef558f70a0291c166c6da256b3a7d747e12a057`, `caf07624f9c150f8ae2bf23b89ff0e768dc1118e`, `ab0297618a7c175f4b7b1bef6a5f633d9d0d01ee`, `3cddd4c280fb94f9b406e60488e68f96a858775f`, `dd570cfd841af27cae1e4d895c97e5adc2ce1259`. No seeded bug existed; no fake single-session bug invented.

---

## T04 — CSV Verify, Converge, Learn + verification generator

**Blocked by:** T03
**Owned files:** Ledgerly `memory-bank/plans/2026-12-23-csv-export/{verification.md,features.json,convergence.md}`, `verify-ledgerly/SKILL.md`, `SESSION.md`, `logs/2026-12-23.md`, `handoff.md`, `activeContext.md`; evidence
**Goal:** Prove CSV against the request with a fresh reviewer, execute the generated verification skill, converge, and write the Learn record.

Acceptance criteria:

- [x] `/verify` run: fresh-context reviewer (not author/self) reviews exact commit SHA; `code-review` two axes (standards + spec) and acceptance audit of every request criterion recorded.
- [x] `verification.md` traceability rows for all CSV requirements/edge cases with check + recorded command/result or labelled `Manual:` check; no pending rows/status/placeholders.
- [x] `features.json` gates created and executed via `verify_feature.py`; every gate `passes:true` only after its check passed with recorded output; negative fixtures fail closed.
- [x] `python scripts/new_verification_skill.py ledgerly` generates `verify-ledgerly/SKILL.md` with Launch/Doctor/Drive/Evidence/Cleanup; Launch/Doctor/Drive executed against a temp data file/ephemeral port (init, add, list/summary, export JSON/CSV, serve API health/transactions/export, static UI assets, CLI smoke); Evidence splits scripted vs manual/hardware; Cleanup stops server/removes temp files; record output.
- [x] All review findings fixed or recorded; rerun tests/check; `/converge` creates `convergence.md` with `Status: converged` only with no open gaps (otherwise append gaps to `tickets.md`).
- [x] `/learn` writes SESSION entry with objective/actions/`Verified` command+result/decisions/lessons/status; `logs/2026-12-23.md`; `handoff` doc used for fresh Verify/build context; `retro` record for environment/harness changes; prune/stale rule; update `activeContext.md` next action.
- [x] Continuity: fresh context reads RULES + Ledgerly bank only and correctly names next action; archive >20 SESSION entries tested in a temp bank copy (keep latest 10), not on real Ledgerly bank; `validate_memory_bank.py` passes.
- [x] Record final commit SHAs and evidence under `evidence/e2e/`; `python scripts/check.py` final green.

**Status: done.** Evidence: `evidence/e2e/ledgerly-plans/verification.md` (rows S1-S10/C1-C6/H1-H7/U1-U6/T1-D5/Q1-Q4/A1-A7), `features.json` (10 gates F1-F10), `verify_gates.py`, `evidence/verify-2026-12-23.md`, `evidence/kit-exercise-2026-12-23.md`, `.agents/skills/verify-ledgerly/SKILL.md` copied to `evidence/e2e/ledgerly-skill/SKILL.md`, `review.md` (local two-axis at `dd570cf`), `review-fresh.md` (fresh-context review at `960cb5a`, findings F1-F7; re-review at `17f6308` verdict `ready for kit closure`, all resolved; N1 fixed in `49435a0`), `convergence.md` (`Status: converged`), `handoff.md`, `retro.md`. Commits: Verify/Converge `f62fdc4`, fresh-review target `960cb5a`, remediation fix `0595a50`, evidence `91838a0`, activeContext `17f63080cf5c95095d804899edc101161dc7ee25`, closure `49435a0`, final `43c208c8f0e1a600855480df851127c756bf5d07`. Verified at final tree: `check.py` 60 tests OK; suite 12/6/17/14/11; 10 gates PASS; payload static 48/48; outcome 7/7; bank 31/0; scripted 390px Chrome no overflow; archive >20 temp test (12 archived, 10 kept); human manual visual/mobile and spreadsheet-open explicitly `Manual: not performed (parked; no human operator)`.

---

## T05 — Cross-platform runtime proof

**Blocked by:** T04 (kit diff state; no Ledgerly feature edits expected)
**Owned files:** kit wrappers/scripts only if a portability defect is found + its test; evidence logs
**Goal:** Replace the Windows-only runtime claim with recorded execution across available platforms and prove the kit installer/wrappers/payload/flags on each.

Acceptance criteria:

- [x] Windows: `pwsh` 7 and Windows PowerShell 5.1 run `install.ps1 --target omp --home <temp spaced>`; Git Bash runs `install.sh`, `verify.sh --check docs`, `verify-feature.sh`, `eval-skills.sh --static`; record versions/exit/output.
- [x] WSL Ubuntu: copy/repo snapshot to temp Linux path; run `bash -n` on all wrappers, `install.sh`, `verify.sh`, `verify-feature.sh`, `eval-skills.sh`, payload wrappers with temp HOME; record `uname`, bash/python versions, outputs; no real home writes.
- [x] All targets/flags/edge cases from plan I1–I4, I9 executed on at least Windows + WSL: targets omp/claude/codex/antigravity/project/all, `--dest/--commands/--payload/--dry-run/--force/--home`, spaces, idempotency, no-clobber sentinels, force guard, payload runtime (`validate_memory_bank`, `verify_feature`, static/outcome evals).
- [x] Docker Linux container attempted if daemon can start; record result (run or exact failure). Bash 3.2 runtime proof recorded in `evidence/bash32-2026-12-23.md` (real GNU Bash 3.2.57 Linux). Docker/macOS runtime attempted; if unavailable record blocked evidence; never claim a runtime without a log.
- [x] Any defect found fixed with a failing test first; kit `verify.py`, wrappers, evals re-run green; record unverified platforms explicitly.
- [x] Ledgerly itself checked under available runtimes if feasible (`scripts/check.py` on WSL Python 3.12, Windows Python 3.13); mismatch with project `>=3.11` and kit `>=3.9` documented.

**Status: done.** Evidence: `evidence/runtime-2026-12-23.md` (Windows 11 Python 3.13.3, PowerShell 5.1.26100.8972, pwsh 7.6.3, Git Bash 5.3.0; WSL Ubuntu 24.04.4 LTS Python 3.12.3 Bash 5.2.21; six installer targets; spaced homes; dry-run/no-clobber/force/junction guards; payload runtime tests), `evidence/kit-fixes-2026-12-23.md` (payload defect fixed, generated `verify-*` exclusion, red/green). Real GNU Bash 3.2.57 Linux proof recorded in `evidence/bash32-2026-12-23.md` (syntax 6/6, installer 53/0, verification 50/0, static 66/66). Parked and explicitly not claimed: Docker Linux container (daemon stopped), macOS runtime, Codex temp-home live skill load (`codex exec` blocked by 403/auth), AntiGravity CLI (absent; installer layout only). Kit Linux/WSL payload wrappers re-run green. Ledgerly runs on Python 3.13.3 Windows and 3.12.3 WSL (project floor >=3.11 vs kit floor >=3.9 documented). Windows wrapper matrix and WSL proof logs recorded in runtime evidence.

---

## T06 — Live trigger eval, task-level A/B, Codex runtime

**Blocked by:** T04, T05, T07 (fake-omp tests), paid/budget and pinned-model approval
**Owned files:** kit `evals/results-live-2026-12-23.md`, A/B scripts/results under `evidence/live/`, Ledgerly copy runs only; evidence
**Goal:** Provide honest empirical evidence for trigger accuracy/outcome lift and live harness behavior; park what cannot run.

Acceptance criteria:

- [x] Fake-`omp` live-runner mechanics pass from T07 (3 trials/results/threshold/absent exit 3) before any paid run.
- [x] Pin model/harness/date/trials in plan/evidence before running; smoke one case with `--limit 1 --trials 1`; then full trigger suite with `--trials 3` (all 68 cases or documented subset only with approval; no held-out tuning). Record command, model ID, `omp` version, start/end, per-case/per-skill average, pass/fail exit, limits; write results file only with actual output. — **Done:** `python scripts/eval_skills.py --live --model opencode-go/deepseek-v4.1-flash --trials 3` in a temp copy of the working tree; `omp/19.8.9`, model `opencode-go/deepseek-v4.1-flash`, date 2026-12-23, start `03:29:43+08:00`, end `03:41:10+08:00` (686.89s), **exit 0**; stdout `live: 68/68 cases at >=0.5 pass rate (3 trials/case)`; 68/68 cases pass, every case 3/3 = **204/204 trials**, all 17 skills average **1.00**, no errors/timeouts; results `evals/results-live-2026-12-23.md` (sha256 `6db28b4a6bf4d31deaf4c98e9639dda155fec334280cb13c68a4a30be5e13bdb`), copy + summary in `evidence/live/`; no held-out tuning. Smoke recorded in `evidence/live-probe-2026-12-23.md` (1/1 exit 0, 4.03s).
- [x] Harness-level omp test: isolated fresh session in Ledgerly with installed skills; representative prompts per stage; record actual skill load/route or failure (do not claim from description-only synthetic list). — **Done:** `evidence/live/harness-2026-12-23.md`: temp Ledgerly baseline `4174309` + kit payload, fresh temp home; `omp render-system` showed 8 model-invocable kit skills; Session B observed `read skill://grilling` and grilling round-based questions; Session A direct "pipeline steps" prompt read no skill (recorded honestly); 9 `disable-model-invocation` skills on disk; limits: single model, one prompt pair, no outcome-lift claim.
- [x] Task-level outcome A/B preregistered on Ledgerly baseline copies: 2 bounded tasks (e.g., task 1 implement CSV service+CLI from request; task 2 implement CSV HTTP+UI or a genuine bounded baseline task), 2 arms (kit payload/pipeline vs plain control), 3 trials each, same model/prompt/time/tool limits; hidden deterministic tests + blind fresh grader; record pass rate/test results/lift/failures/limits, including honest null/negative result. No cherry-picking, no post-hoc task swaps. — **Done, null result:** `evidence/live/ab-2026-12-23.md`: 2 preregistered tasks × 2 arms × 3 trials = 12 runs on `opencode-go/deepseek-v4.1-flash`; all exit 0; control 6/6 vs kit 6/6; hidden 30/30 vs 30/30; **lift 0.0 pp** (ceiling effect); no `skill://` reads in kit task runs; median 46s control vs 52s kit (descriptive); limits small tasks/single model. Also second-model subset `results-live-copilot-gpt-4o-mini-2026-12-23.md`: 24 calls, 11/12 cases ≥0.5, 18/24 correct, 2 parsed wrong, 4 unparseable, one 0/2.
- [x] Codex CLI check: install to temp home `--target codex`, attempt real invocation/skill visibility/`$skill` or menu behavior in isolated copy; record version/output/limits (Codex description-omission caveat documented). Do not install new tooling/packages; no remote calls beyond normal model use approved.
- [x] AntiGravity: only if an executable is present; otherwise record parked. — `antigravity`/`gemini` CLI absent; installer layout only; recorded parked in runtime evidence.
- [x] If paid approval is not granted, record explicit parked status (date/reason/approver) and make no live/outcome claims; Grade A then cannot rely on Eval realism. — Approval for the bounded live trigger eval was given; smoke + full run executed on the pinned model; other live items remain parked.
- [x] Evidence bundle under `evidence/live/` with raw outputs/transcripts/hashes; update `activeContext.md`/verification accordingly. — `evidence/live/results-live-2026-12-23.md` (raw results copy, sha256 `6db28b4a6bf4d31deaf4c98e9639dda155fec334280cb13c68a4a30be5e13bdb`), `evidence/live/summary.md` (command/times/exit/limits), `evidence/live-probe-2026-12-23.md` (feasibility/smoke/full-run notes); `activeContext.md`, `verification.md` R14 and `SESSION.md` updated.

**Status: round-2 evidence complete.** Full bounded live trigger eval: `python scripts/eval_skills.py --live --model opencode-go/deepseek-v4.1-flash --trials 3` in a temp copy, `omp/19.8.9`, 2026-12-23T03:29:43→03:41:10+08:00 (686.89s), exit 0, 68/68 cases ≥0.5, every case 3/3 (204/204 trials), 17 skills avg 1.00, no errors/timeouts (`evidence/live/`). Harness-level session observed `skill://grilling` loaded/followed (`evidence/live/harness-2026-12-23.md`). Task-level A/B 12 runs: 6/6 vs 6/6, **0.0 pp lift** ceiling, no skill reads in kit runs (`evidence/live/ab-2026-12-23.md`). Second-model subset `github-copilot/gpt-4o-mini`: 24 calls, 11/12 cases ≥0.5, 18/24 correct, 2 parsed wrong, 4 unparseable, one 0/2 (`evidence/live/results-live-copilot-gpt-4o-mini-2026-12-23.md`). Codex 0.130.0 checked but temp-home live skill load unobserved (403), AntiGravity CLI absent — parked; no multi-model task A/B.

---

## T07 — Kit honesty fixes + behavioral checks

**Blocked by:** T01 (adoption evidence); may run parallel with T02–T04; must finish before T06/T08
**Owned files:** kit `HANDOVER.md`, `memory-bank/activeContext.md`, `evals/README.md`, `scripts/verify.py`, `evals/outcome_cases.json`, possibly new tests/fixtures under `scripts/`/`evals/`/`tests` (kit) or docs; evidence
**Goal:** Fix stale claims and replace overclaimed text-presence checks with behavioral/consistency checks, each demonstrated red on old behavior.

Acceptance criteria:

- [x] **Historical T07 fix:** `HANDOVER.md` §8, `memory-bank/activeContext.md` and `evals/README.md` were corrected; outcome case list matches all 7 IDs in `outcome_cases.json`; consistency checks added that failed on old docs.
- [x] Add behavioral/consistency checks listed in plan §5/§10: relative link resolver; stale-claim detection; eval README/outcome ID parity; 17-skill inventory parity across install/MANIFEST/overrides/sources.lock/sources/evals; command→skill/script/template reference resolution; closure evidence parser; `render-command-skill.py` run for all 10 commands; payload script/wrapper completeness and execution.
- [x] Add negative/mutation tests: validator blank/placeholder/missing/plan-header/`--fix`; installer no-clobber/force guard/spaces; generator quote/newline/no-overwrite/force; static eval missing coverage/over-budget/duplicate/split/parity; sync tamper (lock body hash, wrong lock skill name, override mismatch); fake runtime probes (old Python, Store path, timeout, uv fallback, no runtime); fake-`omp` live runner (3 trials, results/errors, threshold, absent exit 3, missing/unparseable choice fails); missing outcome dependency exit 2; MANIFEST and `sources.lock.json` inventory-name mutations. — **Delivered as automated fixtures in `scripts/verify.py`:** verification category (`48`→`50` checks including validator `plan_header`/`--fix`, static-eval baseline + 5 mutation failures, missing-dependency exit 2, fake-`omp` live-runner mechanics, fake runtime probes), bundle category (MANIFEST name parity + mutated copy fails), supply-chain category (`sources.lock.json` name parity + lock-hash/wrong-name/override tamper failures). Manual fake-`omp` results remain in `evidence/runtime-2026-12-23.md` §6; automated fixture supersedes the mechanics claim.
- [x] For every new check guarding a bug, record the check failing on old tree/fixture (`red`) before the fix (`green`); no tautological/text-only assertions added as behavioral proof.
- [x] Run full kit gates after edits: `python scripts/verify.py` all categories + evals + current feature gates; `verify_feature.py 2026-12-22-mega-improvement`; `eval_skills.py --static`; `--outcome`; `sync-skills.py --check`; `validate_memory_bank.py .`; wrappers; record exact counts/outputs.
- [x] If new scripts are added to payload, update `PAYLOAD_SCRIPTS` and tests; keep docs claims aligned; commit (no push); update activeContext with next action.

**Status: done (F-01..F-07 fixes committed at `f57e8d5` and docs at `f686e4b`; re-review at `f686e4b` blocked on N-01..N-03, remediated at FIX_SHA2 `6a8064acf8cd785625d042db8362c7fbc7a8c2f2`; final re-review at `cd008aa` returned ready for external rating; R2 review fixes committed at commit C; re-review at commit D `8db2cd5` blocked on R2-07/R2-06/R2-08, fixed in frozen source commit E; release zip built from E committed tree with checksum/parity recorded in post-build commit F; new external re-rating deferred).** Evidence: `evidence/kit-fixes-2026-12-23.md` — files changed (`HANDOVER.md`, `memory-bank/activeContext.md`, `RATING.md`, `RATING-EVIDENCE.md`, `evals/README.md`, `README.md`, `README.payload.md`, `install.py`, `scripts/verify.py`, `scripts/eval_skills.py`, `memory-bank/projectbrief.md`, `memory-bank/master-plan.md`, `memory-bank/techContext.md`, plan/tickets/verification); red-before outputs on old tree `1b9afa1` (`docs` 59/4 fail, final `verify.py` `installer` 44/7 fail; intermediate 44/3 before verify-* checks), closure/mechanisms mutations, F-07 old live runner returning 0 with unparseable negative choices; mutation fixtures for MANIFEST/lock parity; green after fixes recorded in the evidence note (current `verify.py` 315/0, static 66/66, outcome 7/0/0, sync OK 17 skills/2 sources/17 overrides, bank 89/0); payload defect and generated `verify-*` exclusion red/green recorded; no new payload script names added to `PAYLOAD_SCRIPTS`; integration commit `feat: validate kit on real Ledgerly project and close E2E evidence` is reviewed in `evidence/kit-review-fresh.md` with re-reviews appended, N-01..N-03 remediation committed at `6a8064a`, R2 review fixes at commit C, and R2-07/R2-06/R2-08 fixes in frozen source commit E with checksum record in commit F.

---

## T08 — Kit closure, release, external fresh rating, conditional remote CI

**Blocked by:** T04, T05, T06, T07
**Owned files:** kit plan closure artifacts (new feature `verification.md`/`convergence.md`/`features.json`/tickets if created), `README.md`/`HANDOVER.md`/`RATING.md`/`RATING-EVIDENCE.md`/`CHANGELOG.md` after rating, release zip, `evidence/rater/*`, `SESSION.md`/logs; no code changes unless Verify finds defects (then fix with tests and re-freeze)
**Goal:** Close the kit work, rebuild the release with all new artifacts, obtain a truly fresh-context external rating, and conditionally run remote CI.

Acceptance criteria:

- [x] Fresh-context Verify reviewer (not author/self) reviews the frozen kit commit SHA; two-axis review + acceptance audit recorded; all P0/P1 findings fixed and re-verified; no open defects. — **Fresh review at `e23a5f1`** (`evidence/kit-review-fresh.md`, verdict `blocked`, F-01..F-07) fixed at `f57e8d5`/`f686e4b`; **re-review at `f686e4b`** blocked on N-01..N-03, remediated at FIX_SHA2 `6a8064a` with docs follow-up `cd008aa`; **final re-review at `cd008aa`** verdict **`ready for external rating`**; all findings resolved with no open defects.
- [x] Freeze rated SHA: commit all code/docs/evidence changes; record SHA, `git status` clean, and snapshot hash; create rater snapshot/evidence bundle (repo snapshot + Ledgerly snapshot/evidence summary; include test/command artifacts). — **Prior re-rating frozen at `4253dd7`** (recorded in `evidence/rater/raw-report-2026-12-23-rerating.md`); round-3 fixes and the final review append are committed in this frozen tree, which is the final source for the release archive. No future commit SHA is claimed.
- [x] Rater isolation: new external AI session/model with no prior context or authoring history; prompt includes only rubric weights, snapshot path, instruction to independently run commands in temp copies and score each criterion with evidence; does NOT include prior 85/B, our target, or our plan's self-assessment. Rater writes raw criterion table/total/findings/limits; preserve raw report unedited; verify rater transcript ran commands / inspection and did not merely quote docs. — **Done for first rating and re-rating:** `evidence/rater/raw-report-2026-12-23.md` on `f95dfe4` and `evidence/rater/raw-report-2026-12-23-rerating.md` on `4253dd7`; independent scores written before opening prior ratings (post-score comparison sections); commands run/inspection listed; preserved unedited; prompts/metadata preserved alongside.
- [x] Record rater model/harness/version/date/session and prompt path; if score >=90, all criterion floors met, and no P0 -> record Grade A and apply report accurately to `RATING.md`/`RATING-EVIDENCE.md` in a follow-up commit (rated SHA documented); if below or P0 open -> do not claim A, record gaps honestly. — **Current recorded 86.5/100 (B)** on `4253dd7`; no P0; criteria 14/13.5/17/13.5/8.5/8.5/8/3.5; gaps recorded; `RATING.md`/`RATING-EVIDENCE.md` updated with prior external 84.0/B (`f95dfe4`) and plain-agent 85/B (`25a8f63`) historical; no Grade A claim; round-3 fixes and final review append committed in this frozen tree. Rater audit trail: prompt `evidence/rater/prompt-2026-12-23-rerating.md`, metadata `evidence/rater/metadata-2026-12-23-rerating.md`, raw report sha256 `ec9f0974cb18e2f6ee06e99d8b4638268f2a3d4ee08cc1ce5b4936da952e9688`, session `external-rater-2` (new-context omp worker, `opencode-go/deepseek-v4.1-flash`, high effort, 2026-12-23); prior audit trail preserved.
- [x] Release zip built after final changes (including new plan/evidence/fixes, excluding `.git`/caches/temp/secrets), listing asserts new artifacts present, `unzip -t` + Python `zipfile.testzip` + sha256 recorded in SESSION/verification; zip checksum documented (archive cannot contain own hash). — **Current architecture (frozen round-3 tree; final review append committed):** the final release archive is built from this frozen commit tree via committed-tree export, excluding `.git`/caches/zips/temp/secrets; SHA-256/size/entries/files/`SKILL.md` count/`unzip -t`/`testzip`/0-diff parity are recorded in external sidecar `D:/Github/skills-2026-12-23.zip.sha256` outside the archive and reflected in the external prompt/report. The archive inspected by the 86.5 rater was an earlier build from source E and is historical/superseded (no old hash/size claimed as current); no in-repo checksum file is relied on (stale file retired); old `D:/Github/skills-2026-12-22.zip` untouched. Next step is a new external fresh-context rating.
- [x] Kit docs/claims updated only with actual evidence: README/HANDOVER/RATING-EVIDENCE/CHANGELOG reflect real runs, parked items explicitly marked, no stale pending claims; new behavioral checks pass; full kit gates + evals + sync + bank + wrappers green; `validate_memory_bank.py .` passes. — Round-3 fixes and the final review append are committed in this frozen tree: current rating 86.5/B at `4253dd7` recorded with rater prompt/metadata; stale current-state docs and old snapshots corrected/marked historical; current-state stale-claim checks and negative/allowed probes extended; final release archive built from this frozen commit tree with external sidecar; A/B/harness artifacts preserved under `evidence/live/artifacts/`; checks green counts in SESSION/evidence.
- [ ] Conditional remote CI: if Wed explicitly confirms push, push frozen commit/branch, wait for GitHub Actions matrix, record run IDs/jobs/conclusions (ubuntu/macos/windows incl. macOS Bash 3.2) and logs; fix defects with tests/re-run if needed. If confirmation is withheld, record `parked: remote CI not run (no push confirmation)` and make no remote CI claim. — **parked: remote CI not run (no push confirmation)**; no remote CI claim.
- [x] Final Learn closure: SESSION/log entry with `Verified` commands+results, final activeContext, new feature convergence/verification (if created), evidence index, and honest remaining gaps. — **Round-3 update:** SESSION/log/activeContext pointers updated for current 86.5/B at `4253dd7`; round-3 fixes and final review append committed in this frozen tree; final release archive built from this frozen commit tree with external sidecar; next step is a new external fresh-context rating; no Grade A claim.

**Round-3 status (2026-12-23):** T01-T07 complete; T06 includes harness-level session and task-level A/B (null lift 0.0 pp; raw artifacts preserved under `evidence/live/artifacts/` — 194 files, manifest/sha256, secret scan clean; limits recorded) plus second-model subset (18/24 correct, 2 parsed wrong, 4 unparseable, one 0/2); T08 fresh review chain closed at `cd008aa`; current external fresh-context re-rating **86.5/B** on `4253dd7` recorded (`evidence/rater/raw-report-2026-12-23-rerating.md`; prompt/metadata alongside), prior 84.0/B at `f95dfe4` and 85/B at `25a8f63` historical. Round-3 fixes and the final review append are committed in this frozen tree: stale current docs/snapshot labels corrected, A/B/harness raw artifacts preserved under `evidence/live/artifacts/` (194 files, manifest/sha256, secret scan clean; limits recorded), final release archive built from this frozen commit tree with external sidecar `D:/Github/skills-2026-12-23.zip.sha256` (outside archive), activeContext/SESSION pointers and stale-claim checks updated. Next step is a new external fresh-context rating; remote CI/push, macOS/Docker, Codex/AntiGravity and human manual checks parked. No Grade A claim.

---

## Frontier summary

1. T01 (adoption/setup/recover) is the only starter.
2. T02 (CSV Discover/Define/Plan) follows T01; T07 can run in parallel after T01.
3. T03 (CSV Build) follows T02; T04 (Verify/Converge/Learn/generator) follows T03.
4. T05 (cross-platform) follows T04; T06 (live/A-B/Codex) follows T04+T05+T07 (and paid approval).
5. T08 (closure/release/external rating + conditional remote CI) is last and depends on T04, T05, T06, T07.
