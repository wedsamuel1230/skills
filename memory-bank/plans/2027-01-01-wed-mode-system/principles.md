# Principles: wed-mode system

**Feature:** 2027-01-01-wed-mode-system
**Date:** 2027-01-01

The non-negotiables every stage and gate is evaluated against. Each names a check.

1. **Works only with evidence.** A task, gate or skill claim is done only with recorded command output or named evidence; no evidence means `BLOCKED`/`UNVERIFIED`, never `PASS`; stale or failed output is not evidence.
   Check: every `Verified`/receipt names a command and its output; missing evidence is labelled `BLOCKED` or `UNVERIFIED`.
2. **User-invoked never calls user-invoked.** A user-invoked (manual) skill may name another user-invoked skill and ask Wed to run it, but never invokes it; model-invoked skills may be called.
   Check: invocation audit and trigger evals find no user-invoked -> user-invoked call edge; manual skills carry `disable-model-invocation: true`.
3. **L3 is never downgraded.** A Jev classification or model choice may confirm or raise L3, never lower it; only an explicit user scope change can.
   Check: Jev safety tests keep a known L3 at L3 for any low/medium confidence answer.
4. **Jev never authorizes.** Jev is advisory for playbook pick and L1/L2/L3 only; dangerous ops (install/delete/purchase/login/publish/register/order/push/remote_write) always need exact-item Wed confirmation; even P(safe) = 0.999 returns `authorizes: false`, `requires_confirmation: true`.
   Check: dangerous-profile tests assert `authorizes: false` for all probabilities and no dangerous op passes without exact confirmation.
5. **Secrets never enter state, output, audit or commit.** API keys come from environment variables only; state is redacted/truncated; audit is hash-only; no secret-looking values in config or repo files.
   Check: planted-secret tests show no secret in prepared request, audit, output or commit; config validator rejects secret-looking values.
6. **Editable copy-only, no telemetry.** Installs copy files only, never overwrite local changes, never auto-update, and make no telemetry or install-time network calls.
   Check: installer/pack review shows copy-only behavior; no telemetry code; pack install leaves editable local files untouched.
7. **Learn principles, never wholesale install.** Upstream sources (poteto, Matt, Superpowers, Addy) are MIT principles-only inspiration; no `npx skills`, no wholesale copying of harness-specific hooks/rules.
   Check: pack metadata records attribution as principles-only; no upstream bulk copy or `npx` invocation exists.
8. **Plan before edits at L3.** L1 = build + verify; L2 = grill -> plan -> build -> verify; L3 = full pipeline with plan gate; no edits before Wed approval and a recorded plan.
   Check: plan gate record exists; branch work traces to approved tickets.
9. **Every skill has an explicit invocation axis and outcome.** Each skill is user-invoked or model-invoked, and carries trigger, negative scope, prerequisites, inputs, output evidence, verdict PASS/FAIL/BLOCKED, dangerous boundary and stage/schedule.
   Check: skill contract template fields and invocation classification cover all 28 skills (21 existing + 7 new).
10. **One repo, one config.** `docs/agents/wed-config.json` is the single per-repo config (tracker, labels, docs, model roles, dangerous boundaries), validated before use; never duplicate or write unconfirmed model slugs.
    Check: all wed components reference the config; `wed_config.py --validate templates/wed-config.json` passes; validator rejects placeholders and malformed values.
11. **Light bootstrap only.** Session start injects only the wed-mode index + L1/L2/L3 block (<= 1600 chars), re-injects after compaction, and never makes the full workflow mandatory; portable block, no false universal-hook claim.
    Check: `wed_bootstrap.py --check` reports block length <= 1600 and index present; injected text contains no full workflow.
12. **Shadow before automation.** Jev auto mode stays off until 20 labelled cases are measured live with accuracy >= 0.90, p95 latency <= 2500 ms, avg cost <= $0.0005, 0 errors and human approval; mock/fixture answers never drive real decisions; missing key is PENDING.
    Check: `eval_jev_shadow.py --check` validates 20 cases; promotion record and `auto_enabled: false` verified; no fake live result exists.
13. **A correction is not done until it has a catching test.** Reflect/diagnose output a regression case with `error`, `category`, `rule`, `catching_test`; the catching test must fail on the old bug before the fix and pass after; one-off noise is excluded.
    Check: `evals/regressions.json` validates via `eval_regressions.py --check`; each case names a catching test and `fails_on_old_bug`.
14. **Review and convergence are gates, not optional.** Two-axis review (Standards + Spec) runs in parallel on an exact commit; Critical findings block progress and cannot be waived; converge compares spec/plan/tasks/code and every gap becomes a new task.
    Check: review records both axes; no Critical waiver exists; `convergence.md` flips to converged only after gap comparison.
15. **Evidence is labeled; how precedes why precedes edit.** `why` separates verified / inference / unknown with source + date; no invented evidence; router rule is how -> why -> edit, and grill updates GLOSSARY.md + ADR inline via project config.
    Check: `explain-wed-skills` and grill references require source+date and labels; `wed-mode` router enforces how -> why -> edit.

## Verification linkage

Each principle maps to `verification.md` rows and the kill tests in `risks.md` (K1-K14). A principle with no checkable evidence at convergence is an open gap, not a pass.
