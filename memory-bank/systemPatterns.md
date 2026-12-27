# System Patterns

Optional context. Read when changing the pipeline or the artifacts.

## Pipeline invariants

- Stages: Recover -> Discover -> Define -> Plan -> Build -> Verify -> Learn.
- One stage has one lead and one gate; supporting skills are named in `PIPELINE.md`.
- Stages 1-3 share one context. Build uses one fresh context per ticket.
- Every stage writes an artifact under `memory-bank/plans/<feature>/`; the bank root stays four files.
- `RULES.md` is the always-on hard-rule layer; `AGENTS.md` stays slim and points to it.

## Gate and verification invariants

- `scripts/verify.py` is the single computational sensor with categories `installer`, `verification`, `ci`, `supply-chain`, `bundle`, `context`, `mechanisms`, `docs`, `closure`; default runs all plus evals and current feature gates.
- `scripts/verify_feature.py` executes every `features.json` gate and fails closed on pending, missing, blank or malformed entries.
- `scripts/validate_memory_bank.py` validates the bank using only the Python standard library (no `uv` or network).
- Verify requires a fresh-context reviewer against an exact commit SHA, in addition to `code-review` and acceptance audit.
- `templates/verify-app.md` + `scripts/new_verification_skill.py` generate `verify-<app>/SKILL.md` with Launch, Doctor, Drive, Evidence and Cleanup; evidence distinguishes scripted checks from human/hardware measurements.
- Playbook steps are copied into the todo tool; omitted steps are recorded as `Skipped in <harness>: <step>. <reason>.`

## Evidence model

- `verification.md` is human-readable traceability.
- `features.json` is the machine gate; `verify_feature.py` executes it and fails closed.
- A SESSION entry names a command and result; a commit gets a SHA.
- ADRs in `docs/adr/` carry durable decisions; superseded decisions link forward.
- Learn ladder order: architecture -> types -> lint -> test -> docs. A new check must fail on the old bug.
- Learn also applies prune/staleness rules to memory-bank notes and records decisions as Decision / Rejected / Why.

## Snapshot and override invariants

- Root skill folders are upstream snapshots; skill bodies are never edited in place.
- `sources.json` pins full commit SHAs; `sources.lock.json` records tree/body hashes.
- `overrides/descriptions.json` is the single source of truth for local frontmatter descriptions (negative boundaries + Cantonese/mixed triggers), applied deterministically by sync within the 5,000-char budget.
- Per-skill `LICENSE` files are preserved; sync opens a reviewed PR and never pushes directly to `main`.

## Context model

- Always-on: `RULES.md`, slim `AGENTS.md` and the skill descriptions.
- On open: `activeContext.md` + `SESSION-INDEX.md` + latest `SESSION.md` entry.
- Full Recover: projectbrief -> activeContext -> SESSION-INDEX -> latest SESSION entry -> master-plan.
- `SESSION.md` is append-only full history; `SESSION-INDEX.md` is the compact current/archive index.
- On demand: plan artifacts, research notes, logs, archive, `GLOSSARY.md`.

## Failure modes

- A template passes as a completed artifact.
- A green check proves existence, not behaviour.
- Two writers update `activeContext.md` at once.
- A pending gate is treated as a pass.
- A description edit alters a skill body instead of `overrides/descriptions.json`.
- Human/hardware evidence is presented as automatic proof.
- A live or parked eval is claimed as run.
