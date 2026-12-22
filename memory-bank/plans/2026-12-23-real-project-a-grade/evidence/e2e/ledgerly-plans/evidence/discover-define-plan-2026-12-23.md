# Discover, Define, Plan evidence — CSV export — 2026-12-23

Project: `D:/Github/skills-e2e-project-2026-12-23` (Ledgerly)
Scope: Recover, Triage, Discover, Define, Plan only. No production CSV code was written. No push.

## Recover note

Read `RULES.kit.md` (`RULES.md` is not present; the kit supplies `RULES.kit.md`), `PIPELINE.md`, `AGENTS.kit.md`, `memory-bank/activeContext.md`, `memory-bank/SESSION.md`, `memory-bank/projectbrief.md`, `memory-bank/master-plan.md`, and `docs/agents/domain.md`, `docs/agents/issue-tracker.md`, `docs/agents/triage-labels.md`. Also read the installed stage commands and skills used below.

- **Current state:** Ledgerly baseline is green; 39 tests pass; no CSV code exists. Memory bank was the adoption skeleton; `activeContext.md` pointed at creating the first feature plan and beginning at Recover. Local-markdown tracker configured under `.scratch/`; domain docs configured as single-context (`GLOSSARY.md` + `docs/adr/`).
- **Blockers:** none.
- **Last verified:** baseline `python scripts/check.py` -> 39 tests OK, exit 0; `python scripts/validate_memory_bank.py .` -> 9 passed, 0 failed, exit 0; `python scripts/eval_skills.py --static` -> 48/48, exit 0.
- **Next action after Recover:** triage `docs/FEATURE_REQUEST.md`, then Discover/Define/Plan in one context.

## Skills and commands used

- Recover: `.opencode/commands/recover.md` body, `memory-bank-management` conventions.
- Triage: `.agents/skills/triage/SKILL.md` and `AGENT-BRIEF.md`; `docs/agents/issue-tracker.md`, `docs/agents/triage-labels.md`.
- Discover: `.agents/skills/grilling/SKILL.md`, `grill-with-docs/SKILL.md`, `domain-modeling/SKILL.md` (with `GLOSSARY-FORMAT.md`, `ADR-FORMAT.md`), `research/SKILL.md`, `codebase-design/SKILL.md`; `.opencode/commands/discover.md`.
- Define: `.agents/skills/to-spec/SKILL.md`; `.opencode/commands/define.md`.
- Plan: `.agents/skills/to-tickets/SKILL.md`; `.opencode/commands/plan.md`.
- Templates used: `templates/discovery.md`, `templates/spec.md`, `templates/tickets.md`, `templates/plan.md`, `templates/principles.md`, `templates/risks.md`, `templates/tdd.md`.
- Primary sources verified during research: https://docs.python.org/3/library/csv.html, https://www.rfc-editor.org/rfc/rfc4180.html, https://www.rfc-editor.org/rfc/rfc6266.html (read 2026-12-23; citations recorded in `research/`).

## Skipped harness steps

Skipped in this harness: slash-command autoload for `/recover`, `/discover`, `/define`, `/plan`. The worker harness has no interactive slash-command loader; the corresponding `.opencode/commands/*.md` bodies were read and followed directly.

Skipped in this harness: live owner interview rounds from `grilling` and owner seam confirmation from `to-spec`/`to-tickets`. The worker harness has no interactive owner channel; the decision frontier was resolved from `docs/FEATURE_REQUEST.md`, the existing code/tests, and the assignment's explicit decisions. Every decision and owner is recorded in `discovery.md`; human sign-off remains the Build approval gate.

Skipped in this harness: copying playbook steps into a todo tool. This worker harness has no todo tool; stage steps were followed from `PIPELINE.md` and the stage command bodies.

Skipped in this harness: live browser UI verification for the web export control. The UI feature is not implemented in Discover/Define/Plan; ticket 04 specifies the manual browser checks for Build.

Skipped in this harness: git push. Local commits only, per instructions.

## Triage summary

`docs/FEATURE_REQUEST.md` was classified as **enhancement** and moved to **ready-for-agent**, routed to the multi-session pipeline because it spans the domain model, service, CLI, HTTP API, web UI, tests, and docs. Codebase redundancy check: no CSV formatter, route, button, or test exists; only JSON `export_snapshot()` and CLI JSON export exist. Prior-rejection check: `.out-of-scope/` does not exist. Claim verified against baseline: 39 tests green, no CSV code. Published `.scratch/csv-export/triage.md` with the triage disclaimer and agent brief.

## Artifacts

- Root glossary: `GLOSSARY.md`
- ADRs: `docs/adr/0001-descriptions-allow-line-breaks.md`, `docs/adr/0002-csv-export-shared-service-formatter.md`
- Plan folder: `memory-bank/plans/2026-12-23-csv-export/`
  - `discovery.md`
  - `research/python-csv-format-2026-12-23.md`
  - `research/http-csv-delivery-2026-12-23.md`
  - `spec.md`
  - `tickets.md`
  - `plan.md`
  - `principles.md`
  - `risks.md`
  - `tdd.md`
  - `evidence/discover-define-plan-2026-12-23.md` (this file)
