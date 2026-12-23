# Plan: Ledgerly real-project validation and honest evidence

**Feature:** 2026-12-23-real-project-a-grade
**Date:** 2026-12-23
**Owner:** Main / Wed (decision owner); execution workers per ticket
**Status:** current recorded external fresh-context verdict is **87.5/100 (B)** at frozen commit Z `7e3bfa3824eed326d0a90701a65810a46822e161` (rater-10; raw report `evidence/rater/raw-report-2026-12-23-final-verdict-5.md`, 33,258 B sha256 `43875817...`, prompt/metadata `prompt-2026-12-23-final-verdict-5.md`/`metadata-2026-12-23-final-verdict-5.md`; W13.5/I14.0/V17.5/S13.5/C8.0/Cont9.0/Docs8.0/Eval4.0; confidence 0.82; no P0). Z is the rated tree; historical: 86.0/B at W `8b0644e`, prior 88.5/B at T `00655c0`, 87.0/B at R `cd6f05b`, 85.0/B at P `aa19cf3`, 87.0/B at M `45fe1bc`, 85.5/B at K `ecff964`, 88.0/B, 86.5/B, 84.0/B, plain-agent 85/B (`docs/rating-history.md`); next external rating follows the final frozen commit; no Grade A claim.

Baseline/final vehicle: Ledgerly `D:/Github/skills-e2e-project-2026-12-23` at `49c3cc0e887b6f1645d3e624f6ae221c31c6cede` (60 tests, 10/10 gates, 48/48, 7/0/0, bank 31/0, pack 28/28 normalized-content parity; 24/28 raw-byte; 4 EOL-only). Review chain/appends: `evidence/kit-review-fresh.md`; rater-10 verdict is current at Z; rater-9 final post-W fixes remain historical in tree (`evidence/docs-trim-2026-12-23.md`); next external rating follows final frozen commit; no Ledgerly edits/push.

## Scope and constraints

- Work only in `D:/Github/skills`; Ledgerly read-only; no push without Wed confirmation; no paid calls without separate approval and pinned model.
- Raw reports, reviewer appends, raw JSONL/gzip/results and preserved artifact dirs remain unedited; historical ratings remain historical.
- Archive: exact metadata lives only in external sidecar `D:/Github/skills-2026-12-23.zip.sha256`; current docs stay generic (no concrete current hash/size/entry claims). Older archives historical/superseded in `docs/rating-history.md`.

## Evidence and current state

- **Deterministic gates:** run `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py` for current counts; no current counts are pinned here. Latest docs-trim metrics/check records: `evidence/docs-trim-2026-12-23.md`; latest SESSION `Verified` entry is canonical.
- **Provenance:** **17/17 commits/folder trees verified online** (16 `mattpocock/skills` + private `wedsamuel1230/hook` via existing authenticated `gh`, no credentials recorded); **16/17 upstream-identical bodies**; `memory-bank-management` is an intentional local fork (6 shared content diffs, 17 CRLF/LF-only, local preserved `LICENSE`/`agents/openai.yaml`, upstream 4 `.pyc`, both absent `templates.obsidian/`; `body_sha256` local snapshot; `sync-skills.py --check` offline/local-only; Option B in `NOTICE.md`/`MANIFEST.md`/`README.md`). Evidence: `evidence/{provenance,hook-upstream-diff}-2026-12-23.md`; no full provider-independent body claim.
- **Live/eval evidence:** synthetic rerun 68/68 cases/203/204 trials (204 JSONL); authoritative real-menu DeepSeek 8 skills/32/32 cases/96/96 trials; second strong model `opencode-go/glm-5.4` 32/32 cases, **95/96 trials**, 0 errors, one false-positive negative `memory-bank-management-neg-en-train` trial 3 (case 2/3; skill avg 0.92, other 7 skills 1.00; `evals/results-live-2026-12-23-realmodel-glm-5.4.md`); copilot gpt-4o-mini provider-limited 27/32 cases/69/96 trials (27 token-limit failures, completed correct); still synthetic 8-skill menu/single prompt; 9 manual-only skills excluded (`disable-model-invocation: true`); task A/B 12 runs 6/6 vs 6/6, 0.0 pp lift, 0 skill reads; harness 286/294 parsed `<skills>` and 362/370 total rendered `- ` bullet lines in full render minus 3 preamble bullets (365/373 total), `skill://grilling`.
- **Skill-following evidence (no rating change):** #1 `evidence/live/skill-following-ab-2026-12-23.md` (sha `962bc29c...`; 89 files/1,449,381 B): overall **control 0/3 vs kit 0/3 (null, 0.0 lift)** because neither emitted literal `Round 1`; pre-registered rubric not changed; single model/n=3/structural regex; subchecks kit ≥4 numbered questions 3/3 vs control 0/3; kit read `skill://grilling` 3/3, control read bundled `skill://grill-me` 3/3 (not skill-free). #2 `evidence/live/skill-following-ab-2-2026-12-23.md` (sha `91bc0fc0...`; 89 files/1,122,448 B): pre-registered primary **0/3 vs 3/3 (+100 pp)**, full **0/3 vs 2/3 (+66.7 pp)**; **caveat** bold-numbered control questions not matched by the pre-registered regex give post-hoc sensitivity ~2/3 control (~+33 pp), not primary grade; single model/task/n=3; no general/task-outcome lift claim.
- **implement-spec exercise:** `evidence/implement-spec-2026-12-23.md` PASS on temp Ledgerly clone, **not production Ledgerly** (T1→T2 fresh `omp` sessions, 44 tests, 46-46 contract, `check.py` OK; tracker/PR/code-review skipped); 37 preserved artifacts + `MANIFEST.md` = 38 files/678,598 B under `evidence/implement-spec/`; still bounded temp-clone exercise.
- **Runtime proofs:** Bash 3.2.57/Docker Linux and PowerShell/pwsh/Git Bash/WSL recorded; macOS/remote CI/live Codex/AntiGravity/manual UI parked.
- **Rating/docs fixes:** rater-10 I-01..I-09 recorded (sensor monolith, residual density, eval ceiling, provenance local fork, snapshot history, archive weight, aggregate-only note, sidecar, parked); rater-9 historical F4-01 guard/F4-02/F4-03 fixes remain; aggregate-only historical `evals/results-live-2026-12-23.md` is annotated by `evals/results-live-2026-12-23.NOTE.md` (file untouched); activeContext/README/HANDOVER/RATING/RATING-EVIDENCE trimmed with history in `docs/`. Details: `evidence/docs-trim-2026-12-23.md`.
- **Review chain:** findings/appends in `evidence/kit-review-fresh.md`; Z is frozen tree rated 87.5/B by rater-10; historical 86.0/B at W by rater-9; next external rating after final frozen commit; no A/S claim.

## Acceptance

All requirements map to `tickets.md`/`verification.md`; checks rerunnable via `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py`. Parked items are explicit and excluded from verified claims. No fabricated results, no remote push, no Ledgerly edits.

## Historical notes

Round-2..10 evidence/raw reports remain under `evidence/` and `evidence/rater/`; old archives historical/superseded only. See `memory-bank/activeContext.md`, `memory-bank/SESSION-INDEX.md`, `RATING.md`, `RATING-EVIDENCE.md`, `docs/{rating-history,evidence-history}.md`, and `evidence/kit-fixes-2026-12-23.md`.
