"""Independent contract test for Ledgerly count feature (T1 service + T2 CLI).

Usage: python contract_test.py <repo_path>
Runs outside the repo and imports the repo's ledgerly package.
"""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from pathlib import Path

REPO = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(REPO))

from ledgerly.models import ValidationError  # noqa: E402
from ledgerly.service import LedgerService  # noqa: E402

RESULTS: list[tuple[str, bool, str]] = []


def check(name: str, cond: bool, detail: str = "") -> None:
    RESULTS.append((name, bool(cond), detail))
    print(("PASS" if cond else "FAIL") + " " + name + (f" ({detail})" if detail and not cond else ""))


def expect_raises(name: str, fn) -> None:
    try:
        fn()
    except ValidationError:
        check(name, True)
    except Exception as exc:  # noqa: BLE001
        check(name, False, f"wrong exception {type(exc).__name__}: {exc}")
    else:
        check(name, False, "no exception raised")


def run_cli(data_path: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, "-m", "ledgerly", "--data", str(data_path), *args],
        cwd=str(REPO),
        capture_output=True,
        text=True,
        timeout=60,
    )


def main() -> int:
    with tempfile.TemporaryDirectory() as tmp:
        ledger = Path(tmp) / "ledger.json"
        service = LedgerService.open(ledger)
        service.initialize()
        service.add_transaction(amount="12.50", kind="expense", category="Food", description="Lunch", entry_date="2026-12-05")
        service.add_transaction(amount="8.00", kind="expense", category="food", description="Coffee", entry_date="2026-12-06")
        service.add_transaction(amount="50.00", kind="expense", category="Transport", description="Train", entry_date="2026-12-10")
        service.add_transaction(amount="500.00", kind="income", category="Salary", description="Paycheck", entry_date="2026-12-01")

        # --- Service contract (T1) ---
        check("service has count_transactions", hasattr(service, "count_transactions"))
        if hasattr(service, "count_transactions"):
            all_count = service.count_transactions()
            check("service unfiltered count == 4", all_count == 4, repr(all_count))
            check("service unfiltered count == len(list)", all_count == len(service.list_transactions()))
            check("service category filter is case-insensitive", service.count_transactions(category="food") == 2,
                  repr(service.count_transactions(category="food")))
            check("service kind filter", service.count_transactions(kind="income") == 1,
                  repr(service.count_transactions(kind="income")))
            check("service account_id filter (default account)", service.count_transactions(account_id="acc-checking") == 4)
            check("service unknown account filter == 0", service.count_transactions(account_id="acc-missing") == 0)
            check("service start_date filter", service.count_transactions(start_date="2026-12-06") == 2,
                  repr(service.count_transactions(start_date="2026-12-06")))
            check("service end_date filter", service.count_transactions(end_date="2026-12-05") == 2,
                  repr(service.count_transactions(end_date="2026-12-05")))
            combined = service.count_transactions(
                account_id="acc-checking", category="food", kind="expense",
                start_date="2026-12-05", end_date="2026-12-06",
            )
            check("service combined filters", combined == 2, repr(combined))
            check("service count equals len(list) combined",
                  combined == len(service.list_transactions(
                      account_id="acc-checking", category="food", kind="expense",
                      start_date="2026-12-05", end_date="2026-12-06")))
            expect_raises("service invalid kind raises ValidationError", lambda: service.count_transactions(kind="transfer"))
            expect_raises("service start>end raises ValidationError",
                          lambda: service.count_transactions(start_date="2026-12-10", end_date="2026-12-01"))
            expect_raises("service blank category raises ValidationError", lambda: service.count_transactions(category="   "))
            expect_raises("service bad date raises ValidationError", lambda: service.count_transactions(start_date="2026-13-99"))

        # --- CLI contract (T2) ---
        proc = run_cli(ledger, "count")
        check("cli count exit 0", proc.returncode == 0, proc.stderr.strip())
        check("cli count default output contains 4", "4" in proc.stdout, proc.stdout.strip())

        proc = run_cli(ledger, "count", "--json")
        check("cli count --json exit 0", proc.returncode == 0, proc.stderr.strip())
        try:
            parsed = json.loads(proc.stdout)
        except Exception as exc:  # noqa: BLE001
            parsed = None
            check("cli count --json parses", False, str(exc))
        else:
            check("cli count --json parses", True)
        check("cli count --json exact {'count': 4}", parsed == {"count": 4}, repr(parsed))

        filter_cases = [
            (["--category", "food"], {"count": 2}),
            (["--kind", "income"], {"count": 1}),
            (["--account", "acc-checking"], {"count": 4}),
            (["--account", "acc-missing"], {"count": 0}),
            (["--from", "2026-12-06", "--to", "2026-12-10"], {"count": 2}),
            (["--category", "food", "--kind", "expense", "--from", "2026-12-05", "--to", "2026-12-06"], {"count": 2}),
        ]
        for opts, expected in filter_cases:
            proc = run_cli(ledger, "count", *opts, "--json")
            try:
                got = json.loads(proc.stdout) if proc.returncode == 0 else None
            except Exception:  # noqa: BLE001
                got = None
            check(f"cli count {' '.join(opts)} exit 0", proc.returncode == 0, proc.stderr.strip())
            check(f"cli count {' '.join(opts)} --json == {expected}", got == expected, repr(got))
            list_proc = run_cli(ledger, "list", *opts, "--json")
            try:
                listed = json.loads(list_proc.stdout).get("transactions", [])
            except Exception:  # noqa: BLE001
                listed = None
            check(f"cli count {' '.join(opts)} matches list length",
                  listed is not None and got == {"count": len(listed)}, f"count={got!r} list={listed!r}")

        invalid_cases = [
            ("invalid kind", ["count", "--kind", "transfer"]),
            ("invalid date", ["count", "--from", "2026-13-99"]),
            ("from after to", ["count", "--from", "2026-12-10", "--to", "2026-12-01"]),
            ("blank category", ["count", "--category", "   "]),
        ]
        for label, argv in invalid_cases:
            proc = run_cli(ledger, *argv)
            check(f"cli count {label} exit 2", proc.returncode == 2,
                  f"rc={proc.returncode} out={proc.stdout.strip()!r} err={proc.stderr.strip()!r}")
            check(f"cli count {label} stderr non-empty", bool(proc.stderr.strip()), repr(proc.stderr))

    failed = [name for name, ok, _ in RESULTS if not ok]
    print(f"\nTOTAL {len(RESULTS)} checks, {len(RESULTS) - len(failed)} passed, {len(failed)} failed")
    if failed:
        print("FAILED:", "; ".join(failed))
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
