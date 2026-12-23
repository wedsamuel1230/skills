# Rating: engineering skill pipeline

**Tree:** independent external fresh-context rating on frozen snapshot commit P `aa19cf306ef78a8217a2805fe2585d3d33208992` (upstream snapshot 2026-12-22); **rating date:** 2026-12-23
**Rated commit:** `aa19cf306ef78a8217a2805fe2585d3d33208992` (current independent external verdict; P is the rated tree; earlier ratings are historical — 87.0/B at M `45fe1bc`, 85.5/B at K `ecff964`, 88.0/B at `eb5e88c`, 86.5/B at `4253dd7`, 84.0/B at `f95dfe4`, plain-agent 85/B at `25a8f63`; see `docs/rating-history.md`)
**Primary method:** independent external fresh-context evaluation of the frozen snapshot; scores were formed and written before opening prior rating files.
**Current headline:** **85.0 / 100 (B)**, confidence high (~0.85), from the external fresh-context verdict on frozen snapshot P `aa19cf306ef78a8217a2805fe2585d3d33208992`.
**Recorded verdict:** `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/rater/raw-report-2026-12-23-verdict-final.md` (raw, unedited; sha256 `86e5558647903d28f4babacaa84b2920437242e76e01409bfecf8089c39d0d84`), prompt/metadata `evidence/rater/{prompt,metadata}-2026-12-23-verdict-final.md` (session `external-rater-6`, `omp/19.8.9`, 2026-12-23; one turn, 257 records). P is the rated tree; next external fresh-context rating follows this final frozen tree (post-P docs/context trim in `evidence/docs-trim-2026-12-23.md`). No Grade A/new rating claim.

## Latest criteria (external fresh-context verdict, 2026-12-23 frozen snapshot P `aa19cf3`)

| Criterion | Weight | Score |
|---|---:|---:|
| Workflow architecture and artifact model | 15 | 13.0 |
| Install and distribution | 15 | 14.0 |
| Verification and evidence integrity | 20 | 17.0 |
| Skill quality and provenance | 15 | 13.5 |
| Context economy | 10 | 7.5 |
| Continuity and memory bank | 10 | 8.5 |
| Documentation honesty and maintainability | 10 | 8.5 |
| Eval realism | 5 | 3.0 |
| **Total** | **100** | **85.0** |

Arithmetic check: 13.0 + 14.0 + 17.0 + 13.5 + 7.5 + 8.5 + 8.5 + 3.0 = **85.0**. Grade **B**, confidence high (~0.85). Verification/evidence integrity 17.0 was the strongest pillar; the shortfall from A was driven by Eval realism 3.0/5 and Context economy 7.5/10, reinforced by residual docs drift and the lexical sensor monolith. No P0 integrity defect; no fabricated evidence, no parked item claimed verified, no false archive/hash/file-count claim.

Rater-6 reproduced on P: `verify.py` **330/0**; docs 84/0; feature 11/11; static 66/66; outcome 7/0/0; sync OK; bank 111/0; `bash -n` 5/5; `py_compile` OK; temp smokes; P archive 3,345,140 B, 483 files, 19 `SKILL.md`, sha256 `9b3a8bc4...`, 483/483 parity.

Rater-6 findings handled: F-01 stale counts (pointers + check), F-02 upstream `uv`/missing-template divergence (documented in `NOTICE.md`/`README.md`), F-04 context trim (activeContext <=2 KB, `SESSION-INDEX.md`, trimmed docs/history moved to `docs/`); F-03/F-05/F-06 remain gaps. Details: `RATING-EVIDENCE.md`, `evidence/docs-trim-2026-12-23.md`.

## Remaining gaps to A

