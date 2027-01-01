# System One wire contract

## Endpoints

| Step | URL | Key |
|---|---|---|
| Go Jev (first) | `https://opencode.ai/inference/go/systemone/v1/systemone` | `OPENCODE_API_KEY` or `OPENCODE_GO_API_KEY` |
| Console Jev (fallback) | `https://opencode.ai/inference/systemone/v1/systemone` | same key |

Default model: `jev-1.16` (override with `--model` or `JEV_MODEL`; `jev-1.14`
is also listed). Output is free; input is billed per million tokens (list
$0.042/M at time of writing — check the provider console; the script's cost
display is an estimate, not a bill). No `x-opencode-session` header is needed
for decision requests.

## Request body

```json
{
  "model": "jev-1.16",
  "state": "<string | object | array>",
  "questions": {
    "<name>": {
      "type": "noul | choice | score",
      "instructions": "<text or JSON>",
      "criteria": {}
    }
  }
}
```

| Type | `criteria` | Answer fields |
|---|---|---|
| `noul` | optional `{"true": "...", "false": "..."}` | `{"type": "noul", "noul": p}` — P(yes) |
| `choice` | object of `label: description-or-null`, at least 2 labels, include a no-match label | `{"type": "choice", "choice": label, "confidence": c, "probabilities": {label: p}}` |
| `score` | ordered list of at least 2 concrete levels, lowest first | `{"type": "score", "score": s, "confidence": c, "probabilities": {...}}` — `score` is fractional |

## Response body

```json
{
  "model": "jev-1.16",
  "answers": {"<name>": {"type": "noul", "noul": 0.93}},
  "usage": {"input_tokens": 120, "output_tokens": 0}
}
```

The script outputs `answers`, applied `verdicts` (see thresholds in
[decision-points.md](decision-points.md)), `endpoint`, `model`, `usage`,
`latency_ms`, `redactions`, `request_sha256`, `attempts` and `fallback`.
`request_sha256` hashes the prepared redacted `state` + `questions`; raw state
is never written to output or audit.

## Errors and fallback

| `error.kind` | Exit | Meaning | Next step |
|---|---:|---|---|
| `invalid_request`, `state_too_large`, `input_error`, `invalid_json`, `rejected` (HTTP 422) | 2 | Request or input is wrong | Fix the caller; do not retry Console |
| `no_api_key` | 3 | Neither key env var is set | Generic: main LLM; dangerous: confirm with human |
| `unauthorized` (401/403) | 3 | Key rejected by that endpoint | Try next endpoint; if both fail, fallback |
| `rate_limited` (429) | 3 | Usage limit / throttled | Try next endpoint; if both fail, fallback |
| `http_error` (other 4xx/5xx) | 3 | Endpoint/problem | Try next endpoint; if both fail, fallback |
| `connection` / timeout | 3 | Network or timeout | Try next endpoint; if both fail, fallback |
| `invalid_response` | 3 | Missing/malformed answers | Try next endpoint; if both fail, fallback |

Exit `3` means no Jev advice. Generic profile sets `fallback: "main_llm"`;
dangerous profile sets `fallback: "human"` and returns a fail-closed
`decision: {verdict: "confirm", authorizes: false, requires_confirmation: true}`.

## Redaction and limits

Before sending, the script replaces sensitive literals, PEM keys, JWTs, AWS
and GitHub tokens, `sk-` keys, Slack tokens, `Bearer` values and the value
side of `key|token|secret|password|credential = ...` assignments. Values
under state keys containing `key`, `token`, `secret`, `password`, `passwd`
or `credential` are redacted. Strings longer than `--max-string-chars`
(default 4000) are cut; prepared `state` over `--max-state-chars` (default
16000) is rejected with `state_too_large`. Field names and choice labels are
kept; question `instructions` and criteria descriptions are redacted too.

## Audit record

`--audit PATH` appends one JSONL line per valid request: timestamp, tool
version, profile, ok/error kind, `request_sha256`, model, endpoint,
`latency_ms`, `usage`, `redactions`, `fallback`, `verdicts` and `decision`.
It never contains the raw `state`, instructions, prompts or API key.
