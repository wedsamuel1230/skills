#!/usr/bin/env python3
"""Feature gates for the 2026-12-23 Ledgerly CSV export verification.

Each gate exercises one requirement group and exits non-zero when the behavior
regresses. Standard library only; all persistence uses temporary directories and
HTTP uses an ephemeral port. Invoked by scripts/verify_feature.py via
features.json.
"""
from __future__ import annotations

import csv
import http.client
import io
import json
import os
import subprocess
import sys
import tempfile
import threading
from contextlib import redirect_stderr, redirect_stdout
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from ledgerly.cli import main as cli_main  # noqa: E402
from ledgerly.models import Account, Transaction, ValidationError  # noqa: E402
from ledgerly.server import create_server  # noqa: E402
from ledgerly.service import LedgerService  # noqa: E402

CSV_HEADER = ["id", "date", "account_id", "kind", "category", "description", "amount"]
CSV_HEADER_LINE = "id,date,account_id,kind,category,description,amount\n"


def parse_csv(text: str) -> list[list[str]]:
    return list(csv.reader(io.StringIO(text, newline="")))


def seeded_service(tmp: str) -> LedgerService:
    service = LedgerService.open(Path(tmp) / "ledger.json")
    service.initialize()
    state = service.store.load()
    state["accounts"].append(Account(id="acc-savings", name="Savings").to_dict())
    service.store.save(state)
    service.add_transaction(
        amount="12.50", kind="expense", category="Food",
        description="Lunch", entry_date="2026-12-05",
    )
    service.add_transaction(
        amount="0.05", kind="expense", category="food",
        description='Coffee, "special"\nline two', entry_date="2026-12-20",
    )
    service.add_transaction(
        amount="1234.50", kind="expense", category="Transport",
        description="Train pass", entry_date="2026-12-10",
    )
    service.add_transaction(
        amount="1000", kind="income", category="Food",
        description="Pay\ncheck", entry_date="2026-12-01",
    )
    service.add_transaction(
        amount="75.00", kind="expense", category="Savings",
        description="Transfer", entry_date="2026-12-07", account_id="acc-savings",
    )
    return service


def gate_f1() -> None:
    """Service CSV contract: header, order, amounts, quoting, LF/no BOM/newline."""
    with tempfile.TemporaryDirectory() as tmp:
        service = seeded_service(tmp)
        text = service.export_transactions_csv()
        assert not text.startswith("\ufeff"), "BOM present"
        assert "\r" not in text, "CR present"
        assert text.endswith("\n"), "missing trailing newline"
        rows = parse_csv(text)
        assert rows[0] == CSV_HEADER, rows[0]
        assert all(len(row) == 7 for row in rows), "ragged rows"
        listed = service.list_transactions()
        assert [row[0] for row in rows[1:]] == [tx.id for tx in listed], "order mismatch"
        by_id = {row[0]: row for row in rows[1:]}
        by_desc = {row[5]: row for row in rows[1:]}
        assert by_desc['Coffee, "special"\nline two'][6] == "0.05"
        assert by_desc["Lunch"][6] == "12.50"
        assert by_desc["Train pass"][6] == "1234.50"
        assert by_desc["Pay\ncheck"][6] == "1000.00"
        assert by_desc["Pay\ncheck"][3] == "income"
        assert by_desc["Pay\ncheck"][1] == "2026-12-01"
        assert '"Coffee, ""special""\nline two"' in text, "quoting mismatch"
        stored = {tx.id: tx for tx in listed}
        quoted_id = by_desc['Coffee, "special"\nline two'][0]
        assert stored[quoted_id].description == 'Coffee, "special"\nline two'
        assert "budgets" not in text and "opening_balance" not in text
        service.set_budget("Food", "25.00")
        assert "budgets" not in service.export_transactions_csv()


def gate_f2() -> None:
    """Filter parity with list_transactions and invalid-filter validation."""
    with tempfile.TemporaryDirectory() as tmp:
        service = seeded_service(tmp)
        filter_sets = [
            {},
            {"account_id": "acc-savings"},
            {"account_id": "acc-missing"},
            {"category": "food"},
            {"category": "  FOOD  "},
            {"kind": "income"},
            {"kind": "expense"},
            {"start_date": "2026-12-05"},
            {"end_date": "2026-12-05"},
            {"start_date": "2026-12-01", "end_date": "2026-12-07"},
            {"category": "food", "kind": "expense", "start_date": "2026-12-05", "end_date": "2026-12-05"},
        ]
        for filters in filter_sets:
            expected = [tx.id for tx in service.list_transactions(**filters)]
            rows = parse_csv(service.export_transactions_csv(**filters))
            assert rows[0] == CSV_HEADER, filters
            assert [row[0] for row in rows[1:]] == expected, filters
        for bad in [
            {"kind": "transfer"},
            {"start_date": "not-a-date"},
            {"end_date": "2026-02-30"},
            {"start_date": "2026-12-10", "end_date": "2026-12-01"},
            {"category": "   "},
        ]:
            try:
                service.export_transactions_csv(**bad)
            except ValidationError:
                pass
            else:
                raise AssertionError(f"invalid filters accepted: {bad}")


