# 0010 — Add wed-mode pack with invocation axis and Jev shadow gate

**Status:** Accepted (2027-01-01)

## Context

The kit has 21 upstream/core skills and a seven-stage pipeline, but no explicit
router/playbook layer, no per-repo config shared by skills, no reflect/meditate/
diagnose discipline loop, and no typed decision layer. Issue #1 asks for a Jev
decision layer via OpenCode Go without letting it authorize dangerous actions.
The repository's verifier and eval harness pin skill/command counts, descriptions,
lockfiles and docs metrics; any addition must be integrated, not dropped beside them.

## Decision

Add an additive local MIT pack at `packs/wed-mode/` with 7 skills:
- user-invoked: `wed-mode`, `setup-wed-skills`, `reflect-wed-skills`,
  `meditate-wed-skills`, `diagnosing-wed-skills`;
- model-invoked: `explain-wed-skills`, `jev-decision-gate`.

Add `/wed`, one per-repo config `docs/agents/wed-config.json`, light bootstrap
(index + L1/L2/L3 only), 7 verbatim playbooks, skill contracts, receipts,
anti-rationalization, two-axis review with Critical blocking, converge gaps as
tasks, how -> why -> edit, and inline glossary/ADR updates during grilling.

Jev is limited to playbook pick and L1/L2/L3 advice. It never authorizes
install/delete/purchase/login/publish/register/order/push/remote writes, L3 is
never downgraded, secrets never enter state, audit is hash-only, and 20 labelled
shadow cases must be measured and approved before auto is considered. Without a
key, live measurement is PENDING and auto stays off.

Pack skills are local (not upstream snapshots); their lockfile records local
content SHA-256 hashes, not fabricated upstream pins. Root skill folders remain
upstream snapshots and per-skill licenses are preserved. The description budget
in ADR 0003/0006 is raised from 5,000 to 7,000 characters to cover the 7 local
skills (measured 6,055 chars; auto listing 712/2,000 estimated tokens).

## Consequences

- Skill count becomes 28 (21 downstream/core + 7 pack), commands 12; verifier,
  installer, evals, overrides and docs counters must cover both root and pack.
- `docs/agents/wed-config.json` is validated by `scripts/wed_config.py`; config
  schemas are shared, never duplicated inside skills.
- Two-axis review and converge become explicit gates; verification receipts
  require fresh command evidence and `USED` / `IMITATED` / `UNVERIFIED` labels.
- Repo ADRs are immutable and superseded, matching `docs/adr/README.md`; the
  upstream `domain-modeling` delete-old ADR wording is not used by the pack.
- Live Jev shadow measurement, remote CI/push/PR and GitHub writes remain parked
  behind Wed's explicit confirmation.
