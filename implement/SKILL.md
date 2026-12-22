---
name: implement
description: "Manual-only. Implement one approved piece of work from a spec or ticket set, starting from the ticket and using TDD at agreed seams. Do not use for authoring specs or tickets, standalone TDD reference, or diff review. \u5ee3\u6771\u8a71\uff1a\u7167 ticket \u5be6\u4f5c\u843d code\u3002"
disable-model-invocation: true
---

Implement the work described by the user in the spec or tickets.

If the user passes a ticket reference, fetch it (and its spec, if any) from the issue tracker and state its title before starting. If the reference is ambiguous, ask.

Call the Skill tool with "tdd" where possible, at pre-agreed seams.

Run typechecking regularly, single test files regularly, and the full test suite once at the end.

Once done, commit your work to the current branch.

Then call the Skill tool with "code-review" to review all commits made in this session. Commit any fixes on top.
