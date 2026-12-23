# Active Context

## Agent Context

Portable 17-skill pipeline kit, not an app. Root skills are read-only upstream snapshots; plans/evidence under `memory-bank/plans/`. Installer targets omp, Claude Code, Codex, AntiGravity, project. 8 skills model-invocable; 9 `disable-model-invocation: true` manual-only.

## Current Task

- **Rating:** external **85.0/100 (B)** at frozen P `aa19cf306ef78a8217a2805fe2585d3d33208992` (rater-6, 2026-12-23; raw `evidence/rater/raw-report-2026-12-23-verdict-final.md`; W13/I14/V17/S13.5/C7.5/Cont8.5/Docs8.5/Eval3.0; no P0). P is rated tree; prior 87.0/B at M historical; next rating follows this final frozen tree; no A claim.
- **Round-7 (post-P, in this tree):** GLM-5.4 real-menu 32/32 cases, **95/96 trials**, 0 errors, one false-positive; `implement-spec` exercise PASS on temp Ledgerly clone, not production Ledgerly (T1→T2 fresh sessions, 39→41→44 tests, 46/46 contract, `check.py` OK). Docs-trim/F-01/F-02/F-04 in tree (`evidence/docs-trim-2026-12-23.md`); F-02 in `NOTICE.md`.
- **Bank/plan:** 13 current SESSION entries + 11 archived indexed in `memory-bank/SESSION-INDEX.md`; plan `memory-bank/plans/2026-12-23-real-project-a-grade/`; Ledgerly `49c3cc0` read-only.

## Pending (parked only)

- [ ] Remote CI/push — needs Wed confirmation.
- [ ] macOS, live Codex/AntiGravity — parked (Bash 3.2.57/Docker proofs recorded).
- [ ] Manual Ledgerly UI/spreadsheet checks — parked (`Manual: not performed`).
- [ ] Further paid evals/new rating — require approval + pinned model.

## Recovery Instructions

Read `RULES.md`, this file, `memory-bank/SESSION-INDEX.md`, latest `SESSION.md` entry, then `{plan,verification,risks,tickets}.md`; evidence `kit-review-fresh.md`, `zip-2026-12-23.md`, `docs-trim-2026-12-23.md`. Rating `RATING.md`/`RATING-EVIDENCE.md`; history `docs/{rating-history,evidence-history}.md`. Run `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py`; counts from output, not prose. No push/Grade A claims.

---
*Last Updated: 2026-12-23*
