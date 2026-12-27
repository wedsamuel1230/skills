# ADR 0007: Verification generator and Learn ladder

**Status:** Accepted (2026-12-22)

## Context

`PIPELINE.md` and `/verify` referenced verification-skill practice, but the repo had only a static `scripts/verify-feature.sh` reading `features.json`; there was no `verify-<app>` generator or Launch/Doctor/Drive/Evidence/Cleanup structure. The Learn stage had no check-upgrade ladder, no memory-bank prune/staleness rule and no Decision/Rejected/Why format. Playbooks were prose steps without a rule to copy them into a todo list or record skipped steps. Verify did not require a fresh-context reviewer against an exact commit. Upstream pstack demonstrated a generator and a correction ladder worth adapting for this repo, including hardware/HIL cases.

## Decision

- Add a verification-skill generator: `templates/verify-app.md` plus stdlib `scripts/new_verification_skill.py` producing `verify-<app>/SKILL.md` with Launch, Doctor, Drive, Evidence and Cleanup sections. Evidence must distinguish scriptable checks from human/hardware-measured checks; never present human evidence as automatic proof.
- Add the Learn correction ladder: architecture -> types -> lint -> test -> docs. A new check must fail on the old bug. Add prune/staleness rules for memory-bank notes and a Decision / Rejected / Why record format.
- Add playbook-to-todo discipline: copy playbook steps into the todo tool; record omitted steps as `Skipped in <harness>: <step>. <reason>.`
- Require a fresh-context reviewer in Verify against an exact commit SHA, in addition to `code-review` and the acceptance audit.

## Consequences

- Every app under verification gets a repeatable skill scaffold instead of ad hoc checks.
- Embedded/hardware evidence is explicit about what a machine can and cannot grade.
- Learn turns a fixed bug into a durable check in the cheapest layer that catches it.
- Stale memory-bank notes have an expiry path instead of accumulating forever.
- Skipped steps are visible in the artifact, not silently dropped.
- Verify gains a context-independent check tied to a commit, reducing self-review bias.

## Links

- `memory-bank/plans/2026-12-22-mega-improvement/research/repo-audit-2026-12-22.md` (gaps 27-32)
- `memory-bank/plans/2026-12-22-mega-improvement/research/primary-sources-2026-12-22.md` (finding 21)
- `PIPELINE.md`
- `docs/adr/0003-evidence-and-fitness-checks.md`
