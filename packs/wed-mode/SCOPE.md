# wed-mode scope

This pack is a copy-only, local skill pack for Wed's day-to-day work. It adds
a manual router, one repo config skill, supporting discipline skills and an
explain skill. It does not replace the root pipeline or root skill folders.

## In scope

- `wed-mode` (manual entry): read the principles index, pick exactly one of
  seven playbooks, classify L1/L2/L3, route to existing skills and require
  exact-item Wed confirmation for dangerous operations.
- `setup-wed-skills` (manual): inspect the repo, confirm with Wed and write a
  single `docs/agents/wed-config.json` using the canonical repo template and
  validator.
- `explain-wed-skills` (model-invoked): answer `how` and `why` questions with
  parallel evidence and labeled sources (`VERIFIED` / `INFERENCE` / `UNKNOWN`).
- Pack reference material: principles index, seven playbooks, lightweight
  bootstrap block, and contracts for anti-rationalization, verification
  receipts, skill contracts, two-axis review and converge.
- Shared kit support consumed by the skills (repo root, Python 3.9+,
  stdlib-only): `scripts/wed_config.py`, `templates/wed-config.json` and
  `scripts/wed_bootstrap.py`.

## Boundaries

- Skills are written for copy-only installation; installs never execute
  skill-provided scripts, auto-overwrite local changes or send telemetry.
- `docs/agents/wed-config.json` is the only shared config file. Other skills
  read it; they do not write a second config.
- Jev is promotion-gated. Live shadow measurement on 2027-01-01 passed the
  promotion gate (20/20, 0 errors, p95 728 ms, avg cost $0.00001927); auto mode
  was enabled on 2027-01-01 by explicit Wed approval recorded in
  `docs/agents/wed-config.json` `jev_auto` for playbook pick + L1/L2/L3 only.
  Jev never auto-authorizes or approves dangerous operations; low confidence
  escalates to Wed and L3 is never downgraded.
- The full pipeline remains optional. `wed-mode` is a lightweight router, not
  a mandatory full-workflow gate.

See [.out-of-scope](.out-of-scope) for what this pack deliberately excludes.
