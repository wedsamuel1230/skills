# Rating: engineering skill pipeline

**Tree:** independent external fresh-context rating on frozen snapshot commit Z `7e3bfa3824eed326d0a90701a65810a46822e161` (upstream snapshot 2026-12-22); **rating date:** 2026-12-23.
**Rated commit:** `7e3bfa3824eed326d0a90701a65810a46822e161`
**Current headline:** **87.5 / 100 (B)**, confidence 0.82 (high-moderate), external fresh-context verdict (session `external-rater-10`, one turn/202 records; independent table written before opening prior rating files). No Grade A claim.
**Recorded verdict:** `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/rater/raw-report-2026-12-23-final-verdict-5.md` (unedited; 33,258 B; sha256 `43875817cccc2665d85c117ea50c9d603a1fbd23b67af62fb5e75f0900da81ba`); prompt/metadata `evidence/rater/prompt-2026-12-23-final-verdict-5.md` / `metadata-2026-12-23-final-verdict-5.md`.
**Historical ratings:** **86.0/B at W `8b0644e4c36b2bbd1e4df3b60e2322a7278adbc4`** (rater-9; raw `evidence/rater/raw-report-2026-12-23-final-verdict-4.md`, 25,711 B sha256 `d1f5da11...`), prior 88.5/B at T `00655c0`, 87.0/B at R `cd6f05b`, 85.0/B at P `aa19cf3`, 87.0/B at M `45fe1bc`, 85.5/B at K `ecff964`, 88.0/B, 86.5/B, 84.0/B, plain-agent 85/B are historical (`docs/rating-history.md`).

## Latest criteria (Z `7e3bfa3`)

| Criterion | Weight | Score |
|---|---:|---:|
| Workflow architecture and artifact model | 15 | 13.5 |
| Install and distribution | 15 | 14.0 |
| Verification and evidence integrity | 20 | 17.5 |
| Skill quality and provenance | 15 | 13.5 |
| Context economy | 10 | 8.0 |
| Continuity and memory bank | 10 | 9.0 |
| Documentation honesty and maintainability | 10 | 8.0 |
| Eval realism | 5 | 4.0 |
| **Total** | **100** | **87.5** |

Arithmetic: 13.5 + 14.0 + 17.5 + 13.5 + 8.0 + 9.0 + 8.0 + 4.0 = **87.5**. Grade **B**; no P0 integrity defect; no fabricated evidence or parked item claimed verified.

Rater-10 reproduced on Z: `verify.py` **396/0**; docs 138/0; feature 11/11 PASS; static 66/66; outcome 7/0/0; sync OK; bank 152/0; `bash -n` 6/6; `py_compile` OK; temp installer/payload smokes (all targets, payload 48/48 + 7/0/0 + bank 8/0, standalone project, no-clobber/force/dry-run/spaces, 11 dangerous destinations refused with 0 writes, allowed home subdirs); archive Z integrity/724-file parity via external sidecar; raw live/table recomputation 0 mismatches; Ledgerly 60 tests/10 gates/48/48/7/0/0/bank 31/0, pack 28/28 normalized-content parity (24/28 raw-byte; 4 EOL-only).

**Findings:** I-01 Low `verify.py` monolith and process-coupled brittle checks; I-02 Low context/doc duplication/density residual; I-03 Low eval realism ceiling; I-04 Low provenance 16/17 upstream-identical bodies, `memory-bank-management` intentional local fork; I-05 Low snapshot distinction (rater-10 recorded Z while prior recorded verdict was W; current record now 87.5/B at Z, historical 86.0/B at W kept); I-06 Low release archive carries evaluation/session history; I-07 Low aggregate-only historical `evals/results-live-2026-12-23.md` lacked inline superseded note (now annotated separately by `evals/results-live-2026-12-23.NOTE.md`; historical file untouched); I-08 Info archive metadata lives only in external sidecar; I-09 Info parked/unverified items.

## Remaining gaps to A

