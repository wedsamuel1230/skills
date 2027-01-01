# STT/TTS playbook

Use for speech-to-text, text-to-speech, audio pipeline integration or their
evaluation. Do not use for unrelated audio editing or generic model theory.

## Gates

| Gate | PASS condition | Blocks on |
|---|---|---|
| G0 Fixtures and consent | Audio/text fixtures have provenance and permission; no private audio leaked | Unclear consent, missing fixture source or exposed secrets |
| G1 Contract | Input/output formats, languages, sample rate, latency target and failure behavior are written | Missing acceptance metric or interface |
| G2 Baseline | Baseline WER/CER or naturalness/latency/RTF measured on fixed fixtures | No baseline before optimization |
| G3 Build/integration | Pipeline runs end to end with deterministic error handling for bad audio/input | Crash paths or untested integration |
| G4 Evaluation | Accuracy and latency/RTF measured on held-out fixtures with environment recorded | Cherry-picked samples or no held-out result |
| G5 Demo/privacy | Demo works without unexpected upload, payment, login or secret exposure | Unguarded upload/purchase/login or secret in repo |

## Owner

- **Wed**: model/API choice, paid services, account login, publishing and any
  audio/data use decision.
- **Agent**: fixtures, harness, baseline, integration, measurements and
  receipts.

## Steps (copy verbatim into todo)

1. Confirm the STT/TTS task, target language(s), input/output format and latency/quality target.
2. Record fixture provenance, consent/allowed use and exact sample selection (including a held-out set).
3. Define metrics and formulas: WER/CER for STT; audio checks, latency, RTF or MOS-style review for TTS.
4. Write the interface contract: sample rate/channels, transcripts, timestamps, errors, timeouts and fallbacks.
5. Build or run the baseline on fixed fixtures and record the raw result with environment/hardware.
6. Implement the smallest integration change and handle bad/empty/unsupported audio explicitly.
7. Evaluate on held-out fixtures; report aggregate numbers, worst cases and failure reasons.
8. Measure latency/RTF under recorded hardware/load; include cold/warm or offline/online distinction.
9. Add/run end-to-end checks, including a repeatable demo command and secret scan.
10. Require exact-item Wed confirmation before install, login, purchase, upload, publish or remote write.
11. Report PASS/FAIL/BLOCKED with raw evidence and remaining risks; never report accuracy without a command/fixture reference.

## Verification surface

- Reproducible evaluation command and output on fixed fixtures.
- Baseline vs post-change metric table (WER/CER or audio quality checks, latency,
  RTF), with dataset split and environment.
- End-to-end demo command producing audio/transcript.
- Targeted tests for bad input, empty audio and timeout behavior.
- Repo scan showing no keys/tokens or private audio committed.

## What must be logged

- Task, target languages, formats and target metrics.
- Fixture provenance, consent and held-out split; no personal audio in logs.
- Model/API/library versions and parameters.
- Baseline and post-change numbers with raw command output and environment.
- Failures, worst cases and latency conditions.
- Exact dangerous-operation confirmations and any blockers.

## Routing hints

Route to installed skills by invocation type. Use
[../contracts/verification-receipts.md](../contracts/verification-receipts.md)
for receipts and [../contracts/skill-contract.md](../contracts/skill-contract.md)
before calling any skill. Never put API keys in config or logs.
