# Rating: engineering skill pipeline

**Tree:** independent external fresh-context rating on frozen snapshot commit W `8b0644e4c36b2bbd1e4df3b60e2322a7278adbc4` (upstream snapshot 2026-12-22); **rating date:** 2026-12-23. W is the rated tree; next external rating follows the final frozen commit.
**Rated commit:** `8b0644e4c36b2bbd1e4df3b60e2322a7278adbc4`
**Current headline:** **86.0 / 100 (B)**, confidence high (~0.85), external fresh-context verdict (session `external-rater-9`, `omp/19.8.9`, one turn/145 records; scores formed before opening prior rating files). No Grade A claim.
**Recorded verdict:** `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/rater/raw-report-2026-12-23-final-verdict-4.md` (unedited; 25,711 B; sha256 `d1f5da11efdcaa0b399a791ed811f98d191172bbf3e593161b4c360c1f971d2d`); prompt/metadata `evidence/rater/{prompt,metadata}-2026-12-23-final-verdict-4.md`.
**Historical ratings:** prior 88.5/B at T `00655c0`, 87.0/B at R `cd6f05b`, 85.0/B at P `aa19cf3`, 87.0/B at M `45fe1bc`, 85.5/B at K `ecff964`, 88.0/B, 86.5/B, 84.0/B, plain-agent 85/B are historical (`docs/rating-history.md`).

## Latest criteria (W `8b0644e`)

| Criterion | Weight | Score |
|---|---:|---:|
| Workflow architecture and artifact model | 15 | 14.0 |
| Install and distribution | 15 | 13.5 |
| Verification and evidence integrity | 20 | 17.0 |
| Skill quality and provenance | 15 | 13.5 |
| Context economy | 10 | 8.0 |
| Continuity and memory bank | 10 | 8.5 |
| Documentation honesty and maintainability | 10 | 8.0 |
| Eval realism | 5 | 3.5 |
| **Total** | **100** | **86.0** |

Arithmetic: 14.0 + 13.5 + 17.0 + 13.5 + 8.0 + 8.5 + 8.0 + 3.5 = **86.0**. Grade **B**; no P0 integrity defect; no fabricated evidence or parked item claimed verified.

Rater-9 reproduced on W: `verify.py` **378/0**; docs 131/0; feature 11/11; static 66/66; outcome 7/0/0; sync OK; bank 149/0; `bash -n` 5/5; `py_compile` OK; temp installer/payload smokes; archive W parity via external sidecar; raw live/table re-parsing; Ledgerly 60 tests/10 gates/48/48/7/0/0/bank 31/0, pack 28/28 normalized-content parity (24/28 raw-byte; 4 EOL-only). Post-W fixes are in this tree after W and not in W; final post-W fixes are in the current frozen tree.

**Findings:** F4-01 Low–Medium first-write installer guard (fixed post-W: explicit `--dest`/`--commands`/`--payload` resolving to filesystem roots or both configured and actual OS home directories (`HOME`/`USERPROFILE`/`Path.home`) is refused before writing; legitimate subdirectories under home allowed). F4-02 Low stale `SESSION-INDEX.md` pointer (fixed to W 86.0/B, `final-verdict-4`). F4-03 Low stale `e2e/ledgerly-summary.md` current 87/M and provenance partial 16/17 (fixed to W 86.0/B and 17/17 commits/trees verified, 16/17 upstream-identical bodies, hook intentional local fork). F4-04 Medium `verify.py` monolith (open). F4-05 Low–Medium docs/context regrowth (re-trimmed; residual open). F4-06 Low eval realism ceiling (open). F4-07 Low online/Docker/Bash evidence inspected but not re-executed. F4-08 Info rater test hygiene. Details: `RATING-EVIDENCE.md`, `evidence/docs-trim-2026-12-23.md`.

## Remaining gaps to A

