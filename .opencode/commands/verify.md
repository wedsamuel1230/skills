---
description: Audit acceptance criteria, review the diff and verify the exact commit
---

Read `RULES.md` and `verification.md`.

Run the feature gates cross-platform: `python scripts/verify_feature.py <feature>` (the `scripts/verify-feature.sh` wrapper delegates with the same exit code). It executes every `features.json` gate and fails closed on pending, missing or blank items.

Require a fresh-context reviewer (for example the omp `reviewer` subagent) against the exact commit SHA. Record the commit SHA and the reviewer's findings. Do not treat self-review as sole evidence.

For every requirement row without a machine gate, run the named check and record the command and result.

For projects with a runtime surface, generate or refresh the project-local verification skill with `python scripts/new_verification_skill.py <app>`. Record scripted evidence separately from human/hardware evidence; manual measurements, HIL, oscilloscope or visual checks must be labelled manual.

Run `code-review` against the fixed point. Fix findings before claiming done.

Do not flip a status without recorded output, and never claim a parked live question verified.