def gate_f3() -> None:
    """Empty results still return exactly the header row plus newline."""
    with tempfile.TemporaryDirectory() as tmp:
        service = LedgerService.open(Path(tmp) / "ledger.json")
        service.initialize()
        assert service.export_transactions_csv() == CSV_HEADER_LINE
        assert service.export_transactions_csv(category="Nothing") == CSV_HEADER_LINE


def gate_f4() -> None:
    """Description newline policy; categories and account names stay strict."""
    def tx(description: str, *, category: str = "Food", account_id: str = "acc-checking") -> Transaction:
        return Transaction(
            id="txn_abc123", account_id=account_id, date=date(2026, 12, 5),
            description=description, category=category, kind="expense", amount_cents=1250,
        )

    assert tx("First line\nSecond line").description == "First line\nSecond line"
    assert tx("First line\r\nSecond line").description == "First line\nSecond line"
    assert tx("First line\rSecond line").description == "First line\nSecond line"
    for bad in ["\x00", "\t", "\x0b", "\x0c", "\x1f"]:
        try:
            tx(f"Before{bad}After")
        except ValidationError:
            pass
        else:
            raise AssertionError(f"control char accepted: {bad!r}")
    for kwargs in [{"category": "Food\nDrink"}, {"account_id": "acc-main\nname"}]:
        try:
            tx("ok", **kwargs)
        except ValidationError:
            pass
        else:
            raise AssertionError(f"newline accepted in {kwargs}")
    Account(id="acc-main", name="Main Account")
    try:
        Account(id="acc-main", name="Main\nAccount")
    except ValidationError:
        pass
    else:
        raise AssertionError("account name accepted newline")


def gate_f5() -> None:
    """export_snapshot and default/format=json CLI export remain unchanged."""
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "ledger.json"
        service = LedgerService.open(path)
        service.initialize()
        service.add_transaction(
            amount="12.50", kind="expense", category="Food",
            description="Lunch", entry_date="2026-12-05",
        )
        before = service.export_snapshot()
        service.export_transactions_csv()
        after = service.export_snapshot()
        assert before == after
        assert set(after) == {"version", "accounts", "transactions", "budgets"}
        assert len(after["transactions"]) == 1

        out_default, err_default = io.StringIO(), io.StringIO()
        with redirect_stdout(out_default), redirect_stderr(err_default):
            code = cli_main(["--data", str(path), "export"])
        assert code == 0 and err_default.getvalue() == ""
        default_data = json.loads(out_default.getvalue())
        out_explicit, err_explicit = io.StringIO(), io.StringIO()
        with redirect_stdout(out_explicit), redirect_stderr(err_explicit):
            code = cli_main(["--data", str(path), "export", "--format", "json"])
        assert code == 0 and err_explicit.getvalue() == ""
        explicit_data = json.loads(out_explicit.getvalue())
        assert default_data == explicit_data == after

        json_file = Path(tmp) / "backup.json"
        out_file, err_file = io.StringIO(), io.StringIO()
        with redirect_stdout(out_file), redirect_stderr(err_file):
            code = cli_main(["--data", str(path), "export", "--format", "json", "-o", str(json_file)])
        assert code == 0 and err_file.getvalue() == ""
        assert out_file.getvalue() == f"Exported ledger to {json_file}\n"
        assert json.loads(json_file.read_text(encoding="utf-8")) == after


