---
pack: wed-mode
version: 0.1.0
bump: minor
---

## Initial wed-mode pack

Adds the local `wed-mode` pack with seven skills and its supporting contracts.

- Entry skill: `wed-mode` (manual). Reads the principles index, matches one of
  seven playbooks, classifies L1/L2/L3 (L3 never downgraded), applies the
  `how -> why -> edit` router rule, routes to existing skills by invocation
  type and requires exact-item Wed confirmation for dangerous operations.
- Config: `setup-wed-skills` (manual) writes one
  `docs/agents/wed-config.json` after Wed confirms tracker, labels, docs,
  model roles and dangerous boundaries, using the canonical repo template
  `templates/wed-config.json` and `scripts/wed_config.py --validate`.
- Explain: `explain-wed-skills` (model-invoked) explains `how` with parallel
  explorers and `why` with labeled evidence sources; never invents evidence.
- Jev: promotion-gated; live shadow 2027-01-01 20/20 correct, 0 errors, p95
  728 ms, avg cost $0.00001927 (promotion gate passes); auto mode enabled
  2027-01-01 by explicit Wed approval in `docs/agents/wed-config.json`
  `jev_auto` for playbook pick + L1/L2/L3 only; never auto-authorizes dangerous
  operations and L3 is never downgraded.
- Licenses: MIT; root LICENSE copied to pack and each skill folder.
- Attribution: principles-only MIT inspiration from poteto/plugins,
  poteto/brainmaxxing, mattpocock/skills, obra/superpowers and
  addyosmani/agent-skills; no upstream files or commit SHAs are claimed.
