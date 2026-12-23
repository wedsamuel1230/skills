# Active Context

## Agent Context

Portable 17-skill pipeline kit, not an app. Root skills are read-only upstream snapshots; plans/evidence live under `memory-bank/plans/`. Installer targets omp, Claude Code, Codex, AntiGravity, project. 8 skills model-invocable; 9 `disable-model-invocation: true` manual-only.

## Current Task

- **Rating:** independent external fresh-context **87.0/100 (B)** at frozen commit R `cd6f05b2af4e756bba2c5ae382244d5e8f006d6f` (rater-7, 2026-12-23; raw `evidence/rater/raw-report-2026-12-23-final-verdict-2.md`, sha256 `38046bd8...`, prompt/metadata final-verdict-2 alongside; W13.5/I14/V17.5/S13.5/C8.5/Cont8.5/Docs8.0/Eval3.5; high confidence ~0.85; no P0). Historical: 85.0/B at P `aa19cf3`, 87.0/B at M `45fe1bc`, 85.5/B at K `ecff964`, earlier ratings. R is rated tree; next external fresh-context rating follows this final frozen tree; no Grade A claim.
- **Post-R round-8 fixes (in this tree, not in R; not self-scored):** archive metadata in current docs replaced with generic external-sidecar wording + stale-archive check; README standalone `--target project` vs `--payload` table corrected; rater-7 prompt/metadata captured; docs updated to R/87.0/B. Details in `evidence/kit-fixes-2026-12-23.md`; archive exact metadata is only in `D:/Github/skills-2026-12-23.zip.sha256` outside the archive.
- **Round-7 evidence (historical, post-P):** GLM-5.4 full real-menu 32/32 cases, **95/96 trials**, 0 errors, one false-positive negative `memory-bank-management-neg-en-train` trial 3 (skill 0.92, other 7 1.00); two strong models now 32/32 cases. `implement-spec` PASS on temp Ledgerly clone, not production Ledgerly (T1→T2 fresh sessions, 39→41→44 tests, 15-15→46-46 contract, `check.py` OK); tracker/PR/code-review skipped. Artifacts: `evals/results-live-2026-12-23-realmodel-glm-5.4.md`, `evidence/implement-spec-2026-12-23.md`, `evidence/live/real-menu-glm-5.4-2026-12-23.md`.
- **Round-8 skill-following A/B (post-R; not in R; no rating change):** `evidence/live/skill-following-ab-2026-12-23.md` (sha256 `6c53253c...`; 89 files/1.4 MB under `evidence/live/skill-following/`) — 2 arms×3 trials on Ledgerly `4174309` (`omp/19.8.9`, DeepSeek), control 0-skill home vs kit payload/17 skills; all 6 exit 0, no edits; pre-registered rubric (not changed) overall **control 0/3 vs kit 0/3 (null, 0.0 lift)** (neither emitted literal `Round 1`); subchecks: ≥4 numbered questions/recommendation blocks kit 3/3 vs control 0/3, waits/no Round2 0/3 both, no edits 3/3 both; kit read `skill://grilling` 3/3, control read omp-bundled `skill://grill-me` 3/3 (control not skill-free). Limits: single model, one task, n=3, structural regex rubric, control adjacent bundled skill; no general/capability lift claim.
- **Bank/plan:** 14 current SESSION entries + 11 archived indexed in `memory-bank/SESSION-INDEX.md`; plan `memory-bank/plans/2026-12-23-real-project-a-grade/`; Ledgerly `49c3cc0` read-only; docs-trim metrics in `evidence/docs-trim-2026-12-23.md`.

## Pending (parked only)

- [ ] Remote CI/push — requires Wed confirmation.
- [ ] macOS, live Codex/AntiGravity — parked (Bash 3.2.57/Docker proofs recorded).
- [ ] Manual Ledgerly UI/spreadsheet checks — parked (`Manual: not performed`).
- [ ] Further paid evals and a new external fresh-context rating — require approval + pinned model.

## Recovery Instructions

Read `RULES.md`, this file, `memory-bank/SESSION-INDEX.md`, latest `SESSION.md` entry, then `{plan,verification,risks,tickets}.md`; evidence `kit-review-fresh.md`, `zip-2026-12-23.md`, `docs-trim-2026-12-23.md`. Rating `RATING.md`/`RATING-EVIDENCE.md`; history `docs/{rating-history,evidence-history}.md`. Run `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py`; counts come from output, not prose. No push or Grade A claims.

---
*Last Updated: 2026-12-23*
