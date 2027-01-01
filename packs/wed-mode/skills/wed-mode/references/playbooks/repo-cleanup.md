# Repo cleanup playbook

Use for repository tidy-up: dead files, duplicates, stale docs, structure,
formatting or small safe refactors. Do not use for a feature build or for a
rewrite disguised as cleanup.

## Gates

| Gate | PASS condition | Blocks on |
|---|---|---|
| G0 Baseline | Branch/HEAD, working tree state and relevant test/build baseline recorded | Unknown uncommitted work or no baseline |
| G1 Inventory | Every candidate file/dir has keep/edit/delete/archive decision and evidence | Unexplained deletion candidates |
| G2 Authorization | Exact delete/remove/push items confirmed by Wed | No exact-item Wed confirmation |
| G3 Cleanup batches | Each batch is small, scoped and behavior-preserving unless explicitly agreed | Mixed behavior changes or huge unreviewable batch |
| G4 Verification | Targeted checks pass after each batch with fresh receipts | Stale checks or unexplained failures |
| G5 Report | Diff, deleted items, checks and rollback notes are recorded | Missing rollback or unrecorded deletion |

## Owner

- **Wed**: deletion approval, priority, behavior changes and remote push.
- **Agent**: inventory, reference searches, small edits, checks and reports.

## Steps (copy verbatim into todo)

1. Record branch/HEAD, working-tree state and a baseline of relevant tests/builds or checks.
2. Inventory candidate files/directories and classify each as keep, edit, delete or archive with evidence.
3. Before proposing deletion, search for references, entry points and docs links; note results.
4. Separate behavior-preserving cleanup from any behavior change; ask Wed before mixing them.
5. Present exact delete/rename/move items and require exact-item Wed confirmation before removing anything.
6. Apply cleanup in small batches with clear file groups and a rollback note.
7. After each batch run the targeted checks and record fresh command results.
8. Check docs/links and config paths affected by moves or deletes.
9. Scan the diff for secrets, local-only files and unrelated edits; remove accidental changes.
10. Report diff/status, deleted items, verification receipts and anything left undone; push only after exact Wed confirmation.

## Verification surface

- `git status` / `git diff` readback for the final scope.
- Targeted tests/build or lint checks relevant to touched files (fresh run).
- Reference search proving no live caller/import remains for deleted files.
- Link/path checks for moved docs and config.
- Secret/local-file scan of the diff.

## What must be logged

- Baseline branch/HEAD, status and relevant check outputs.
- Inventory decisions with reasons and reference-search evidence.
- Exact delete/rename items confirmed by Wed (or blocker).
- Batch diffs and fresh verification receipts after each batch.
- Secrets/local-file scan result.
- Remaining risk and rollback instructions.

## Routing hints

Use installed skills by invocation type; name manual skills for Wed. If the
cleanup touches a failure, read
[../contracts/verification-receipts.md](../contracts/verification-receipts.md)
and record fresh evidence. Never run destructive git commands; only act on
exact confirmed items.
