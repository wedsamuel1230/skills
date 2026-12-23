# Rating: engineering skill pipeline

**Tree:** independent external fresh-context rating on frozen snapshot commit T `00655c01ae657267f1864c98f11d1e4e5fcc29c0` (upstream snapshot 2026-12-22); **rating date:** 2026-12-23
**Rated commit:** `00655c01ae657267f1864c98f11d1e4e5fcc29c0` (current independent external verdict; prior 87.0/B at R `cd6f05b2af4e756bba2c5ae382244d5e8f006d6f`, 85.0/B at P `aa19cf306ef78a8217a2805fe2585d3d33208992`, 87.0/B at M `45fe1bc51ee4d6998d0243859bbc9c95a97c89a8`, 85.5/B at K `ecff964681c5be5cd6f034bd7337085ad0d9b912`, 88.0/B at `eb5e88cd62ab65ee832e70de16daff6645282687`, 86.5/B at `4253dd70d087441b4318253f845d10e26ec9e3c2`, 84.0/B at `f95dfe460aecc50ee044761c4c6eebf243f2139c` and plain-agent 85/B at `25a8f632ac3a956fc700ca063d3651b5c371be40` are historical; see `docs/rating-history.md`)
**Primary method:** independent external fresh-context evaluation of the frozen snapshot; scores were formed and written before opening prior rating files.
**Current headline:** **88.5 / 100 (B)**, confidence high (~0.85), from the external fresh-context verdict on frozen snapshot T `00655c01ae657267f1864c98f11d1e4e5fcc29c0`.
**Recorded verdict:** `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/rater/raw-report-2026-12-23-final-verdict-3.md` (raw, unedited; 20,059 bytes; sha256 `5ec4d6aa897a1908354d36c46a4088494f075d08a37344cec43b9ad315ffbdf1`), prompt/metadata `evidence/rater/{prompt,metadata}-2026-12-23-final-verdict-3.md` (session `external-rater-8`, `omp/19.8.9`, 2026-12-23; one turn, 113 records). T is the rated tree; the next external fresh-context rating follows this final frozen tree; no Grade A claim.

## Latest criteria (external fresh-context verdict, 2026-12-23 frozen snapshot T `00655c0`)

| Criterion | Weight | Score |
|---|---:|---:|
| Workflow architecture and artifact model | 15 | 14.0 |
| Install and distribution | 15 | 14.0 |
| Verification and evidence integrity | 20 | 17.5 |
| Skill quality and provenance | 15 | 13.5 |
| Context economy | 10 | 8.5 |
| Continuity and memory bank | 10 | 9.0 |
| Documentation honesty and maintainability | 10 | 8.5 |
| Eval realism | 5 | 3.5 |
| **Total** | **100** | **88.5** |

Arithmetic check: 14.0 + 14.0 + 17.5 + 13.5 + 8.5 + 9.0 + 8.5 + 3.5 = **88.5**. Grade **B**, confidence high (~0.85). Deciding criterion: Verification/evidence integrity is strongest, while eval realism 3.5/5, upstream/trigger-only skill evidence 13.5/15, and verbose docs/sensor monolith (8.5/10) keep the tree at B. No P0 integrity defect; no fabricated evidence, no parked item claimed verified.

Rater-8 reproduced on T: `verify.py` **356/0**; docs 109/0; feature 11/11; static 66/66; outcome 7/0/0; sync OK; bank 130/0; `bash -n` 5/5; `py_compile` OK; temp installer/payload smokes; archive/sidecar verified with 0 parity diffs (exact archive metadata lives in external sidecar `D:/Github/skills-2026-12-23.zip.sha256`, not in current docs).

Rater-8 findings: R8-02 Low stale `kit-fixes` "current" gate counts (post-T round-9 fix changes it to a generic pointer to current run/SESSION); R8-03 Low loose harness bullet wording (post-T round-9 fix); R8-04 Low sensor monolith; R8-05 Low provenance gap (post-T resolved: 17/17 commits/trees verified; 16/17 upstream-identical bodies; hook intentional local fork documented); R8-06 Low eval realism ceiling/null skill-following; R8-07 Low implement-spec temp-only sessions (artifacts now preserved under `evidence/implement-spec/`; exercise still temp-clone bounded); R8-08 Low residual doc verbosity; R8-09 Info Ledgerly pack parity. Details: `RATING-EVIDENCE.md`, `evidence/kit-fixes-2026-12-23.md`.

## Remaining gaps to A

