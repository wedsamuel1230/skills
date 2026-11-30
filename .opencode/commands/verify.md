---
description: Audit acceptance criteria and review the diff
---

Read `verification.md`.

Run `scripts/verify-feature.sh memory-bank/plans/<feature>` when it exists. It executes every `features.json` gate and fails closed on a pending item.

For every requirement row without a machine gate, run the named check and record the command and result.

Run `code-review` against the fixed point. Fix findings.

Do not flip a status without output.
