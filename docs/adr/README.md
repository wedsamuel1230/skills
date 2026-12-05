# Architecture decision records

Durable decisions for the `skills` kit. One decision per file, numbered, immutable after acceptance. A changed decision gets a new ADR, and the old one is marked `Superseded by ADR-NNNN`.

| ADR | Status | Decision |
|---|---|---|
| [0001](0001-seven-stage-pipeline.md) | Accepted | Seven-stage pipeline: Recover, Discover, Define, Plan, Build, Verify, Learn |
| [0002](0002-plan-artifact-set.md) | Accepted | Plan artifacts live under `memory-bank/plans/<date>-<feature>/` |
| [0003](0003-evidence-and-fitness-checks.md) | Accepted | Evidence links a commit; one `verify.sh` is the computational sensor |
| [0004](0004-enforcement-pairs.md) | Accepted | Every mistake class gets a gate proven on the past mistake, or a recorded reason for none |

Format: Michael Nygard's ADR template (Title, Status, Context, Decision, Consequences). Store in version control; link the implementation.
