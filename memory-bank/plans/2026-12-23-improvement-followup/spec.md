# Spec: improvement follow-up

**Feature:** 2026-12-23-improvement-followup
**Date:** 2026-12-23
**Status:** ready-for-agent

## Goal

Raise the kit's evidence quality and maintainability without adding features or inflating the external grade: fix stale post-AD claims, make context cost measurable, layer evidence out of the release surface, split the verifier into reviewable responsibilities, build a real task-level paired A/B eval, and re-rate with a fresh reviewer.

## Constraints

- Work only in `D:/Github/skills`; Ledgerly is read-only.
- Preserve raw reports, review appends, historical evidence, and existing eval raw data.
- Copy-only installs; no edits to root skill folders; descriptions only via `overrides/descriptions.json`.
- No push; no Grade A claim. Any new rating is recorded as external/fresh-context evidence with model and limits.
- Existing verification must stay green after each ticket; new checks must catch the old defect first where practical.

## Seams / acceptance

1. **Docs-claims seam:** a deterministic script verifies current archive evidence, docs-trim metrics, risks verifier-size claims, and historical live-summary wording.
2. **Context seam:** a generated/maintanable context-budget table reports L1 description tokens, body size, auto/manual classification, and listing total; descriptions are bounded and manual-only status is confirmed.
3. **Archive seam:** `.gitattributes` export-ignore removes non-runtime evidence from release archives without deleting repo evidence; archive parity/sidecar rules remain truthful; README entry links current evidence.
4. **Verifier seam:** `scripts/verify.py` becomes a thin dispatcher; responsibility modules stay under the file-length gate; full verify counts/exit behavior remain unchanged.
5. **Eval seam:** 20 real mini-tasks with executable verifiers and a paired A/B runner; results include pass^3, paired delta, cost/rework fields, raw artifacts, and honest parking if no free model is reachable.
6. **Review seam:** fresh-context reviewer audits the final commit; `RATING.md`/`RATING-EVIDENCE.md`/memory record the outcome honestly.

## Out of scope / parked

Remote CI push, macOS host, live Codex/AntiGravity, manual Ledgerly UI, paid model calls, and claiming capability lift without evidence.
