---
description: Route a task through wed-mode playbook, level and existing skills
---

Read `RULES.md`, `memory-bank/activeContext.md`, and `docs/agents/wed-config.json` (if absent, tell Wed to run `setup-wed-skills`).

Invoke `wed-mode`: read its principles index first, match exactly one playbook (PCB review, FYP debug, STT/TTS, competition, repo cleanup, IG audit, generic), copy the playbook steps verbatim into the todo, and record any skipped step as `Skipped in <harness>: <step>. <reason>.`

Classify the work as L1 (build + verify), L2 (grill -> plan -> build + verify), or L3 (full pipeline with plan gate). L3 is never downgraded. Jev may only advise playbook pick and L1/L2/L3; low confidence goes to Wed; Jev never authorizes dangerous operations. Dangerous operations (install, delete, purchase, login, publish, register, order, push, remote writes) need exact-item Wed confirmation.

Route to existing skills. A user-invoked skill must not call another user-invoked skill: name it and tell Wed to run it. Report the selected playbook, level, routed skills, and any skipped step reason.
