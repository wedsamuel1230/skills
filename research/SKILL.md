---
name: research
description: "Investigate a question against high-trust primary sources and capture cited findings as a Markdown file in the repo, via a background agent. Use for topic research, docs or API facts, or delegated reading. Do not use for interviewing, specs, tickets, or code review. \u5ee3\u6771\u8a71\uff1a\u6435 primary sources \u7814\u7a76\u3002"
---

Spin up a **background agent** to do the research, so you keep working while it reads. Start it with a fresh context window.

Its job:

1. Investigate the question against **primary sources** (official docs, source code, specs, first-party APIs), not a secondary write-up of them. Follow every claim back to the source that owns it.
2. Write the findings to a single Markdown file, citing each claim's source.
3. Save it where the repo already keeps such notes; match the existing convention, and if there is none, put it somewhere sensible and say where.