def gate_f6() -> None:
    """CLI CSV modes via real subprocess raw bytes; LF stdout, file, filters, errors."""
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "ledger.json"

        def run(*args: str) -> subprocess.CompletedProcess[bytes]:
            env = os.environ.copy()
            env["PYTHONDONTWRITEBYTECODE"] = "1"
            return subprocess.run(
                [sys.executable, "-m", "ledgerly", "--data", str(path), *args],
                cwd=str(ROOT),
                env=env,
                capture_output=True,
                check=False,
            )

        def text(data: bytes) -> str:
            return data.decode("utf-8").replace("\r\n", "\n")

        init = run("init")
        assert init.returncode == 0, init.stderr
        adds = [
            ("12.50", "expense", "Food", 'Lunch, "with Sam"\nsecond line', "2026-12-05"),
            ("7.25", "expense", "food", "Coffee", "2026-12-20"),
            ("50.00", "expense", "Transport", "Train pass", "2026-12-10"),
            ("1000", "income", "Food", "Refund", "2026-12-01"),
        ]
        for amount, kind, category, description, day in adds:
            added = run(
                "add", "--amount", amount, "--kind", kind, "--category", category,
                "--description", description, "--date", day,
            )
            assert added.returncode == 0, added.stderr

        completed = run("export", "--format", "csv")
        assert completed.returncode == 0, completed.stderr
        assert completed.stderr == b"", completed.stderr
        raw = completed.stdout
        assert not raw.startswith(b"\xef\xbb\xbf"), "stdout has BOM"
        assert b"\r" not in raw, f"stdout has CR bytes: {raw[:200]!r}"
        assert raw.endswith(b"\n"), "stdout must end with LF"
        expected = LedgerService.open(path).export_transactions_csv()
        assert raw == expected.encode("utf-8"), "raw stdout bytes differ from service CSV"
        rows = parse_csv(raw.decode("utf-8"))
        assert rows[0] == CSV_HEADER and len(rows) == 5
        assert [row[1] for row in rows[1:]] == ["2026-12-20", "2026-12-10", "2026-12-05", "2026-12-01"]
        assert rows[3][5:] == ['Lunch, "with Sam"\nsecond line', "12.50"]
        assert "\r" not in rows[3][5]
        assert rows[4][6] == "1000.00"

        csv_file = Path(tmp) / "december.csv"
        completed = run(
            "export", "--format", "csv", "-o", str(csv_file),
            "--category", "FOOD", "--kind", "expense",
            "--from", "2026-12-01", "--to", "2026-12-31",
        )
        assert completed.returncode == 0, completed.stderr
        assert completed.stdout == b"", completed.stdout
        assert text(completed.stderr) == f"Exported CSV to {csv_file}\n", completed.stderr
        raw = csv_file.read_bytes()
        assert not raw.startswith(b"\xef\xbb\xbf") and b"\r" not in raw and raw.endswith(b"\n")
        file_rows = parse_csv(raw.decode("utf-8"))
        assert [row[5] for row in file_rows[1:]] == ["Coffee", 'Lunch, "with Sam"\nsecond line']

        empty_file = Path(tmp) / "empty.csv"
        completed = run("export", "--format", "csv", "-o", str(empty_file), "--kind", "income", "--category", "NoSuch")
        assert completed.returncode == 0 and completed.stdout == b""
        assert text(completed.stderr) == f"Exported CSV to {empty_file}\n"
        assert empty_file.read_bytes() == CSV_HEADER_LINE.encode()

        for extra in [("--kind", "transfer"), ("--from", "bad-date"), ("--from", "2026-12-10", "--to", "2026-12-01")]:
            completed = run("export", "--format", "csv", *extra)
            assert completed.returncode == 2 and completed.stdout == b""
            assert text(completed.stderr).startswith("error:"), (extra, completed.returncode, completed.stderr)

        missing = Path(tmp) / "never.csv"
        completed = run("export", "--format", "csv", "-o", str(missing), "--kind", "transfer")
        assert completed.returncode == 2 and completed.stdout == b""
        assert text(completed.stderr).startswith("error:") and not missing.exists()

        path.write_text("{broken", encoding="utf-8")
        completed = run("export", "--format", "csv")
        assert completed.returncode == 1 and completed.stdout == b""
        assert "not valid JSON" in text(completed.stderr)


