# Rating: engineering skill pipeline

**Tree:** independent external fresh-context rating on frozen snapshot commit R `cd6f05b2af4e756bba2c5ae382244d5e8f006d6f` (upstream snapshot 2026-12-22); **rating date:** 2026-12-23
**Rated commit:** `cd6f05b2af4e756bba2c5ae382244d5e8f006d6f` (current independent external verdict; prior 85.0/B at P `aa19cf306ef78a8217a2805fe2585d3d33208992`, 87.0/B at M `45fe1bc51ee4d6998d0243859bbc9c95a97c89a8`, 85.5/B at K `ecff964681c5be5cd6f034bd7337085ad0d9b912`, 88.0/B at `eb5e88cd62ab65ee832e70de16daff6645282687`, 86.5/B at `4253dd70d087441b4318253f845d10e26ec9e3c2`, 84.0/B at `f95dfe460aecc50ee044761c4c6eebf243f2139c` and plain-agent 85/B at `25a8f632ac3a956fc700ca063d3651b5c371be40` are historical; see `docs/rating-history.md`)
**Primary method:** independent external fresh-context evaluation of the frozen snapshot; scores were formed and written before opening prior rating files.
**Current headline:** **87.0 / 100 (B)**, confidence high (~0.85), from the external fresh-context verdict on frozen snapshot R `cd6f05b2af4e756bba2c5ae382244d5e8f006d6f`.
**Recorded verdict:** `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/rater/raw-report-2026-12-23-final-verdict-2.md` (raw, unedited; sha256 `38046bd8e51cf4da28d458165b109503505220a03e34765854bd0a8a8b95d59f`), prompt/metadata `evidence/rater/{prompt,metadata}-2026-12-23-final-verdict-2.md` (session `external-rater-7`, `omp/19.8.9`, 2026-12-23; one turn, 107 records). R is the rated tree; the next external fresh-context rating follows this final frozen tree; no Grade A claim.

## Latest criteria (external fresh-context verdict, 2026-12-23 frozen snapshot R `cd6f05b`)

| Criterion | Weight | Score |
|---|---:|---:|
| Workflow architecture and artifact model | 15 | 13.5 |
| Install and distribution | 15 | 14.0 |
| Verification and evidence integrity | 20 | 17.5 |
| Skill quality and provenance | 15 | 13.5 |
| Context economy | 10 | 8.5 |
| Continuity and memory bank | 10 | 8.5 |
| Documentation honesty and maintainability | 10 | 8.0 |
| Eval realism | 5 | 3.5 |
| **Total** | **100** | **87.0** |

Arithmetic check: 13.5 + 14.0 + 17.5 + 13.5 + 8.5 + 8.5 + 8.0 + 3.5 = **87.0**. Grade **B**, confidence high (~0.85). Deciding criterion: Eval realism 3.5/5, reinforced by partial provenance 13.5/15 and documentation drift 8.0/10. No P0 integrity defect; no fabricated evidence, no parked item claimed verified.

Rater-7 reproduced on R: `verify.py` **342/0**; docs 96/0; feature 11/11; static 66/66; outcome 7/0/0; sync OK; bank 118/0; `bash -n` 5/5; `py_compile` OK; temp installer/payload smokes; archive/sidecar verified with 0 parity diffs (exact archive metadata lives in external sidecar `D:/Github/skills-2026-12-23.zip.sha256`, not in current docs).

Rater-7 findings: F-01 Medium stale internal archive docs vs rebuilt R archive (post-R round-8 fix uses generic sidecar wording and a verifier check); F-02 Low README project-target table conflated standalone and `--payload` command paths (post-R fix); F-03 sensor is a large lexical/regex monolith; F-04 provenance 16/17 online, `wedsamuel1230/hook` blocked; F-05 implement-spec exercise is temp-clone only; F-06 eval realism remains synthetic-menu/single-prompt and A/B is at ceiling; F-07 parked surfaces are honestly labelled. Details: `RATING-EVIDENCE.md`, `evidence/kit-fixes-2026-12-23.md`.

## Remaining gaps to A

