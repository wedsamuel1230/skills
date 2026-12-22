---
name: verify-ledgerly
description: "Use when verifying ledgerly after a change: launches it, runs diagnostics, drives its features, records evidence and cleans up. Do not use for unrelated apps, general code review or planning."
disable-model-invocation: true
---

# Verify ledgerly

**App:** ledgerly
**Slug:** ledgerly
**Created:** 2026-12-23

## Overview

Project-local verification playbook for **ledgerly** (Python stdlib CLI + HTTP API + static web UI; no dependencies). Use it after changes to prove the app launches, behaves as required and has not regressed. Keep scripted proof separate from manual/human proof. All commands are run from the Ledgerly repository root with `PYTHONDONTWRITEBYTECODE=1` so no `__pycache__` is left behind.

## Launch

Use a temporary data file so the repository `data/` directory is untouched.

- Build and start commands (Windows Git Bash / POSIX shell):
  ```bash
  TMPDIR="$(mktemp -d)"
  export LEDGERLY_DATA="$TMPDIR/ledgerly.json"
  export PYTHONDONTWRITEBYTECODE=1
  python -m ledgerly init --name "Verify Ledgerly"
  python -m ledgerly add --amount 12.50 --kind expense --category Food --description 'Lunch, "with Sam"' --date 2026-12-05
  python -m ledgerly add --amount 7.25 --kind expense --category food --description 'Coffee' --date 2026-12-20
  python -m ledgerly add --amount 1000 --kind income --category Salary --description 'Paycheck' --date 2026-12-01
  python -m ledgerly serve --host 127.0.0.1 --port 8765
  ```
- Required environment/config/fixtures: Python 3.11+; Node 22+ only for `node --check web/app.js`; optional Chrome for scripted CDP checks. No packages, no network, no build step.
- Expected healthy state: `init` prints `Initialized ledger at ...` and `Default account: acc-checking (...)`; `serve` prints `Ledgerly is running at http://127.0.0.1:8765`; `GET /api/health` returns `{"status":"ok","initialized":true}`. Choose another port if 8765 is busy; never leave the process running.
- Known preconditions/ports: run from repo root; use a unique temp ledger; do not modify `data/ledgerly.json`.

## Doctor

Run these diagnostics before driving the app; each fails automatically when unhealthy.

- Runtime and dependency versions:
  ```bash
  python --version          # expect Python 3.11+
  node --version            # expect Node 18+; optional if node absent, note it
  python -c "import ledgerly, sys; print(ledgerly.__version__)"
  ```
- Config/schema checks:
  ```bash
  python scripts/check.py   # compile in memory + 60 unittest tests + CLI --help smoke; expect exit 0
  ```
- Repository/hygiene checks:
  ```bash
  git status --short        # expect clean working tree before and after
  git ls-files | grep -E '__pycache__|\.pyc$' || echo "no tracked pycache"
  find . -path './.git' -prune -o -name '__pycache__' -type d -print
  ```
- Connectivity/health after launch:
  ```bash
  curl -sS http://127.0.0.1:8765/api/health
  curl -sS http://127.0.0.1:8765/api/accounts
  ```
- Log locations: the server writes request logs to stdout (unless launched with `quiet`); there is no log file. Expected clean startup line is `Ledgerly is running at http://127.0.0.1:PORT`.

## Drive

Exercise the main user and API paths after launch:

- CLI read/export happy paths:
  ```bash
  python -m ledgerly list --json
  python -m ledgerly summary --month 2026-12
  python -m ledgerly export > /tmp/ledger.json
  python -m ledgerly export --format csv --category food --kind expense > /tmp/food.csv
  python -m ledgerly export --format csv --from 2026-12-01 --to 2026-12-31 -o /tmp/december.csv
  ```
  Expected: JSON parses with keys `accounts, budgets, transactions, version`; CSV stdout has no `\r` bytes, ends `\n`, header `id,date,account_id,kind,category,description,amount`, two-decimal amounts `7.25`, `12.50`; CSV file mode stdout is empty and stderr is exactly `Exported CSV to FILE`; file bytes are UTF-8 LF without BOM.