def gate_f7() -> None:
    """HTTP CSV endpoint: headers, filter parity, errors, methods, static."""
    with tempfile.TemporaryDirectory() as tmp:
        data_path = Path(tmp) / "ledger.json"
        service = LedgerService.open(data_path)
        service.initialize()
        service.add_transaction(
            amount="12.50", kind="expense", category="Food",
            description='Lunch, "hot"\nsecond line', entry_date="2026-12-05",
        )
        service.add_transaction(
            amount="7.25", kind="expense", category="food",
            description="Coffee", entry_date="2026-12-20",
        )
        service.add_transaction(
            amount="50.00", kind="expense", category="Transport",
            description="Train pass", entry_date="2026-12-10",
        )
        service.add_transaction(
            amount="10.00", kind="income", category="Food",
            description="Refund", entry_date="2026-12-01",
        )

        server = create_server("127.0.0.1", 0, data_path, quiet=True)
        port = server.server_address[1]
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()

        def request(method: str, path: str, body: object | None = None):
            conn = http.client.HTTPConnection("127.0.0.1", port, timeout=5)
            headers = {}
            data = None
            if body is not None:
                data = json.dumps(body).encode("utf-8")
                headers = {"Content-Type": "application/json", "Content-Length": str(len(data))}
            conn.request(method, path, body=data, headers=headers)
            response = conn.getresponse()
            payload = response.read()
            response_headers = {key.lower(): value for key, value in response.getheaders()}
            conn.close()
            return response.status, response_headers, payload

        try:
            status, headers, body = request("GET", "/api/health")
            assert status == 200 and json.loads(body)["status"] == "ok"
            for query in [
                "",
                "?kind=expense&category=food",
                "?start=2026-12-10&end=2026-12-20",
                "?account_id=acc-checking&kind=income",
            ]:
                status, headers, body = request("GET", f"/api/transactions/export.csv{query}")
                assert status == 200, (query, status)
                assert headers["content-type"] == "text/csv; charset=utf-8"
                assert headers["content-disposition"] == 'attachment; filename="ledgerly-transactions.csv"'
                assert headers["cache-control"] == "no-store"
                assert headers["content-length"] == str(len(body))
                assert not body.startswith(b"\xef\xbb\xbf") and b"\r" not in body and body.endswith(b"\n")
                rows = parse_csv(body.decode("utf-8"))
                assert rows[0] == CSV_HEADER
                listing_status, _, listing_body = request("GET", f"/api/transactions{query}")
                assert listing_status == 200
                listed = json.loads(listing_body)["transactions"]
                assert [row[0] for row in rows[1:]] == [tx["id"] for tx in listed], query

            status, headers, body = request("GET", "/api/transactions/export.csv?kind=expense&category=Nothing")
            assert status == 200 and body == CSV_HEADER_LINE.encode("utf-8")

            for query in ["?kind=transfer", "?start=not-a-date", "?end=2026-02-30", "?start=2026-12-10&end=2026-12-01"]:
                status, headers, body = request("GET", f"/api/transactions/export.csv{query}")
                assert status == 400 and headers["content-type"].startswith("application/json"), query
                assert "error" in json.loads(body), query

            status, _, body = request("POST", "/api/transactions/export.csv", {})
            assert status == 404 and "unknown API route" in json.loads(body)["error"]
            status, _, body = request("PUT", "/api/transactions/export.csv", {})
            assert status == 404 and "unknown API route" in json.loads(body)["error"]
            for method in ("DELETE", "PATCH"):
                status, headers, body = request(method, "/api/transactions/export.csv")
                assert status == 405 and headers["allow"] == "GET, POST, PUT", (method, status)
                assert "method not allowed" in json.loads(body)["error"]

            status, _, body = request("GET", "/")
            assert status == 200 and b"filter-export" in body and b"export-hint" in body
            status, _, body = request("GET", "/app.js")
            assert status == 200 and b"/api/transactions/export.csv" in body
            status, _, _ = request("GET", "/api/transactions")
            assert status == 200

            data_path.write_text("{broken", encoding="utf-8")
            status, headers, body = request("GET", "/api/transactions/export.csv")
            assert status == 500 and headers["content-type"].startswith("application/json")
            assert json.loads(body) == {"error": "ledger storage is unavailable"}
        finally:
            server.shutdown()
            server.server_close()
            thread.join(timeout=5)


