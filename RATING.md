# Rating: engineering skill pipeline

**Tree:** independent external fresh-context rating on frozen snapshot commit AB `ca02cf9209097beda0d08ddb42d4dd7b6764f48a` (upstream snapshot 2026-12-22); **rating date:** 2026-12-23.
**Rated commit:** `ca02cf9209097beda0d08ddb42d4dd7b6764f48a`
**Current headline:** **83.0 / 100 (B)**, confidence 0.80, external fresh-context verdict (session `external-rater-11`, one turn/144 records; independent table written before opening prior rating files). No Grade A claim.
**Recorded verdict:** `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/rater/raw-report-2026-12-23-final-verdict-6.md` (unedited; 24,419 B; sha256 `209049c55c9dc9eff2d18daa665f8f236b3666e48c73eae7115b51328b354453`); prompt/metadata `evidence/rater/prompt-2026-12-23-final-verdict-6.md` / `metadata-2026-12-23-final-verdict-6.md`.
**Historical ratings:** **87.5/B at Z `7e3bfa3824eed326d0a90701a65810a46822e161`** (rater-10; raw `raw-report-2026-12-23-final-verdict-5.md`, 33,258 B sha256 `43875817...`), **86.0/B at W `8b0644e4c36b2bbd1e4df3b60e2322a7278adbc4`** (rater-9; raw `raw-report-2026-12-23-final-verdict-4.md`, 25,711 B sha256 `d1f5da11...`), prior 88.5/B at T `00655c0`, 87.0/B at R `cd6f05b`, 85.0/B at P `aa19cf3`, 87.0/B at M `45fe1bc`, 85.5/B at K `ecff964`, 88.0/B, 86.5/B, 84.0/B, plain-agent 85/B are historical (`docs/rating-history.md`).

## Latest criteria (AB `ca02cf9`)

| Criterion | Weight | Score |
|---|---:|---:|
| Workflow architecture and artifact model | 15 | 12.5 |
| Install and distribution | 15 | 14.5 |
| Verification and evidence integrity | 20 | 17.5 |
| Skill quality and provenance | 15 | 13.5 |
| Context economy | 10 | 7.0 |
| Continuity and memory bank | 10 | 8.5 |
| Documentation honesty and maintainability | 10 | 7.0 |
| Eval realism | 5 | 2.5 |
| **Total** | **100** | **83.0** |

Arithmetic: 12.5 + 14.5 + 17.5 + 13.5 + 7.0 + 8.5 + 7.0 + 2.5 = **83.0**. Grade **B**; no P0 integrity defect; no fabricated evidence or parked item claimed verified.

Rater-11 reproduced on AB: `verify.py` **430/0**; docs 146/0; installer 68/0; real-project 23/0; feature 11/11 PASS; static 66/66; outcome 7/0/0; sync OK; bank 156/0; `bash -n` 6/6; `py_compile` OK; temp installer/payload smokes (all targets, payload 48/48 + 7/0/0 + bank 8/0, standalone project, no-clobber/force/dry-run/spaces, root/config/actual-home guards refused before writes, allowed home subdirs); archive AB integrity/729-file parity via external sidecar; raw live/table recomputation 0 mismatches; Ledgerly 60 tests/10 gates/48/48/7/0/0/bank 31/0, pack 28/28 normalized-content parity (24/28 raw-byte; 4 EOL-only).

**Findings (rater-11):** F1 Medium archive evidence named Z vs actual AB archive (fixed in current docs: AB source, Z historical; external sidecar authoritative); F2 Medium current plan lacked `convergence.md` (fixed: real `convergence.md`, closure/real-project require it); F3 Medium stale `techContext.md` claims (fixed: current raw-backed 8-skill real-menu/task A/B limits); F4 Medium `verify.py` monolith and stale `docs-trim` metrics (metrics refreshed; monolith residual); F5 Medium eval realism ceiling (open limit); F6 Low e2e summary W/86 text under historical banner (clarified historical); F7 Low AB vs Z rating boundary (current rating now explicitly AB; next external rating after final frozen commit); F8 Low repo/rating-loop bloat (residual); F9 Low traceability gates largely text assertions (residual); F10 Low runtime/live proofs inspected not re-executed (residual).