- Local-markdown tracker: `.scratch/csv-export/`
  - `triage.md`
  - `spec.md` (published mirror; canonical detailed spec is `memory-bank/plans/2026-12-23-csv-export/spec.md`)
  - `issues/01-description-line-breaks-and-csv-service.md`
  - `issues/02-cli-csv-export.md`
  - `issues/03-http-csv-endpoint.md`
  - `issues/04-web-ui-export-csv.md`
  - `issues/05-docs-and-cross-surface-verification.md`
- Bank updates: `memory-bank/activeContext.md` (post-planning state), `memory-bank/SESSION.md` (appended entry).

## Decisions resolved

1. **Description newline conflict:** descriptions accept `\n`; `\r\n` and `\r` normalize to `\n`; all other control characters remain rejected; categories and account names keep the existing ban; no `STATE_VERSION` bump; JSON already round-trips newlines. Recorded in ADR-0001, glossary, spec, and tickets 01/05. This satisfies the feature request's newline round-trip requirement rather than documenting a deviation.
2. **CSV contract seam:** one `LedgerService.export_transactions_csv(...) -> str` reuses `list_transactions` for filter parity/ordering/validation and renders the fixed header, ISO dates, unsigned two-decimal major-unit amounts, standard-library `csv` quoting, `\n` endings, UTF-8 without BOM, and trailing newline. Recorded in ADR-0002.
3. **CLI confirmation stream/wording:** JSON mode unchanged (`Exported ledger to PATH` on stdout). CSV stdout mode prints only CSV. CSV `-o FILE` leaves stdout empty and prints exactly `Exported CSV to PATH` to stderr. Export `--kind` validates through the service so invalid kind returns exit `2` with `error:` on stderr.
4. **UI filter source:** **Visible Filters** — the trimmed category input and kind select currently shown in the form at click time, even if Apply was not pressed; shared query builder; muted hint documents it.
5. **`Content-Disposition` filename:** fixed `ledgerly-transactions.csv`; no client-supplied suffix; avoids header injection. Response also sets `Content-Type: text/csv; charset=utf-8` and `Cache-Control: no-store`.
6. **Extra filters:** amount range, text search, and other new filters are out of scope; existing list filter surface is kept. Parked non-goals with owner Wed.
7. **Tracker choice:** canonical detailed spec and tickets live under `memory-bank/plans/2026-12-23-csv-export/`; `.scratch/csv-export/spec.md` is a published mirror; issues are one file per ticket under `.scratch/csv-export/issues/` with `Status:` and `Blocked by:` lines.

## Ticket graph

- 01 Description line breaks and shared CSV service formatter — blocked by none.
- 02 CLI CSV export — blocked by 01.
- 03 HTTP CSV endpoint — blocked by 01.
- 04 Web UI Export CSV — blocked by 03.
- 05 Documentation and cross-surface verification — blocked by 02, 03, 04.

Frontier: 01. No open discovery frontier; parked non-goals have owner Wed.

## Commands and results

### Baseline (before writing artifacts)

```text
$ python scripts/check.py
Ran 39 tests in 4.283s
OK
Unit tests passed.
CLI --help smoke check passed.
All checks passed.
exit=0

$ python scripts/validate_memory_bank.py .
9 passed, 0 failed
exit=0

$ python scripts/eval_skills.py --static
static: 48/48 checks passed, 0 failed
exit=0
```

### After writing artifacts

```text
$ python scripts/check.py
Ran 39 tests in 4.266s
OK
Unit tests passed.
CLI --help smoke check passed.
All checks passed.
exit=0

$ python scripts/validate_memory_bank.py .
PASS  memory-bank/logs/
PASS  memory-bank/archive/
PASS  memory-bank/plans/
PASS  projectbrief.md
PASS  activeContext.md
PASS  SESSION.md
PASS  master-plan.md
PASS  README.md
PASS  plans/2026-12-23-csv-export/discovery.md
PASS  plans/2026-12-23-csv-export/evidence/adoption-2026-12-23.md
PASS  plans/2026-12-23-csv-export/plan.md
PASS  plans/2026-12-23-csv-export/principles.md
PASS  plans/2026-12-23-csv-export/research/http-csv-delivery-2026-12-23.md
PASS  plans/2026-12-23-csv-export/research/python-csv-format-2026-12-23.md
PASS  plans/2026-12-23-csv-export/risks.md
PASS  plans/2026-12-23-csv-export/spec.md
PASS  plans/2026-12-23-csv-export/tdd.md
PASS  plans/2026-12-23-csv-export/tickets.md
18 passed, 0 failed
exit=0

$ python scripts/eval_skills.py --static
static: 48/48 checks passed, 0 failed
exit=0
```

## Commit

All artifacts were committed in one local commit in Ledgerly (no push). The commit SHA is reported in the handoff message; baseline adoption commit was `73c67ef` (`Record kit adoption and setup evidence`). Production CSV code was not implemented; the next worker starts Build at ticket 01 in a fresh context.