def gate_f8() -> None:
    """Web UI control, Visible Filters wiring, Blob download, disabled/error state."""
    html = (ROOT / "web" / "index.html").read_text(encoding="utf-8")
    js = (ROOT / "web" / "app.js").read_text(encoding="utf-8")
    css = (ROOT / "web" / "styles.css").read_text(encoding="utf-8")
    assert 'id="filter-export"' in html and 'type="button"' in html
    assert ">Export CSV</button>" in html
    assert 'aria-describedby="export-hint"' in html
    assert 'id="export-hint"' in html and "category and kind shown above" in html
    assert 'id="transactions-error"' in html and 'role="alert"' in html
    assert "function transactionFilterParams()" in js
    assert "/api/transactions/export.csv" in js
    assert 'Accept: "text/csv"' in js
    assert "URL.createObjectURL(blob)" in js and "revokeObjectURL" in js
    assert 'link.download = "ledgerly-transactions.csv"' in js
    assert "els.filterExport.disabled = true" in js and "els.filterExport.disabled = false" in js
    assert 'els.filterExport.setAttribute("aria-busy", "true")' in js
    assert 'els.filterExport.removeAttribute("aria-busy")' in js
    assert "setError(els.transactionsError, error.message" in js
    assert "response.json()" in js and "payload.error" in js
    assert ".filters-hint" in css and "grid-template-columns: minmax(0, 1fr) minmax(0, 1fr) auto auto auto" in css
    layout_rule = css.split(".layout {", 1)[1].split("}", 1)[0]
    assert "grid-template-columns: minmax(0, 1fr);" in layout_rule, "layout grid must prevent mobile overflow"
    for asset in (html, js, css):
        assert "http://" not in asset and "https://" not in asset, "external URL in web asset"
    assert "<script src=\"/app.js\"" in html


def gate_f9() -> None:
    """Documentation matches implemented flags, endpoint, headers, counts, status."""
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    arch = (ROOT / "docs" / "ARCHITECTURE.md").read_text(encoding="utf-8")
    sections = (ROOT / "docs" / "SECTIONS.md").read_text(encoding="utf-8")
    request = (ROOT / "docs" / "FEATURE_REQUEST.md").read_text(encoding="utf-8")
    glossary = (ROOT / "GLOSSARY.md").read_text(encoding="utf-8")

    for text in [
        "export --format csv",
        "/api/transactions/export.csv",
        "Export CSV",
        "ledgerly-transactions.csv",
        "60",
        "category and kind currently visible in the filter form",
        "Exported CSV to FILE",
        "raw UTF-8 bytes",
    ]:
        assert text in readme, f"README missing {text}"
    for text in [
        "export_transactions_csv",
        "text/csv; charset=utf-8",
        "Content-Disposition",
        "Cache-Control: no-store",
        "normalized to `\\n`",
        "Filter Parity",
        "raw UTF-8 bytes",
    ]:
        assert text in arch, f"ARCHITECTURE missing {text}"
    for text in [
        "/api/transactions/export.csv",
        "Total: 60 tests",
        "normalize `\\r\\n`",
        "ledgerly-transactions.csv",
        "CSV: type a category without pressing Apply",
        "raw UTF-8 bytes",
    ]:
        assert text in sections, f"SECTIONS missing {text}"
    assert "**Status:** Implemented" in request
    assert "Users can export the whole ledger as JSON" in request
    assert "## Implementation outcome" in request
    for text in ["fixed filename", "Exported CSV to FILE", "Visible Filters", "Description newlines"]:
        assert text.lower() in request.lower(), f"FEATURE_REQUEST deviations missing {text}"
    for text in ["CSV Export", "Filter Parity", "Major-Unit Decimal String", "Visible Filters"]:
        assert text in glossary, f"GLOSSARY missing {text}"
    assert (ROOT / "docs" / "adr" / "0001-descriptions-allow-line-breaks.md").is_file()
    assert (ROOT / "docs" / "adr" / "0002-csv-export-shared-service-formatter.md").is_file()
    for doc in [readme, arch, sections, request]:
        assert "Not implemented yet" not in doc and "Proposed — intentionally not implemented" not in doc


def gate_f10() -> None:
    """Full repository check suite passes."""
    import subprocess

    completed = subprocess.run(
        [sys.executable, "scripts/check.py"],
        cwd=ROOT,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    if completed.returncode != 0:
        print(completed.stdout)
        print(completed.stderr, file=sys.stderr)
        raise SystemExit(completed.returncode)
    combined = completed.stdout + completed.stderr
    assert "Ran 60 tests" in combined, combined
    assert "All checks passed." in completed.stdout, completed.stdout


GATES = {
    "F1": gate_f1,
    "F2": gate_f2,
    "F3": gate_f3,
    "F4": gate_f4,
    "F5": gate_f5,
    "F6": gate_f6,
    "F7": gate_f7,
    "F8": gate_f8,
    "F9": gate_f9,
    "F10": gate_f10,
}


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if len(args) != 1 or args[0] not in GATES:
        print(f"usage: {Path(__file__).name} {{{','.join(GATES)}}}", file=sys.stderr)
        return 2
    gate = GATES[args[0]]
    try:
        gate()
    except Exception as exc:  # noqa: BLE001 - gate reports any failure
        print(f"{args[0]} FAILED: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 1
    print(f"{args[0]} PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
