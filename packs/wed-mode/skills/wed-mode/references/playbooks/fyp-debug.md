# FYP debug playbook

Use for final-year-project bugs and faults across firmware, hardware, scripts,
models or demos. Do not use for greenfield feature work with no failure to
diagnose; use generic instead.

## Gates

| Gate | PASS condition | Blocks on |
|---|---|---|
| G0 Reproduce | Failing input/command/environment and observed vs expected are recorded | Cannot reproduce and cannot bound the failure |
| G1 Isolate | Smallest failing case or component boundary identified | Failure still spread across unmeasured layers |
| G2 Hypothesis and instrument | One testable hypothesis with a log/measurement that can falsify it | Untested guesses presented as cause |
| G3 Root-cause fix | Minimal fix at the located cause; no symptom suppression | Patch masks error or touches unrelated behavior |
| G4 Regression | Original failure passes and relevant neighboring checks pass with fresh evidence | Stale or skipped verification |
| G5 Record | Cause, evidence, fix and open risks are written for the FYP record | No reproducible trail |

## Owner

- **Wed**: project scope, deadlines, hardware purchases/returns, account
  login, installs and any remote write.
- **Agent**: reproduction, instrumentation, hypotheses, fixes and verification
  evidence.

## Steps (copy verbatim into todo)

1. Restate the failure with expected vs observed behavior and the environment/version.
2. Capture a minimal reproducible failing case (command, input, wiring or fixture) and record raw output.
3. If it does not reproduce, list what differs (time, hardware, environment, data) and ask for the missing fact.
4. Isolate the smallest failing boundary by testing one layer/component at a time.
5. Read the relevant files/logs/datasheets before forming a cause hypothesis.
6. State one falsifiable hypothesis and add the smallest measurement/log to test it; record rejection evidence.
7. Fix the root cause in the smallest safe change; do not suppress errors or add blanket retries.
8. Re-run the original failing case and relevant neighboring checks with fresh evidence.
9. Update the FYP notes with cause, fix, evidence and remaining risks.
10. Require exact-item Wed confirmation before install, delete, purchase, login, publish, push or remote write.
11. Report PASS/FAIL/BLOCKED and name any remaining unknown.

## Verification surface

- The original failing command/input/observation before and after the fix.
- Build/test output for affected code; log or serial/measurement trace for
  hardware.
- Diff limited to the diagnosed cause and any explicitly requested cleanup.
- Fresh command evidence; never reuse a pre-fix run as proof.

## What must be logged

- Symptom, environment/version, reproduction steps and raw evidence.
- Hypotheses tested, including rejected ones and why.
- Root cause with file/log location.
- Fix diff and rationale; unrelated issues left untouched.
- Fresh verification receipts (command, output/result, time).
- Dangerous-operation confirmations or blockers.

## Routing hints

Check invocation type first. Relevant skills may include
`diagnosing-wed-skills` and `explain-wed-skills` (model-invoked if its
frontmatter has no disable flag). Use how -> why -> edit before changing code,
and [../contracts/verification-receipts.md](../contracts/verification-receipts.md)
for receipts.