1. **Remote CI and macOS runtime unexecuted; Docker/Bash 3.2 proofs recorded.** The ubuntu/macos/windows matrix is statically checked but has not run remotely; no macOS host exists. Real GNU Bash 3.2.57 and Docker Linux proofs are recorded; macOS and remote CI are parked.
2. **Eval realism remains ceiling-bound (3.5/5).** Real-menu run: 8 model-invocable skills, 32/32 cases ≥0.5, 96/96 trials on `opencode-go/deepseek-v4.1-flash`; `opencode-go/glm-5.4` 32/32 cases, **95/96 trials**, 0 errors, one false-positive negative (`memory-bank-management-neg-en-train` trial 3; skill 0.92, other 7 skills 1.00); 36 manual-only cases skipped for 9 `disable-model-invocation: true` skills; `github-copilot/gpt-4o-mini` provider-limited (27/32 cases, 69/96 trials, 27 token-limit failures); still synthetic 8-skill menu/single prompt; task A/B 12 runs 0.0 pp lift/0 skill reads in kit runs; first skill-following A/B old rubric overall null 0/3 vs 0/3; follow-up 2 pre-registered primary 0/3 vs 3/3 (+100 pp), full 0/3 vs 2/3 (+66.7 pp), but caveat: control-t1/t3 wrote 10/9 bold-numbered questions not matched by the pre-registered marker regex; post-hoc descriptive sensitivity ~2/3 control (~+33 pp), not primary grade; single model/task/n=3; no general or task-outcome lift claim.
3. **Context economy residual (8.5/10).** Terse activeContext/SESSION-INDEX and docs history split are in place, but README/HANDOVER/RATING/RATING-EVIDENCE and plan/verification/risks/tickets remain dense and repetitive; `SESSION.md`/daily log remain append-only; page remains large; current metrics are in `evidence/docs-trim-2026-12-23.md`.
4. **Verification sensor is a monolith.** `scripts/verify.py` is ~4.5k lines with lexical/regex checks and fixtures; stale-claim detection is heuristic despite adversarial probes. Splitting it without behavior change remains open.
5. **Review chain and next step.** Review chain/appends are in `evidence/kit-review-fresh.md`; T is the frozen tree rated 88.5/B by rater-8. Final release archive is built from this final frozen commit tree with external sidecar `D:/Github/skills-2026-12-23.zip.sha256`; sha256/size/entries/integrity/parity live in the sidecar. Next step is a new external fresh-context rating after the final frozen tree; no Grade A claim. Round-7 `implement-spec` PASS on a temp Ledgerly clone (`evidence/implement-spec-2026-12-23.md`: T1→T2 fresh sessions, 44 tests, 46/46 contract, `check.py` OK; temp only, not production Ledgerly; tracker/PR/code-review-agent skipped); 37 artifacts + MANIFEST preserved under `evidence/implement-spec/` (38 files/678,864 B incl raw sessions/prompts/patches/tests).
6. **Provenance verified for 17/17 commits/trees; upstream body identity 16/17.** `evidence/provenance-2026-12-23.md` + `evidence/hook-upstream-diff-2026-12-23.md`: `mattpocock/skills` pinned commit online HTTP 200, 16/16 trees + 16/16 bodies match lock, local 16 Matt bodies match; `wedsamuel1230/hook` `7c437cee...` private repo commit/root tree/folder tree verified via existing authenticated `gh` (no credentials recorded), but local `memory-bank-management` is an intentional local fork: 6 shared content diffs, 17 CRLF/LF-only diffs, local preserved `LICENSE`/`agents/openai.yaml`, upstream 4 committed `.pyc`, both absent `templates.obsidian/`; `body_sha256` is local-snapshot hash and `sync-skills.py --check` is offline/local-only; Option B documented in NOTICE/MANIFEST/README. No full provider-independent claim; descriptions/triggers authored by same effort, skill quality inherited upstream.

Resolved since baseline: `uv`/network bank-validation dependency (stdlib `validate_memory_bank.py`), optional `writing-plans` out of the bundle, manifest hash (`dba1a591...`; 194 files), Ledgerly `49c3cc0` plan correction, real-menu evidence, F-07/F-08/R8-03 wording, GLM full real-menu, `implement-spec` temp-clone exercise + preserved artifacts (`evidence/implement-spec/`, 38 files/678,864 B), round-8 archive-doc/project-table fixes, skill-following A/B artifact integration (post-R, in T; not self-scored), provenance verified 17/17 commits/trees with hook local fork documented (16/17 upstream-identical bodies; post-T evidence), and skill-following follow-up 2 with primary + caveat/sensitivity recorded (post-T; no rating change).

## Path to A and S

| Priority | Action | Dimension |
|---|---|---|
| P0 | New external fresh-context rating after this final frozen tree + external sidecar; no Grade A claim | Verification / Evidence |
| P0 | Run CI matrix green on a real remote (ubuntu/macos/windows) with recorded run IDs; macOS runtime needs a real host | Verification / Evidence |
| P0 | Extend task A/B beyond the ceiling-effect pair and synthetic single-prompt menu; seek real task-level lift | Eval realism |
| P1 | Run live Codex/AntiGravity runtime checks; keep stale-claim checks current; split sensor where practical | Verification / Honesty |
| P2 | Rebuild/verify archive from next frozen commit + external sidecar; keep all old archive metadata historical/superseded | Maintenance |

[INFERENCE] Closing P0 items should move the tree toward A; that is a projection, not a measurement. No A or S grade is claimed.

**S grade** is not a higher self-score. It requires 92+ from a fresh agent; five consecutive sessions with zero skipped verification rows; CI green for 30 days; one-command install verified on two harnesses by another agent; one ticket completed by another agent without help; and the behavioural eval passing on a pinned harness.

Historical ratings and the method rubric are in `docs/rating-history.md`; full historical evidence/review chain in `docs/evidence-history.md`.

## Sources

- Current external verdict (88.5/B at T `00655c0`): `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/rater/raw-report-2026-12-23-final-verdict-3.md` (prompt/metadata `prompt-2026-12-23-final-verdict-3.md`/`metadata-2026-12-23-final-verdict-3.md`; sha256 `5ec4d6aa...`).
- Prior verdicts: `evidence/rater/raw-report-2026-12-23-{final-verdict-2,final-verdict,verdict-final,final,rerating,}.md` (prompt/metadata alongside; historical).
- Ship evidence/history: `RATING-EVIDENCE.md`, `docs/{evidence-history,rating-history}.md`, `evidence/{bash32,docker,provenance,hook-upstream-diff,zip,kit-fixes,kit-review-fresh}-2026-12-23.md`, `evidence/implement-spec/` (38 files/678,864 B; report `implement-spec-2026-12-23.md`), `evidence/live/skill-following-ab-2-2026-12-23.md` + `evidence/live/skill-following-2/` (89 files/1,123,209 B), `evals/results-live-2026-12-23*.md`, `memory-bank/plans/2026-11-30-skill-pipeline/research/`.