- CLI error/edge paths:
  ```bash
  python -m ledgerly export --format csv --kind transfer    # expect exit 2, stdout empty, stderr starts "error:"
  python -m ledgerly export --format csv --from 2026-12-10 --to 2026-12-01  # exit 2, error:
  python -m ledgerly export --format csv --category Nothing # exit 0, header line only + newline
  ```
  Corrupt the temp ledger (`printf '{broken' > "$LEDGERLY_DATA"`) and expect exit 1 with `not valid JSON` in stderr for any command; restore/reseed afterward.
- HTTP paths (live server or `create_server("127.0.0.1", 0, tmp_path)`):
  ```bash
  curl -sS 'http://127.0.0.1:8765/api/transactions?kind=expense&category=food'
  curl -sS -D - 'http://127.0.0.1:8765/api/transactions/export.csv?kind=expense&category=food' -o /tmp/http.csv
  curl -sS -o /dev/null -w '%{http_code}\n' 'http://127.0.0.1:8765/api/transactions/export.csv?kind=transfer'   # 400
  curl -sS -o /dev/null -w '%{http_code}\n' -X POST 'http://127.0.0.1:8765/api/transactions/export.csv' # 404
  curl -sS -D - -o /dev/null -X DELETE 'http://127.0.0.1:8765/api/transactions/export.csv'                # 405, Allow: GET, POST, PUT
  ```
  Expected `200` CSV headers: `Content-Type: text/csv; charset=utf-8`, `Content-Disposition: attachment; filename="ledgerly-transactions.csv"`, `Cache-Control: no-store`, byte-accurate `Content-Length`; no BOM/CR; rows match `GET /api/transactions`; empty query result is header + newline; invalid filters `400` JSON; storage corruption `500` JSON; static assets and `/api/transactions` unchanged.
- Web UI paths (scripted Chrome CDP or manual):
  ```bash
  python scripts/new_verification_skill.py ledgerly   # refresh this skill only when intended
  node --check web/app.js                             # expect exit 0
  # Open http://127.0.0.1:8765, set Category="Food" (do not press Apply), Kind="expense", click Export CSV.
  ```
  Expected scripted/browser observations: button `#filter-export` is `type="button"` with text `Export CSV`, inside `#filter-form`, `aria-describedby="export-hint"`, hint mentions shown category/kind; request `/api/transactions/export.csv?category=Food&kind=expense` with `Accept: text/csv`; download named `ledgerly-transactions.csv` byte-identical to endpoint; page URL/filters/table preserved; button disabled (`aria-busy=true`) while preparing and re-enabled after success/error; induced `400`/`500` JSON error shown in `#transactions-error` (`role="alert"`); at 390x844 viewport no horizontal overflow (`documentElement.scrollWidth <= innerWidth`), button visible/enabled, filters one column.
- Inputs/fixtures needed: temp ledger with at least two Food expenses (one with comma/quote/newline description and small amount `0.05` or `7.25`), one Transport expense, one income; see Launch commands.
- Capture after each path: exact stdout/stderr bytes for CLI, HTTP status/headers/body or hash, Chrome JSON/DOM observations, command exit codes, and date/operator.

## Evidence

Record each check with the command or observation, the result, and the date/operator. Never present manual evidence as automated proof.

### Scripted evidence

Checks a machine can run and that can fail automatically:

- Command or test:
  ```bash
  PYTHONDONTWRITEBYTECODE=1 python scripts/check.py
  PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -v
  node --check web/app.js
  PYTHONDONTWRITEBYTECODE=1 python scripts/validate_memory_bank.py .
  PYTHONDONTWRITEBYTECODE=1 python scripts/eval_skills.py --static
  PYTHONDONTWRITEBYTECODE=1 python scripts/eval_skills.py --outcome
  PYTHONDONTWRITEBYTECODE=1 python scripts/verify_feature.py memory-bank/plans/2026-12-23-csv-export
  ```
- Expected passing output / exit code: `Compiled 17 Python files in memory.`, `Ran 60 tests ... OK`, `All checks passed.` (exit 0); `node --check` exit 0; validator `N passed, 0 failed`; eval `static: 48/48 checks passed, 0 failed` / `outcome: 7 passed, 0 failed, 0 pending` (exit 0); feature gates `PASS F1` ... `PASS F10`, `feature: 2026-12-23-csv-export` (exit 0).
- Where the result is recorded: `memory-bank/plans/2026-12-23-csv-export/evidence/verify-2026-12-23.md` (Verify + remediation), `evidence/build-2026-12-23.md` (build + F1/F2 red/green), `evidence/mobile-390-2026-12-23.json` (scripted 390px Chrome JSON), `evidence/kit-exercise-2026-12-23.md`.

