---
name: jev-decision-gate
description: "Typed Jev decision gate for closed choices. Do not use for open-ended prose or code facts. 廣東話：用 Jev 判決。"
---

# Jev decision gate

Typed decision layer for closed questions in the wed-mode pack. Jev is a
System One model: it takes a `state` and typed `questions` and returns
probabilities, not prose. The skill is the canonical execution layer; wed-mode
playbooks reference these decision points instead of copying policy.

## When to call

The decision surface is deliberately narrow. Use Jev only for:

1. Playbook pick — choose one of the seven wed-mode playbooks or `ask`/`other`
   when the request is unclear.
2. Level classify — L1/L2/L3 for the task; never downgrade a known L3.

Do not call Jev for open-ended prose, naming, design invention, verification
proof, failure diagnosis, memory writes, or any fact you can read from disk or
run locally. Those stay with the agent or with Wed. If a question has no
sensible closed set of answers, do not ask Jev.

Low confidence is not a decision. A `choice` below the accept threshold
returns `escalate`; follow the fallback to Wed instead of guessing or
re-asking with a lowered threshold.

## Command

```bash
python packs/wed-mode/skills/jev-decision-gate/scripts/jev_decide.py --input request.json --audit memory-bank/logs/jev-audit.jsonl
python packs/wed-mode/skills/jev-decision-gate/scripts/jev_decide.py --input request.json --profile dangerous
python packs/wed-mode/skills/jev-decision-gate/scripts/jev_decide.py --input request.json --dry-run
```

Installed layout: use `.agents/skills/jev-decision-gate/scripts/jev_decide.py` (project payload) or the installed skills directory path for user targets.

`OPENCODE_API_KEY` (fallback `OPENCODE_GO_API_KEY`) is read from the
environment only; keys are never accepted on the command line or written to
output, audit or repo files. The script is stdlib-only Python 3.9+.
`--dry-run` validates, redacts and prints the prepared request without
sending it. Exit codes: `0` decision returned (including escalate/confirm),
`2` invalid request, `3` unavailable — follow `fallback` and never treat it
as approval.

## Thresholds (fixed)

| Answer type | Rule |
|---|---|
| `choice` | top label accepted at `p >= 0.75`; otherwise `escalate` to Wed (no-match label `ask` or `other` required) |
| `noul` (yes/no probability `p`) | `p >= 0.7` → `yes`; `p <= 0.3` → `no`; otherwise `escalate` |
| `dangerous` profile (`safe` `noul`) | `p >= 0.95` → `advise_allow`; `p <= 0.05` → `advise_block`; otherwise `confirm`. Always `authorizes: false`, `requires_confirmation: true`; advice only |

Escalation means follow the fallback chain; do not lower a threshold in the
moment. Thresholds and question templates are mirrored in
[references/decision-points.md](references/decision-points.md).

## Fail-closed rules

- Dangerous ops are confirmed by Wed on the exact item: the exact command,
  diff or path the user is about to run. Jev never authorizes destructive,
  remote, paid, security, schema or user-reserved actions. Even
  `advise_allow` is advice; Wed confirms with the user before execution.
  Missing advice → `confirm` on the exact item. Missing key, timeout, rate
  limit, 401/429 or invalid response returns exit `3`,
  `decision.verdict: confirm` and `fallback: human`.
- L3 can never be downgraded. A Jev choice may confirm or raise L3; if the
  current label is L3, keep L3 unless the user explicitly changes scope.
- Report every decision that changes what you do in one line with the
  probability (for example `Jev: playbook pcb-review 0.91 → pcb-review`).
  Never let Jev decide silently.

## Fallback chain

`Go Jev → Console Jev → main LLM / Wed → human`

- The script tries the Go endpoint, then the Console endpoint, using the
  same key. `--endpoint go|console|auto` can pin or widen that step.
- If both fail (exit `3`), `fallback` is `main_llm` for generic profiles and
  `human` for the dangerous profile. Continue there (Wed takes the decision);
  never invent a verdict.
- Mock/fixture responses are never used for real decisions. `--dry-run` is
  a transport preview only.

## Secrets and audit

Secrets never go into `state`. The script redacts recognised credentials and
values under sensitive state keys before sending, truncates long strings,
and rejects oversized state. Audit is hash-only: `--audit PATH` appends one
JSONL record with the SHA-256 of the prepared `state`+`questions`, model,
endpoint, latency, usage, verdicts and decision. The raw `state` and
instructions are not written, and the API key is never logged.

## Promotion and auto mode

Twenty labelled cases for the playbook pick and L1/L2/L3 classify surface
live in `evals/jev_shadow_cases.json`. Validate them offline with
`python scripts/eval_jev_shadow.py --check`. The paid live measurement is
`python scripts/eval_jev_shadow.py --live` and needs `OPENCODE_API_KEY`; it
measures accuracy, p95 latency and estimated cost and writes
`results-jev-shadow-<date>.json` in the evals directory. Promotion requires 20 cases,
accuracy ≥ 0.90, p95 ≤ 2500 ms, average cost ≤ $0.0005 and no errors, plus
explicit human approval. Live measurement without a key is `PENDING`, never
faked.

Auto mode is read from `docs/agents/wed-config.json` `jev_auto`: it may be
enabled only after the recorded promotion gate passes and explicit Wed
approval (`approved_by`, `approved_at`, `evidence`). When enabled, accepted
`choice` decisions for `playbook_pick` and `level_classify` may be applied
automatically and reported in one line with the probability. Low confidence
still escalates to Wed; L3 is never downgraded; dangerous operations always
require exact-item Wed confirmation and Jev never authorizes them. When
config is missing or `enabled` is false, stay shadow-only. This repo:
enabled 2027-01-01 (`approved_by` Wed, evidence
`evals/results-jev-shadow-2027-01-01.json`, live 20/20, 0 errors, p95 728 ms,
avg cost $0.00001927).

## Question design

- One judgment per question. Playbook pick uses a `choice` over the seven
  playbooks plus `ask`/`other`; level classify uses a `choice` over L1/L2/L3.
- Describe concrete situations, not vague degrees. Every `choice` includes
  a no-match label such as `ask` or `other`.
- Use named state fields (`request`, `facts`) and reference them with
  backticks in instructions. Include every fact the question depends on;
  leave out the whole conversation.
- Ask independent questions about the same state in one request; they run in
  parallel and cannot see each other.

Wire format, error mapping and audit fields:
[references/api.md](references/api.md).
