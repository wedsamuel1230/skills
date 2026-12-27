# Memory Bank

This directory contains persistent context files for AI-assisted development sessions.

## Files

| File | Purpose | Scope |
|------|---------|-------|
| `projectbrief.md` | Goals, constraints, stakeholders, lessons | `[ALWAYS]` |
| `activeContext.md` | Current focus, blockers, recovery | `[SESSION]` |
| `SESSION.md` | Session log (append-only full history) | `[SESSION]` |
| `SESSION-INDEX.md` | Compact index of current + archived SESSION entries | `[SESSION]` |
| `master-plan.md` | Milestones and roadmap | `[ALWAYS]` |
| `logs/` | Daily session logs | `[SEARCH]` |
| `archive/` | Archived entries | `[SEARCH]` |
| `plans/` | Implementation plans | `[SEARCH]` |

## Usage

1. Fast path: read `activeContext.md` + `SESSION-INDEX.md`, then only the latest `SESSION.md` entry. Full order: `projectbrief.md` → `activeContext.md` → `SESSION-INDEX.md` → latest `SESSION.md` entry → `master-plan.md`.
2. Update `activeContext.md` as focus changes; keep `SESSION-INDEX.md` current.
3. Append to `SESSION.md` at session start/end (archive old entries to `archive/sessions-YYYY.md` when over 20; update the index).
4. Store plans in `plans/` directory.

---
*Created: 2026-11-30*