1. **Remote CI and macOS runtime unexecuted.** CI matrix is statically checked; no remote run or macOS host. Real GNU Bash 3.2.57 and Docker Linux proofs are recorded; macOS/remote CI/push are parked.
2. **Eval realism remains ceiling-bound (3.5/5).** Real-menu 8 model-invocable skills, 32 cases: DeepSeek 32/32 cases/96/96 trials; GLM-5.4 32/32 cases/**95/96 trials**, one false-positive negative, 0 errors; copilot gpt-4o-mini provider-limited 27/32 cases/69/96 trials (27 token-limit failures); 9 manual-only skills excluded by `disable-model-invocation: true`; still synthetic 8-skill menu/single prompt. Task A/B 12 runs: 0.0 pp lift/0 skill reads. Skill-following A/B #1 (`skill-following-ab-2026-12-23.md`) null 0/3 vs 0/3 (0.0 lift; rubric unchanged; single model/n=3/structural regex; kit `skill://grilling` vs bundled control `skill://grill-me`). Follow-up 2 (`skill-following-ab-2-2026-12-23.md`): primary 0/3 vs 3/3 (+100 pp), full 0/3 vs 2/3 (+66.7 pp), **caveat** bold-numbered control questions not matched by pre-registered regex give post-hoc sensitivity ~2/3 control (~+33 pp), not primary grade; no general/task-outcome lift claim.
3. **Context economy residual (8.0/10).** Rater-9 measured activeContext ~6.5 KB and README ~16 KB before this round's trim; targets restored (activeContext <=2 KB/25 lines, README <=11 KB, HANDOVER <=8 KB, RATING/RATING-EVIDENCE <=8 KB) with history moved to `docs/rating-history.md`/`docs/evidence-history.md`; plan/verification/SESSION/page remain dense; no fresh-context re-measurement.
4. **Verification sensor is a monolith.** `scripts/verify.py` is ~200 KB/~5k lines with lexical/regex checks and hard-coded artifact constants; stale-claim detection is heuristic despite probes. Splitting it without behavior change remains open.
5. **Review chain and workflow exercise.** Review chain/appends: `evidence/kit-review-fresh.md`. `implement-spec` PASS on a temp Ledgerly clone (`evidence/implement-spec-2026-12-23.md`: T1→T2 fresh sessions, 44 tests, 46-46 contract, `check.py` OK; temp only, not production Ledgerly; tracker/PR/code-review skipped); preserved artifacts `evidence/implement-spec/` 38 files/678,598 B incl `MANIFEST.md` sha256 `9c2bee77...`.
6. **Provenance 17/17 commits/trees; 16/17 upstream-identical bodies.** `evidence/provenance-2026-12-23.md` + `evidence/hook-upstream-diff-2026-12-23.md`: 16 Matt skills online-verified (16/16 trees/bodies); private `wedsamuel1230/hook` commit/root/folder tree verified via authenticated `gh` (no credentials recorded); `memory-bank-management` intentional local fork (6 shared content diffs, 17 CRLF/LF-only, local `LICENSE`/`agents/openai.yaml`, upstream 4 `.pyc`, both absent `templates.obsidian/`; `body_sha256` local snapshot; `sync-skills.py --check` offline/local-only; Option B in `NOTICE.md`/`MANIFEST.md`/`README.md`).

Resolved since baseline: uv/network bank validation, optional writing-plans out of bundle, manifest hash, Ledgerly plan correction, real-menu evidence, harness/date/archive wording, GLM full real-menu, implement-spec temp exercise + artifacts, skill-following A/B #1/#2 with caveats, provenance 17/17 commits/trees + hook fork, installer guard and stale pointer/docs fixes.

## Path to A and S

| Priority | Action | Dimension |
|---|---|---|
| P0 | New external fresh-context rating after final frozen commit + external sidecar; no Grade A claim | Verification / Evidence |
| P0 | Run CI matrix green on a real remote (ubuntu/macos/windows) with recorded IDs; macOS runtime needs a real host | Verification / Evidence |
| P0 | Extend task A/B beyond the ceiling pair/synthetic single-prompt menu; seek real task-level lift | Eval realism |
| P1 | Run live Codex/AntiGravity runtime checks; split `verify.py` and keep stale checks current | Verification / Honesty |
| P2 | Rebuild/verify archive from next frozen commit + sidecar; keep old metadata historical | Maintenance |

[INFERENCE] Closing P0 items should move the tree toward A; that is a projection, not a measurement. No A or S grade is claimed. **S grade** requires 92+ from a fresh agent, five consecutive sessions with zero skipped verification rows, CI green for 30 days, one-command install verified on two harnesses by another agent, one ticket completed by another agent without help, and the behavioural eval passing on a pinned harness.

## Sources

- Current verdict: `evidence/rater/raw-report-2026-12-23-final-verdict-4.md` (+ prompt/metadata `final-verdict-4`; 25,711 B sha256 `d1f5da11...`). Prior verdicts historical under `evidence/rater/` and `docs/rating-history.md`.
- Evidence/history: `RATING-EVIDENCE.md`, `docs/{rating-history,evidence-history}.md`, `evidence/{provenance,hook-upstream-diff,bash32,docker,zip,kit-fixes,kit-review-fresh}-2026-12-23.md`, `evidence/implement-spec/`, `evidence/live/{skill-following-ab,skill-following-ab-2}-2026-12-23.md`, `evals/results-live-2026-12-23*.md`, `evidence/docs-trim-2026-12-23.md`.
