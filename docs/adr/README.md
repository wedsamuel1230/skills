# Architecture decision records

Durable decisions for the `skills` kit (index updated 2026-12-23). One decision per file, numbered, immutable after acceptance. A changed decision gets a new ADR, and the old one is marked `Superseded by ADR-NNNN`.

| ADR | Status | Decision |
|---|---|---|
| [0001](0001-seven-stage-pipeline.md) | Accepted | Seven-stage pipeline: Recover, Discover, Define, Plan, Build, Verify, Learn |
| [0002](0002-plan-artifact-set.md) | Accepted | Plan artifacts live under `memory-bank/plans/<date>-<feature>/` |
| [0003](0003-evidence-and-fitness-checks.md) | Accepted | Evidence links a commit; one `verify.sh` is the computational sensor |
| [0004](0004-cross-platform-distribution.md) | Accepted (2026-12-22) | Cross-platform distribution: stdlib `install.py` (>=3.9) with thin `install.sh`/`install.ps1`; canonical harness targets; copy-only |
| [0005](0005-supply-chain-pinning.md) | Accepted (2026-12-22) | Supply-chain pinning: full SHAs, lockfile hashes, reviewed sync PRs, per-skill LICENSE, SHA-pinned CI actions |
| [0006](0006-trigger-evals-and-description-overrides.md) | Accepted (2026-12-22) | Per-skill trigger evals (positive, near-miss negative, Cantonese/mixed, train/held-out) and `overrides/descriptions.json` |
| [0007](0007-verification-generator-and-learn-ladder.md) | Accepted (2026-12-22) | Verification-skill generator, Learn correction ladder, playbook-to-todo discipline, fresh-context reviewer against an exact commit |
| [0008](0008-drop-writing-plans-from-default.md) | Accepted (2026-12-22) | Drop `writing-plans` from the default bundle to `optional/writing-plans/`; bundled count is 17 |

Format: Michael Nygard's ADR template (Title, Status, Context, Decision, Consequences). Store in version control; link the implementation.