1. **Remote CI and macOS runtime unexecuted; Docker/Bash 3.2 proofs recorded.** The ubuntu/macos/windows matrix is statically checked but has not run remotely; no macOS host exists. Real GNU Bash 3.2.57 and Docker Linux proofs are recorded; macOS and remote CI are parked.
2. **Eval realism remains ceiling-bound (3.5/5).** Real-menu run: 8 model-invocable skills, 32/32 cases ≥0.5, 96/96 trials on `opencode-go/deepseek-v4.1-flash`; second strong model `opencode-go/glm-5.4` 32/32 cases, **95/96 trials**, 0 errors, one false-positive negative (`memory-bank-management-neg-en-train` trial 3; skill 0.92, other 7 skills 1.00); 36 manual-only cases skipped for 9 `disable-model-invocation: true` skills; `github-copilot/gpt-4o-mini` provider-limited (27/32 cases, 69/96 trials, 27 token-limit failures); still synthetic 8-skill menu/single prompt; task A/B 12 runs 0.0 pp lift/0 skill reads in kit runs; no clean capability claim.
3. **Context economy residual (8.5/10).** Rater-7 measured terse activeContext/README/RATING/RATING-EVIDENCE and the `docs/` history split; `SESSION.md` is append-only and remains large; page remains large; post-round-8 metrics are in `evidence/docs-trim-2026-12-23.md`.
4. **Verification sensor is a monolith.** `scripts/verify.py` is ~4.3k lines with many lexical/regex checks and fixtures; stale-claim detection is heuristic despite adversarial probes. Splitting it without behavior change remains open.
5. **Review chain and next step.** Review chain/appends are in `evidence/kit-review-fresh.md`; R is the frozen tree rated 87.0/B by rater-7. Final release archive is built from this final frozen commit tree with external sidecar `D:/Github/skills-2026-12-23.zip.sha256`; sha256/size/entries/integrity/parity are recorded there. Next step is a new external fresh-context rating after the final frozen tree; no Grade A claim. Round-7 `implement-spec` PASS on a temp Ledgerly clone (`evidence/implement-spec-2026-12-23.md`: T1→T2 fresh sessions, 44 tests, 46/46 contract, `check.py` OK) closes that exercise gap on a temp clone, not production Ledgerly; tracker/PR/code-review-agent steps skipped.
6. **Provenance is partially independently verified.** `evidence/provenance-2026-12-23.md`: `mattpocock/skills` pinned commit online HTTP 200, 16/16 trees + 16/16 bodies match `sources.lock.json`, local 17/17 bodies match; `wedsamuel1230/hook` `7c437cee...` private/404/auth-blocked (1/17 credentialed). No full provider-independent claim; descriptions/triggers authored by the same effort, skill quality inherited upstream.

Resolved since baseline: `uv`/network bank-validation dependency (stdlib `validate_memory_bank.py`), optional `writing-plans` out of the bundle, manifest hash (`bdb2714f...`; 194 files), Ledgerly `49c3cc0` plan correction, real-menu evidence, F-07/F-08 wording, GLM full real-menu (two strong models 32/32 cases), `implement-spec` temp-clone exercise, and post-R round-8 archive-doc/project-table fixes (not self-scored).

## Path to A and S

| Priority | Action | Dimension |
|---|---|---|
| P0 | New external fresh-context rating after this final frozen tree + external sidecar; no Grade A claim | Verification / Evidence |
| P0 | Run CI matrix green on a real remote (ubuntu/macos/windows) with recorded run IDs; macOS runtime needs a real host | Verification / Evidence |
| P0 | Extend task A/B beyond the ceiling-effect pair and synthetic single-prompt menu (two strong models now 32/32 real-menu cases); seek real task-level lift | Eval realism |
| P1 | Run live Codex/AntiGravity runtime checks; keep stale-claim checks current; split sensor where practical | Verification / Honesty |
| P2 | Rebuild/verify archive from next frozen commit + external sidecar; keep all old archive metadata historical/superseded | Maintenance |

[INFERENCE] Closing P0 items should move the tree toward A; that is a projection, not a measurement. No A or S grade is claimed.

**S grade** is not a higher self-score. It requires 92+ from a fresh agent; five consecutive sessions with zero skipped verification rows; CI green for 30 days; one-command install verified on two harnesses by another agent; one ticket completed by another agent without help; and the behavioural eval passing on a pinned harness.

Historical ratings and the method rubric are in `docs/rating-history.md`; full historical evidence/review chain in `docs/evidence-history.md`.

## Sources

- Current external verdict (87.0/B at R `cd6f05b`): `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/rater/raw-report-2026-12-23-final-verdict-2.md` (prompt/metadata `prompt-2026-12-23-final-verdict-2.md`/`metadata-2026-12-23-final-verdict-2.md`; sha256 `38046bd8...`).
- Prior verdicts: `evidence/rater/raw-report-2026-12-23-{verdict-final,final-verdict,verdict,final,rerating,}.md` (prompt/metadata alongside; historical).
- Ship evidence/history: `RATING-EVIDENCE.md`, `docs/{evidence-history,rating-history}.md`, `evidence/{bash32,docker,provenance,zip,kit-fixes,kit-review-fresh}-2026-12-23.md`, `evals/results-live-2026-12-23*.md`, `memory-bank/plans/2026-11-30-skill-pipeline/research/`.
