# Anti-rationalization contract

Use this table when a step feels optional, when you are about to claim success
without a fresh check, or when a rule seems inconvenient for the current task.
The right-hand column is the reality, not a suggestion.

## Excuse -> reality

| Excuse | Reality |
|---|---|
| "This step clearly doesn't apply." | A skipped playbook step stays in the todo list with an explicit skip reason. Silent omission is not skipping. |
| "I verified it mentally / by reading the code." | Reading is evidence only for what was read. Runtime behavior needs a fresh command or measurement; label the rest `INFERENCE`. |
| "The tests passed earlier." | Evidence must be fresh after the last change to the relevant behavior. Stale results cannot support PASS. |
| "The change is small, skip L2/L3." | Level comes from scope and risk. L3 is never downgraded unless Wed explicitly changes scope. |
| "Jev said allow, so I can run it." | Jev never authorizes dangerous operations. Install/delete/purchase/login/publish/register/order/push/remote write need exact-item Wed confirmation. |
| "Wed already approved this kind of action." | Approval is exact-item. A new package/file/account/URL/order/branch needs its own confirmation. |
| "I can call the setup skill from the router to save Wed a step." | A user-invoked skill must never call another user-invoked skill. Name it and tell Wed to run it. |
| "I'll use the generic playbook; it's close enough." | One playbook is matched. Generic is the fallback only when no specific playbook fits. |
| "I'll add a tiny retry/fallback so it passes." | Symptom suppression is not a root-cause fix. Fix the cause or report BLOCKED. |
| "I know how this repo works." | Run how -> why with evidence before editing. Facts come from files/commands, not memory. |
| "The source is obvious, no need to cite it." | Every why claim is `VERIFIED`, `INFERENCE` or `UNKNOWN` with source and date. Invented evidence is a failure. |
| "I'll finish cleanup and tests after." | Verification is part of the batch, not a follow-up. Unverified batches are BLOCKED. |
| "One reviewer is enough; Standards and Spec overlap." | The two axes run in parallel in fresh contexts. A Critical finding on either axis blocks; missing axis is BLOCKED. |
| "The spec drifted slightly; no need to write it down." | Converge gaps become new tasks. Silent scope drift is not allowed. |
| "I'll put the config in a second file/global path." | One config: `docs/agents/wed-config.json`. Edit it in place; never write a duplicate. |
| "I'll set a model slug and Wed can change it later." | Never write a model slug Wed has not confirmed. Leave unset and ask. |
| "The host hook will inject the bootstrap automatically." | Do not claim a host hook or universal hook exists. Paste the block or verify the hook in that host. |
| "I'll log the secret/token so the command is reproducible." | Never write secrets, tokens or keys into config, skills, logs or evidence. Redact. |

## Red flags by major skill

### wed-mode

- Calling a user-invoked/manual skill instead of naming it for Wed.
- Editing before how and why are recorded.
- Copying a playbook summary instead of its steps verbatim.
- Downgrading L3 or choosing a level without stating why.
- Using Jev outside playbook pick / L1-L3, or treating Jev as authorization.
- Running a dangerous operation without the exact item confirmed by Wed.
- Silently mixing two playbooks or dropping a step without a skip reason.

### setup-wed-skills

- Writing `docs/agents/wed-config.json` before Wed confirms the values.
- Writing a model slug Wed did not confirm.
- Saving a secret/key/token/password or a `.env` value in config.
- Creating a second config file or overwriting an existing config without a diff.
- Claiming idempotence without showing the second run would make no changes.
- Skipping `wed_config.py --validate`.

### explain-wed-skills

- Presenting a guess as fact or omitting `VERIFIED`/`INFERENCE`/`UNKNOWN`.
- Citing a source or date that was not read, or citing commit IDs not observed.
- Editing code when only asked how/why, or before the router says edit.
- Running a single explorer for independent areas and calling it parallel.
- Not surfacing conflicts between sources; hiding unknowns.

### reflect-wed-skills

- Writing reflections without evidence from the actual session or files.
- Turning a lesson into a broad rule from one anecdote.
- Reporting unverified claims or stale checks as verified.
- Editing code or config during reflection when not asked.

### meditate-wed-skills

- Deleting or rewriting memory/notes without a record of what changed.
- Consolidating contradictory entries instead of surfacing the conflict.
- Promoting an inference into a verified fact.
- Claiming a checkpoint when required proof is missing.

### diagnosing-wed-skills

- Proposing a fix before reproducing the failure or naming a root cause.
- Testing several hypotheses at once so none is falsified.
- Suppressing errors or adding blanket retries to force a pass.
- Claiming regression success with stale, skipped or partial checks.

### jev-decision-gate

- Using Jev for open-ended prose, naming or facts readable from disk.
- Lowering thresholds at call time or treating escalate as yes.
- Treating `advise_allow` as permission for a dangerous operation.
- Promoting Jev auto mode without recorded live promotion + explicit Wed approval, or using auto mode outside playbook/level scope.
- Omitting the probability/decision line or inventing a verdict when exit 3.

## Related contracts

- [Verification receipts](verification-receipts.md)
- [Skill contract](skill-contract.md)
- [Two-axis review](two-axis-review.md)
- [Converge](converge.md)
