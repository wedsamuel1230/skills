# 0011 — Enable Jev auto mode after recorded shadow approval

**Status:** Accepted (2027-01-01, approved by Wed)

## Context

ADR 0010 added the local `packs/wed-mode/` pack with the Jev decision gate in
shadow-only mode. The promotion policy in ADR 0010 and `RULES.md` required a
recorded live shadow measurement over 20 labelled cases (8 playbook pick + 12
L1/L2/L3 classify) and explicit Wed approval before auto mode could be
enabled.

The live measurement was completed on 2027-01-01 (`evals/results-jev-shadow-2027-01-01.json`):
- model `jev-1.16`, endpoint `go` for all 20 cases;
- 20/20 correct (100%), 0 errors;
- p50 610 ms, p95 728 ms, average cost $0.00001927 per case;
- `promotion_pass: true` (cases, accuracy, p95, cost and no-errors checks all true).

The recorded summary also shows `auto_enabled: false` and
`requires_human_approval: true` because it records the state at measurement
time, before this approval. Wed then explicitly approved both merging PR #2
and enabling auto mode.

## Decision

Enable Jev auto mode in the repo config `docs/agents/wed-config.json`:

```json
"jev_auto": {
  "enabled": true,
  "scope": ["playbook_pick", "level_classify"],
  "approved_by": "Wed",
  "approved_at": "2027-01-01",
  "evidence": "evals/results-jev-shadow-2027-01-01.json"
}
```

Auto mode is limited to the two approved decision points:
- For an accepted `choice` (top p >= 0.75) in `playbook_pick` or
  `level_classify`, the agent may apply the choice automatically and must
  report it in one line with probability (for example
  `Jev: playbook pcb-review 0.91 -> pcb-review`).
- Low confidence (`escalate`), unavailable Jev, invalid output or missing key
  still goes to Wed; thresholds are not lowered at call time.
- L3 is never downgraded; Jev may only confirm or raise it.
- Dangerous operations (install, delete, purchase, login, publish, register,
  order, push, remote writes) always require exact-item Wed confirmation;
  Jev returns `authorizes: false` and `requires_human_approval: true` for the
  dangerous profile, and `advise_allow` remains advice only.
- Secrets stay out of state, audit and commits; audit stays hash-only.
- If `docs/agents/wed-config.json` is missing or `jev_auto.enabled` is false,
  Jev remains shadow-only advice. `scripts/wed_config.py` rejects enabled auto
  without `approved_by`, `approved_at` (`YYYY-MM-DD`) and `evidence`, and
  rejects any scope outside `playbook_pick` / `level_classify`.

## Consequences

- `docs/agents/wed-config.json` is the single auto-mode switch; templates keep
  `jev_auto.enabled: false` by default.
- `evals/results-jev-shadow-2027-01-01.json` stays unedited as the historical
  measurement (it records auto disabled at run time); this ADR and the config
  record the subsequent explicit approval.
- Promotion must be re-evaluated (new recorded live run and new explicit Wed
  approval) if the model, thresholds or scoped decision points change.
- Auto mode does not authorize dangerous operations, does not replace the full
  pipeline, and does not remove the requirement to report Jev decisions.
