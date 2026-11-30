# Principles (constitution)

The non-negotiables every stage is evaluated against. Every item names its check.

1. **Evidence before done.** No completion claim without a named command and its output.
   Check: every `Verified` field names a command and a result.
2. **One stage, one owner, one gate.** A stage has one accountable skill or role and one gate; it may write several artifacts.
   Check: the stage table in `PIPELINE.md` names one owner and one gate per row.
3. **Plans live under `memory-bank/plans/<date>-<feature>/`.** Specs, tickets, plans, TDD cards, discovery, risks and verification all go there.
   Check: `find . -maxdepth 2 -type f -name 'spec.md' -not -path './memory-bank/plans/*' -not -path './templates/*'` returns nothing.
4. **Research cites primary sources.** Findings in `research/` carry a URL per claim; uncertainty is marked `[INFERENCE]`.
   Check: every finding row in a research note has a source or an explicit `[INFERENCE]`.
5. **No publication without confirmation.** Push, merge, send, spend, delete and permission changes need Wed's explicit OK.
   Check: no push/merge commit exists without a recorded confirmation.
6. **Skills are snapshots.** Bundled skill folders are refreshed from upstream, never edited in place.
   Check: `git diff` on a skill folder after refresh shows upstream content only.
7. **One repo, one memory bank.** Do not create a second `memory-bank/` for the same repo.
   Check: `find . -path ./memory-bank-management -prune -o -name memory-bank -type d -print | wc -l` returns 1.
8. **Clean state between sessions.** End each session with a green suite, a commit, and `activeContext.md` naming the next action.
   Check: the SESSION entry's `Verified` and `activeContext.md` agree.