1. **Remote CI and macOS runtime unexecuted.** CI matrix is statically checked; no remote run or macOS host. Real GNU Bash 3.2.57 and Docker Linux proofs are recorded; macOS/remote CI/push are parked.
2. **Eval realism remains ceiling-bound (4.0/5).** Real-menu 8 model-invocable skills, 32 cases: DeepSeek 32/32 cases/96/96 trials; GLM-5.4 32/32 cases/**95/96 trials**, one false-positive negative, 0 errors; copilot gpt-4o-mini provider-limited 27/32 cases/69/96 trials (27 token-limit failures); 9 manual-only skills excluded by `disable-model-invocation: true`; still synthetic 8-skill menu/single prompt. Task A/B 12 runs: 0.0 pp lift/0 skill reads. Skill-following A/B #1 (`skill-following-ab-2026-12-23.md`) null 0/3 vs 0/3; #2 (`skill-following-ab-2-2026-12-23.md`) primary 0/3 vs 3/3, full 0/3 vs 2/3, **caveat** bold-marker sensitivity ~+33 pp; single model/task/n=3; no general/task-outcome lift claim.
3. **Context economy residual (8.0/10).** Fast path is small and README/HANDOVER/RATING/RATING-EVIDENCE/activeContext targets are met; `verify.py` is 216 KB/5,357 lines, page 207 KB, review chain 164 KB, SESSION 66 KB and daily log 59 KB; duplicated evidence narrative remains dense.
4. **Verification sensor is a monolith.** `scripts/verify.py` remains ~216 KB/~5.4k lines with lexical/regex checks and hard-coded artifact constants; splitting it without losing behavioral coverage is open.
5. **Review chain and workflow exercise.** Review chain/appends: `evidence/kit-review-fresh.md`. `implement-spec` PASS on a temp Ledgerly clone (`evidence/implement-spec-2026-12-23.md`: T1→T2 fresh sessions, 44 tests, 46-46 contract, `check.py` OK; temp only, not production Ledgerly; tracker/PR/code-review skipped); preserved artifacts `evidence/implement-spec/` 38 files/678,598 B incl `MANIFEST.md` sha256 `9c2bee77...`.
6. **Provenance 17/17 commits/trees; 16/17 upstream-identical bodies.** `evidence/provenance-2026-12-23.md` + `evidence/hook-upstream-diff-2026-12-23.md`: 16 Matt skills online-verified; private `wedsamuel1230/hook` commit/root/folder tree verified via authenticated `gh`; `memory-bank-management` intentional local fork (6 shared content diffs, 17 CRLF/LF-only, local `LICENSE`/`agents/openai.yaml`, upstream 4 `.pyc`, both absent `templates.obsidian/`; `body_sha256` local snapshot; `sync-skills.py --check` offline/local-only; Option B in `NOTICE.md`/`MANIFEST.md`/`README.md`).

Resolved since baseline: uv/network bank validation, optional writing-plans out of bundle, manifest hash, Ledgerly plan correction, real-menu evidence, harness/date/archive wording, GLM full real-menu, implement-spec temp exercise + artifacts, skill-following A/B #1/#2 with caveats, provenance 17/17 commits/trees + hook fork, installer guard, stale pointer/docs fixes, aggregate-only historical note, and archive sidecar wording.

## Path to A and S

| Priority | Action | Dimension |
|---|---|---|
| P0 | New external fresh-context rating after final frozen commit; external sidecar stays authoritative; no Grade A claim | Verification / Evidence |
| P0 | Run CI matrix green on a real remote (ubuntu/macos/windows) with recorded IDs; macOS runtime needs a real host | Verification / Evidence |
| P0 | Extend task A/B beyond the ceiling pair/synthetic single-prompt menu; seek real task-level lift | Eval realism |
| P1 | Run live Codex/AntiGravity runtime checks; split `verify.py` and keep stale checks current | Verification / Honesty |
| P2 | Keep archive metadata external/generic in current docs; old metadata historical | Maintenance |

[INFERENCE] Closing P0 items should move the tree toward A; that is a projection, not a measurement. No A or S grade is claimed. **S grade** requires 92+ from a fresh agent, five consecutive sessions with zero skipped verification rows, CI green for 30 days, one-command install verified on two harnesses by another agent, one ticket completed by another agent without help, and the behavioural eval passing on a pinned harness.

## Sources

- Current verdict: `evidence/rater/raw-report-2026-12-23-final-verdict-5.md` (+ prompt/metadata `final-verdict-5`; 33,258 B sha256 `43875817...`). Prior verdicts historical under `evidence/rater/` and `docs/rating-history.md`.
- Evidence/history: `RATING-EVIDENCE.md`, `docs/{rating-history,evidence-history}.md`, `evidence/{provenance,hook-upstream-diff,bash32,docker,zip,kit-fixes,kit-review-fresh}-2026-12-23.md`, `evidence/implement-spec/`, `evidence/live/{skill-following-ab,skill-following-ab-2}-2026-12-23.md`, `evals/results-live-2026-12-23*.md`, `evals/results-live-2026-12-23.NOTE.md`, `evidence/docs-trim-2026-12-23.md`.
