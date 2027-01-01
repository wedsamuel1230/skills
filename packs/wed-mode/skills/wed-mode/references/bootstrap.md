# Lightweight bootstrap

`wed-mode` needs only a small amount of context at session start: the
principles index pointer and the L1/L2/L3 ladder. Do not inject the seven
playbooks or all contracts up front; load the selected playbook on demand.

## Portable block

Copy the block between the markers verbatim. Keep it under 1600 characters.
Re-inject the same block after context compaction.

<!-- wed-bootstrap:start -->
# wed-mode bootstrap (light)

Read `references/principles/index.md` first.

Pick exactly one playbook: pcb-review, fyp-debug, stt-tts, competition, repo-cleanup, ig-audit, generic.
Copy its steps verbatim into the todo; skipped steps keep an explicit skip reason.

Levels: L1 build+verify; L2 grill->plan->build->verify; L3 full pipeline + plan gate. L3 is never downgraded.
Low confidence -> Wed.
Router rule: how -> why -> edit.
Dangerous ops (install/delete/purchase/login/publish/register/order/push/remote writes) need exact-item Wed confirmation; Jev never authorizes them.
Manual user-invoked skills are named for Wed to run, never called by another user-invoked skill; model-invoked skills may be called.
<!-- wed-bootstrap:end -->

## Session-start injection

- On a new session, inject only the block above (index + L1/L2/L3 + router
  essentials). Do not inject the full pipeline or every contract.
- After compaction, re-inject the same block so the router rule and
  dangerous-operation boundary survive context loss.
- The user may invoke `wed-mode` explicitly at any time; injection is a
  reminder, not an automatic mode switch.

## Optional host hook notes

Hosts differ. There is no universal hook mechanism, and this pack does not
claim one. If the host supports project instructions or a session hook, add a
short pointer that tells the agent to paste the portable block at session
start and after compaction. Examples of where such a pointer might live:

- a project `AGENTS.md` or `CLAUDE.md` "session start" section;
- an OpenCode/agent config instruction block;
- a host-supported pre-session or post-compaction hook.

If the host has no such hook, paste the block manually at session start and
again after compaction. Do not describe a host hook as installed unless you
verified it in that host.
