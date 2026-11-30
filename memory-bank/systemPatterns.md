# System Patterns

Optional context. Read when changing the pipeline or the artifacts.

## Pipeline invariants

- Stages: Recover -> Discover -> Define -> Plan -> Build -> Verify -> Learn.
- One stage has one lead and one gate; supporting skills are named in `PIPELINE.md`.
- Stages 1-3 share one context. Build uses one fresh context per ticket.
- Every stage writes an artifact under `memory-bank/plans/<feature>/`; the bank root stays four files.

## Evidence model

- `verification.md` is human-readable traceability.
- `features.json` is the machine gate; `verify.sh` executes it and fails on pending.
- A SESSION entry names a command and result; a commit gets a SHA.
- ADRs in `docs/adr/` carry durable decisions; superseded decisions link forward.

## Context model

- Always-on: `AGENTS.md` and the skill descriptions.
- On open: `activeContext.md` + `SESSION.md`.
- Full Recover: projectbrief -> activeContext -> SESSION -> master-plan.
- On demand: plan artifacts, research notes, logs, archive.

## Failure modes

- A template passes as a completed artifact.
- A green check proves existence, not behaviour.
- Two writers update `activeContext.md` at once.
- A pending gate is treated as a pass.