## Remaining gaps to A

1. **Remote CI and macOS runtime unexecuted.** CI matrix is statically checked; no remote run or macOS host. Real GNU Bash 3.2.57 and Docker Linux proofs are recorded; macOS/remote CI/push are parked.
2. **Eval realism remains ceiling-bound (2.5/5).** Real-menu 8 model-invocable skills, 32 cases: DeepSeek 32/32 cases/96/96 trials; GLM-5.4 32/32 cases/**95/96 trials**, one false-positive negative, 0 errors; copilot gpt-4o-mini provider-limited 27/32 cases/69/96 trials (27 token-limit failures); 9 manual-only skills excluded by `disable-model-invocation: true`; still synthetic 8-skill menu/single prompt. Task A/B 12 runs: 0.0 pp lift/0 skill reads. Skill-following A/B #1 (`skill-following-ab-2026-12-23.md`) null 0/3 vs 0/3; #2 (`skill-following-ab-2-2026-12-23.md`) primary 0/3 vs 3/3, full 0/3 vs 2/3, **caveat** bold-marker sensitivity ~+33 pp; single model/task/n=3; no general/task-outcome lift claim.
3. **Context economy residual (7.0/10).** Fast path is small and README/HANDOVER/RATING/RATING-EVIDENCE/activeContext targets are met; `verify.py` remains a large multi-thousand-line monolith, page/SESSION/log/review artifacts are dense, and 30 rater-loop files remain under in-tree audit history; current measured sizes live in `evidence/docs-trim-2026-12-23.md`.
4. **Verification sensor is a monolith.** `scripts/verify.py` remains a large lexical/regex sensor with hard-coded artifact constants; splitting it without losing behavioral coverage is open.
5. **Review chain and workflow exercise.** Review chain/appends: `evidence/kit-review-fresh.md`. `implement-spec` PASS on a temp Ledgerly clone (`evidence/implement-spec-2026-12-23.md`: T1→T2 fresh sessions, 44 tests, 46-46 contract, `check.py` OK; temp only, not production Ledgerly; tracker/PR/code-review skipped); preserved artifacts `evidence/implement-spec/` 38 files/678,598 B incl `MANIFEST.md` sha256 `9c2bee77...`.
6. **Provenance 17/17 commits/trees; 16/17 upstream-identical bodies.** `evidence/provenance-2026-12-23.md` + `evidence/hook-upstream-diff-2026-12-23.md`: 16 Matt skills online-verified; private `wedsamuel1230/hook` commit/root/folder tree verified via authenticated `gh`; `memory-bank-management` intentional local fork (6 shared content diffs, 17 CRLF/LF-only, local `LICENSE`/`agents/openai.yaml`, upstream 4 `.pyc`, both absent `templates.obsidian/`; `body_sha256` local snapshot; `sync-skills.py --check` offline/local-only; Option B in `NOTICE.md`/`MANIFEST.md`/`README.md`).

Resolved since baseline: uv/network bank validation, writing-plans optional, manifest hash, Ledgerly plan, real-menu/GLM/implement-spec/skill-following evidence, provenance/local fork, installer guards, aggregate note, archive wording, convergence closure and rater-11 doc fixes (`docs/evidence-history.md`).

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

- Current verdict: `evidence/rater/raw-report-2026-12-23-final-verdict-6.md` (+ prompt/metadata `final-verdict-6`; 24,419 B sha256 `209049c5...`). Historical verdicts under `evidence/rater/` and `docs/rating-history.md`.
- Evidence/history: `RATING-EVIDENCE.md`, `docs/{rating-history,evidence-history}.md`, `evidence/{provenance,hook-upstream-diff,bash32,docker,zip,kit-fixes,kit-review-fresh}-2026-12-23.md`, `evidence/implement-spec/`, `evidence/live/{skill-following-ab,skill-following-ab-2}-2026-12-23.md`, `evals/results-live-2026-12-23*.md`, `evals/results-live-2026-12-23.NOTE.md`, `evidence/docs-trim-2026-12-23.md`.