1. **Remote CI and macOS runtime unexecuted; Docker/Bash 3.2 proofs recorded.** The ubuntu/macos/windows matrix is statically checked but has not run remotely; no macOS host exists. Real GNU Bash 3.2.57 and Docker Linux proofs are recorded; macOS and remote CI are parked.
2. **Eval realism remains ceiling-bound (3.0/5).** Real-menu run: 8 model-invocable skills, 32/32 cases ≥0.5, 96/96 trials on `opencode-go/deepseek-v4.1-flash`; second strong model `opencode-go/glm-5.4` 32/32 cases, **95/96 trials**, 0 errors, one false-positive negative (`memory-bank-management-neg-en-train` trial 3; skill 0.92, other 7 skills 1.00); 36 manual-only cases skipped for 9 `disable-model-invocation: true` skills; `github-copilot/gpt-4o-mini` provider-limited (27/32 cases, 69/96 trials, 27 token-limit failures); still synthetic 8-skill menu/single prompt; task A/B 12 runs 0.0 pp lift/0 skill reads in kit runs; no clean capability claim.
3. **Context economy residual (7.5/10).** Rater-6 measured ~45 KB recovery, README 19.4 KB, RATING pair 34 KB, page 204 KB; tree trims activeContext/SESSION-INDEX/README/RATING with history in `docs/` and updated recovery; page remains large; no re-measurement.
4. **Verification sensor is a monolith.** `scripts/verify.py` has ~4.1k lines with many lexical/regex checks and fixtures; stale-claim detection is heuristic despite adversarial probes. Splitting it without behavior change remains open.
5. **Review chain and next step.** Review chain/appends in `evidence/kit-review-fresh.md`; P is frozen tree rated 85.0/B (rater-6). P archive inspected: `D:/Github/skills-2026-12-23.zip` + external sidecar `D:/Github/skills-2026-12-23.zip.sha256`; next external fresh-context rating after this final frozen tree; no Grade A claim. **Round-7 `implement-spec` PASS on temp Ledgerly clone** (`evidence/implement-spec-2026-12-23.md`: T1→T2 fresh sessions, 44 tests, 46/46 contract, `check.py` OK) closes exercise gap on temp clone, not production Ledgerly; tracker/PR/code-review skipped.
6. **Provenance is partially independently verified.** `evidence/provenance-2026-12-23.md`: `mattpocock/skills` pinned commit online HTTP 200, 16/16 trees + 16/16 bodies match `sources.lock.json`, local 17/17 bodies match; `wedsamuel1230/hook` `7c437cee...` private/404/auth-blocked (1/17 credentialed). No full provider-independent claim; descriptions/triggers authored by same effort, skill quality inherited upstream.

Resolved since baseline: `uv`/network bank-validation dependency (stdlib `validate_memory_bank.py`), optional `writing-plans` out of the bundle, manifest hash (`bdb2714f...`; 194 files), Ledgerly `49c3cc0` plan correction, real-menu evidence, F-07/F-08 wording, archive metadata truthfulness; round-7 GLM full real-menu (two strong models 32/32 cases) and `implement-spec` temp-clone exercise added (post-rating; not in P).

## Path to A and S

| Priority | Action | Dimension |
|---|---|---|
| P0 | New external fresh-context rating after this final frozen tree + archive/sidecar; no Grade A claim | Verification / Evidence |
| P0 | Run CI matrix green on a real remote (ubuntu/macos/windows) with recorded run IDs; macOS runtime needs a real host | Verification / Evidence |
| P0 | Extend task A/B beyond the ceiling-effect pair and synthetic single-prompt menu (two strong models now 32/32 real-menu cases); seek real task-level lift | Eval realism |
| P1 | Run live Codex/AntiGravity runtime checks; keep stale-claim checks current; split sensor where practical | Verification / Honesty |
| P2 | Rebuild/verify archive from next frozen commit + external sidecar; keep old archive numbers historical except P | Maintenance |

[INFERENCE] Closing P0 items should move the tree toward A; that is a projection, not a measurement. No A or S grade is claimed.

**S grade** is not a higher self-score. It requires 92+ from a fresh agent; five consecutive sessions with zero skipped verification rows; CI green for 30 days; one-command install verified on two harnesses by another agent; one ticket completed by another agent without help; and the behavioural eval passing on a pinned harness.

Historical ratings and the method rubric are in `docs/rating-history.md`; full historical evidence/review chain in `docs/evidence-history.md`.

## Sources

- Current external verdict (85.0/B at P `aa19cf3`): `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/rater/raw-report-2026-12-23-verdict-final.md` (prompt/metadata `prompt-2026-12-23-verdict-final.md`/`metadata-2026-12-23-verdict-final.md`; sha256 `86e55586...`).
- Prior verdicts: `evidence/rater/raw-report-2026-12-23-{final-verdict,verdict,final,rerating,}.md` (prompt/metadata alongside; historical).
- Ship evidence/history: `RATING-EVIDENCE.md`, `docs/{evidence-history,rating-history}.md`, `evidence/{bash32,docker,provenance,zip,kit-fixes,kit-review-fresh}-2026-12-23.md`, `evals/results-live-2026-12-23*.md`, `memory-bank/plans/2026-11-30-skill-pipeline/research/`.
