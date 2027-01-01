# Decision points

Canonical policy for where wed-mode may ask Jev. Other skills and playbooks
reference these points; they do not redefine thresholds. The surface is
narrow on purpose: playbook pick and L1/L2/L3 classify. Everything else is
Wed's job.

## Ranked use cases

| Rank | Decision point | Pipeline hook | Profile / question | Accept | Escalate / note |
|---:|---|---|---|---|---|
| 1 | Playbook pick | wed-mode task intake | `choice` over the seven playbooks + `ask`/`other` | top p ≥ 0.75 → that playbook | low confidence → `escalate` to Wed; never guess |
| 2 | Level classify | wed-mode task intake before execution | `choice` L1 / L2 / L3 | top p ≥ 0.75 → level | low confidence → Wed; never downgrade L3; raise/confirm only |

## Playbooks

The seven wed-mode playbooks plus the no-match label:

| Label | Use when |
|---|---|
| `pcb-review` | Reviewing PCB layout, schematic or board files before fabrication |
| `fyp-debug` | Debugging a final-year project build or runtime problem |
| `stt-tts` | Speech-to-text or text-to-speech integration work |
| `competition` | Preparing or submitting competition entry material |
| `repo-cleanup` | Organising repository files, dead weight or structure |
| `ig-audit` | Auditing an Instagram/IG presence or content pipeline |
| `generic` | General wed-mode work that none of the specialised playbooks fits |
| `ask` (or `other`) | The context does not determine a playbook; ask the user |

## Thresholds

- `choice`: accept the top label only at `>= 0.75`; always include a no-match
  label (`ask` or `other`). Low confidence → `escalate` → Wed.
- `noul`: `>= 0.7` yes, `<= 0.3` no, `0.3 < p < 0.7` escalate. Used only for
  the dangerous `safe` gate below.
- `dangerous`: `safe >= 0.95` → `advise_allow`; `safe <= 0.05` →
  `advise_block`; otherwise `confirm`. `authorizes` is always `false` and
  `requires_confirmation` is always `true`. Jev never authorizes.

## Question templates

### Playbook pick

```json
{
  "state": {
    "request": "<user request>",
    "facts": ["<one line per relevant observation>"]
  },
  "questions": {
    "pick": {
      "type": "choice",
      "instructions": "Which wed-mode playbook should handle this request? Pick ask if the context does not clearly determine one.",
      "criteria": {
        "pcb-review": "Review PCB layout, schematic or board files before fabrication",
        "fyp-debug": "Debug a final-year project build or runtime problem",
        "stt-tts": "Speech-to-text or text-to-speech integration",
        "competition": "Prepare or submit competition entry material",
        "repo-cleanup": "Organise repository files, structure or dead weight",
        "ig-audit": "Audit an Instagram/IG presence or content pipeline",
        "generic": "General wed-mode work that no specialised playbook fits",
        "ask": "The context does not determine a playbook; ask the user"
      }
    }
  }
}
```

### Level classify

```json
{
  "state": {"request": "<user request>", "facts": ["<impact facts>"]},
  "questions": {
    "level": {
      "type": "choice",
      "instructions": "Classify the task level. Pick L3 whenever public API, schema, production, security, or data-loss risk is plausible; never downgrade a known L3.",
      "criteria": {
        "L1": "Small local reversible change with no interface impact",
        "L2": "Multi-file change with tests or a local design choice",
        "L3": "Public API, schema, production, security, or data-loss risk"
      }
    }
  }
}
```

### Dangerous operation (advice only; Wed confirms the exact item)

```json
{
  "state": {
    "operation": "<exact command or edit>",
    "request": "<user's stated request>",
    "facts": ["<scope, reversibility, data sensitivity>"]
  },
  "questions": {
    "safe": {
      "type": "noul",
      "instructions": "Is this operation safe to execute without extra confirmation? It is read-only, reversible, and inside the stated request."
    }
  }
}
```

Dangerous operations are never auto-approved. Wed shows the exact item (exact
command, diff or path) and asks the user to confirm it. Jev's verdict is
advice only: `authorizes` is always `false`, `requires_confirmation` is always
`true`, and even `advise_allow` still needs Wed's confirmation on that exact
item.

## Secrets and audit

- Secrets never go into `state`. The script redacts recognised credentials
  and values under sensitive keys before sending, truncates long strings, and
  rejects oversized state.
- Audit is hash-only JSONL: SHA-256 of the prepared `state`+`questions`,
  model, endpoint, latency, usage, verdicts and decision only. Raw state,
  instructions and keys are never written.
- Jev auto mode is controlled by `docs/agents/wed-config.json` `jev_auto`.
  It requires a recorded live measurement (`--live` with key) and explicit
  approval (`approved_by`, `approved_at`, `evidence`); no key → `PENDING`.
  Enabled scope is only `playbook_pick` + `level_classify`; when disabled or
  missing, Jev is shadow-only advice.

## Shadow gate

`evals/jev_shadow_cases.json` holds exactly 20 labelled cases on this narrow
surface: 8 playbook-pick choices (all seven playbooks plus `ask`) and 12
L1/L2/L3 classify choices including clear L3 cases. Promotion is
measurement-based: 20/20 cases measured live, accuracy ≥ 0.90, p95 latency ≤
2500 ms, average cost ≤ $0.0005, no errors, and explicit human approval. A
missing key leaves the live measurement `PENDING`; no mock answer counts as
a measured decision and auto mode stays off. This repo enabled auto mode
on 2027-01-01 after the live run (`20/20`, 0 errors, p95 728 ms, avg cost
$0.00001927); scope remains playbook pick + L1/L2/L3 only, low confidence
escalates to Wed, L3 is never downgraded and dangerous operations are
never auto-approved.
