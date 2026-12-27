# Retro — CSV export Verify/Converge/Learn (2026-12-23)

**Session:** Ledgerly CSV export Verify/Converge/Learn (`ledgerly-verifier`)
**Format:** session retrospective on the agent environment, per `retro` skill (manual-only; autonomous run without interactive user confirmation).

## Environment observations and candidates

1. **Automated checks — payload eval vs generated verification skill (fixed)**
   - `python scripts/eval_skills.py --static` failed with the generated project-local `.agents/skills/verify-ledgerly` present (`bundled skills count is 17 (found 18, layout payload)`, plus description/trigger coverage failures for `verify-ledgerly`).
   - This is a real environment gap caught by the required `new_verification_skill.py` step, not an implementation defect.
   - `kit-fixer` updated `D:/Github/skills/scripts/eval_skills.py` to exclude `verify-*` from payload bundled membership. We verified in a temp copy, then copied the fixed payload script into Ledgerly. Rerun: static 48/48, outcome 7/7, with the generated skill kept.
   - Recommendation for kit: keep a regression check in kit verification that a payload with an existing `.agents/skills/verify-*` still passes payload layout/static eval. Do not delete or weaken generated verification skills to pass eval.

2. **Tooling / verification process — generated skill is a checklist, not executable**
   - `scripts/new_verification_skill.py ledgerly` generates the generic Launch/Doctor/Drive/Evidence/Cleanup template with app name filled, but no concrete commands. We executed each section by mapping concrete temp-data/ephemeral-port commands and recorded outputs in `evidence/verify-2026-12-23.md`.
   - Navigation/usability improvement candidate: add concrete commands or a short "how to fill" note to `templates/verify-app.md`, or have the generator accept app-specific hints. Current output is usable but requires interpretation.

3. **Guardrail — real browser check without dependency**
   - A temporary headless Chrome CDP harness (outside repo, removed) proved Visible Filters, byte-identical CSV download, page-state preservation, disabled/`aria-busy`, and accessible `500` error/re-enable. Static HTML/JS assertions alone could not prove download and state behavior.
   - Ledgerly's `scripts/check.py` is the standing guardrail (in-memory compile, 59 tests, CLI smoke). Keep it; no new package dependency required.

4. **Fail-closed gates**
   - `verify_feature.py` pending items and a temp-copy failing check both exited 1 as required; a passing gate requires `passes: true` plus check exit 0. No environment change needed; keep testing negative fixtures when adding feature gates.

5. **Harness skips (recorded)**
   - `Skipped in this harness: slash-command autoload for /verify, /converge, /learn. Read command files directly.`
   - `Skipped in this harness: handoff file in OS temp dir. T04 assignment requires committed plan-folder handoff.md.`
   - `Skipped in this harness: interactive user confirmation in retro. Autonomous worker run from recorded evidence.`

## Environment changes made

- Copied the kit-fixed `scripts/eval_skills.py` payload into Ledgerly (`exclude_generated_verification` for `.agents/skills/verify-*`) and committed it; no changes made to `D:/Github/skills`.
- No new dependencies, no browser-automation package, no repo-wide config changes.

## Lessons (also in `projectbrief.md`)

- Keep one shared service seam for export contracts and choose the highest existing test seam; CLI/HTTP/UI stay adapters.
- A generated verification artifact must be accommodated by the payload tooling, not removed to make checks green.
- UI claims need a real runtime check (even a temporary one) for download/state/error behavior; static checks are only supporting evidence.
