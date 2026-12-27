# Discovery: improvement follow-up (2026-12-23)

**Source:** user-provided improvement report on frozen kit AD `94bc3f228b8a3f55f116b18c52cc214f34f8cd1d` (external rater-12: 83.0/100 B; rater-11 at AB: 83.0/B; GLM-5.4 outside repo: 78/C).

## Confirmed facts from the current tree

- `evidence/zip-2026-12-23.md` still names AB as final archive source while the on-disk archive/sidecar are from AD.
- `risks.md` R19 and `evidence/docs-trim-2026-12-23.md` carry stale verifier size/line/status wording.
- `scripts/verify.py` remains 3,526 lines / 129,534 B after the partial module split (`verify_core.py`, `verify_docs.py`, `verify_real_project.py`).
- Context fast path is bounded (`activeContext.md` 1,885 B), but the repo has 736 tracked files / ~8.67 MB, with large evidence, session, and explainer files.
- Eval realism remains the ceiling: synthetic routing menu, task A/B 0.0 pp lift, skill-following n=3 caveat, 9 manual-only skills.
- The user-provided report asks for free-model paired A/B evaluation and a fresh-context re-rate.

## Decisions / parked items

- Work is a new multi-session feature; do not rewrite the converged 2026-12-23 real-project plan.
- Do not delete historical evidence or raw reports; layer current docs over historical artifacts.
- No remote push without Wed confirmation. No Grade A claim; external ratings must be recorded honestly.
- Free-model availability, API keys, and network access are checked during T05; if unavailable, the harness and task set are still delivered and the run is parked with evidence rather than fabricated.

## Gate

Frontier empty: requirements are explicit in the report and current-state audit; implementation tickets are published below.