### Human/hardware evidence

Manual measurements, HIL, oscilloscope/logic-analyzer traces, visual inspection or physical checks:

- Check to perform manually: human visual styling review of the Transactions filter row/Export CSV button/hint at desktop and 390px mobile widths, and opening an exported CSV (including a description with newline, comma, and quote) in a spreadsheet application.
- Measurement or observation and acceptance threshold: button/hint readable and aligned with existing design without horizontal scrolling; spreadsheet opens rows in correct columns with LF-quoted multiline description intact.
- Operator, date and tool used: **Manual: not performed (parked; no human operator)** — owner Wed. The scripted headless Chrome check covers DOM/download/error/390px layout only and is not human visual proof.

Label every item in this section as **manual**; it cannot be graded as automated proof.

## Cleanup

- Stop processes and release devices: stop `python -m ledgerly serve` (Ctrl+C); for scripted checks, call `server.shutdown(); server.server_close()` and join the thread; verify the port is free.
- Reset state, temp files or fixtures: delete the temp ledger directory, temp CSV/JSON outputs, Chrome temp `--user-data-dir` and download directories; never touch `data/ledgerly.json`.
- Restore config or hardware settings: none; unset `LEDGERLY_DATA` if it was exported only for this run; set `PYTHONDONTWRITEBYTECODE=1` for all Python commands.
- Remove generated caches: `find . -path './.git' -prune -o -name '__pycache__' -type d -print -exec rm -rf {} +`; confirm `git ls-files | grep -E '__pycache__|\.pyc$'` returns nothing and `git status --short` is clean.
- Note any leftover risk or parked question: human manual visual/mobile inspection and spreadsheet-open checks remain parked (`Manual: not performed`); follow-up fresh-context re-review of the current HEAD belongs to the verifying orchestrator, not this playbook.

## Feature map / regression

| Feature | Scripted check | Manual / hardware check | Last result (date, operator) |
|---|---|---|---|
| Service CSV contract, quoting, amounts, empty result | `python scripts/verify_feature.py memory-bank/plans/2026-12-23-csv-export` (F1–F3); `tests/test_service.py` | Spreadsheet open of multiline/quoted CSV (parked, not performed) | PASS 2026-12-23 scripted remediation worker |
| Filter parity and invalid filters | Gate F2, F6, F7; `tests/test_service.py`, `tests/test_cli.py`, `tests/test_server.py` | None (API/CLI only) | PASS 2026-12-23 scripted |
| Description newline policy / schema invariant | Gate F4; `tests/test_models.py`, `tests/test_storage.py` | None | PASS 2026-12-23 scripted |
| CLI JSON unchanged | Gate F5; `tests/test_cli.py::test_export_json_default_and_format_json_unchanged` | None | PASS 2026-12-23 scripted |
| CLI CSV stdout raw UTF-8 LF bytes + file mode | Gate F6 (subprocess); `tests/test_cli.py::test_export_csv_stdout_raw_bytes_are_lf_with_stored_description` | None (raw bytes checked) | PASS 2026-12-23 scripted |
| HTTP CSV endpoint/headers/errors/methods | Gate F7; `tests/test_server.py` | None | PASS 2026-12-23 scripted |
| Web UI Export CSV button, Visible Filters, download, disabled/error, 390px layout | Gate F8; scripted headless Chrome CDP (`evidence/verify-2026-12-23.md`, `evidence/mobile-390-2026-12-23.json`) | Human visual styling/mobile inspection: **Manual: not performed (parked; no human operator)** | PASS scripted 2026-12-23; manual parked |
| Docs/claims, 60-test count, gates | Gate F9, F10; `validate_memory_bank.py`; `eval_skills.py --static/--outcome` | None | PASS 2026-12-23 scripted |

Regression rule: rerun the listed scripted checks after each relevant change. A newly found bug gets a check that fails on the old code before the fix, placed at the cheapest layer that catches it (architecture -> types -> lint -> test -> docs).
