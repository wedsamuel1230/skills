# Architecture decision records

Durable decisions for the `skills` kit (index updated 2027-01-01; 2026-12-23 release, 2026-12-26 EasyEDA/PCB additions, 2027-01-01 wed-mode pack). One decision per file, numbered, immutable after acceptance. A changed decision gets a new ADR, and the old one is marked `Superseded by ADR-NNNN`.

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
| [0009](0009-enforcement-pairs.md) | Accepted (2026-12-05) | Each mistake class gets a gate proven on the past mistake, or a recorded reason for none |
| [0010](0010-wed-mode-pack.md) | Accepted (2027-01-01) | Add local `packs/wed-mode/` (7 skills), `/wed` router, one repo config, contracts/receipts, Jev shadow-only gate; root skills stay upstream snapshots |
| [0011](0011-jev-auto-mode-enabled.md) | Accepted (2027-01-01, approved by Wed) | Enable Jev auto mode in `docs/agents/wed-config.json` `jev_auto` for playbook pick + L1/L2/L3 only after live 20/20 promotion; dangerous operations never auto-authorized |

Format: Michael Nygard's ADR template (Title, Status, Context, Decision, Consequences). Store in version control; link the implementation.
