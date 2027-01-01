# Competition playbook

Use for hackathons, student competitions, demo days and submission deadlines.
Do not use for routine product work without a competition deadline/rules.

## Gates

| Gate | PASS condition | Blocks on |
|---|---|---|
| G0 Rules and deadline | Official rules, eligibility, required assets and deadline captured with source and date | Unread or ambiguous rules |
| G1 Scope and demo path | Judging criteria mapped to a concrete end-to-end demo path and non-goals | No feasible demo path |
| G2 Build plan | Tasks, owners and timeboxes cover the demo path and required assets | Critical path missing or unowned |
| G3 Demo dry run | Clean-state timed run works, with fallback for network/hardware failure | Demo depends on an untested last-minute step |
| G4 Submission pack | Every required file/link/field checked against current rules | Missing or unverified submission item |
| G5 Submit | Exact-item Wed confirmation recorded before register/upload/publish/pay/push | No exact-item confirmation or receipt |

## Owner

- **Wed**: eligibility, registration, account login, payment, submission,
  publishing, deadline decisions and remote pushes.
- **Agent**: rule capture, scope/demo planning, building, dry-run evidence and
  checklist verification.

## Steps (copy verbatim into todo)

1. Capture the official rules, eligibility, judging criteria, required assets and deadline with source URL/date.
2. List non-goals and the shortest demo path that satisfies judging criteria; ask Wed when trade-offs are unclear.
3. Map work into timeboxed tasks with an owner and a verification check for each.
4. Build the demo path first; keep a fallback for network, hardware or account failure.
5. Run a timed clean-state demo dry run and record the command/steps and output.
6. Check every submission asset (code, video, slides, links, forms) against the current rules.
7. Verify links/files open and match the final version; no placeholder text or unprocessed secrets.
8. Prepare the exact submission item list (registration fields, upload URLs, payment, commands).
9. Require exact-item Wed confirmation before registration, upload, publish, payment, login or remote push.
10. After Wed submits or confirms, record the receipt/status; never claim submitted without evidence.
11. Report PASS/FAIL/BLOCKED, deadline risk and any open rules question.

## Verification surface

- Rules/checklist compared against the dated official source.
- Clean-environment demo run with output/receipt.
- File/link checks and final-version comparison.
- Submission receipt/status, or explicit record that submission is pending Wed.
- Remote push only after confirmation, with local diff/status evidence.

## What must be logged

- Rules excerpts, source URL and capture date; deadline and timezone.
- Scope decisions, non-goals and judging-criteria mapping.
- Dry-run command/steps and observed result, plus fallback.
- Asset checklist with verified/pending status.
- Exact dangerous items confirmed by Wed and resulting receipts.
- Remaining risks and blockers.

## Routing hints

Use installed research/explain/writing skills only by their invocation type.
For any register/publish/upload/pay/push step, stop at the dangerous-operation
boundary from [../../SKILL.md](../../SKILL.md) and ask Wed for exact-item
confirmation. Record receipts per
[../contracts/verification-receipts.md](../contracts/verification-receipts.md).
