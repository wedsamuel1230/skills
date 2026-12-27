"""Hidden grading tests for task 2 (min_amount filter across service, CLI, HTTP)."""
from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import threading
import unittest
import urllib.error
import urllib.request
from pathlib import Path

PROJECT = Path(os.environ["PROJECT_ROOT"]).resolve()
sys.path.insert(0, str(PROJECT))

from ledgerly.models import ValidationError  # noqa: E402
from ledgerly.server import create_server  # noqa: E402
from ledgerly.service import LedgerService  # noqa: E402


SEED = [
    ("5.00", "expense", "Food", "Small", "2026-12-05"),
    ("12.50", "expense", "Food", "Medium", "2026-12-04"),
    ("100.00", "income", "Salary", "Big", "2026-12-03"),
    ("25.00", "expense", "Travel", "Taxi", "2026-12-02"),
]


class Task2MinAmountTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.data = Path(self.tmp.name) / "ledger.json"
        self.service = LedgerService.open(self.data)
        self.service.initialize()
        for amount, kind, category, desc, day in SEED:
            self.service.add_transaction(
                amount=amount,
                kind=kind,
                category=category,
                description=desc,
                entry_date=day,
            )

    def test_service_filters_by_min_amount(self):
        rows = self.service.list_transactions(min_amount="10.00")
        self.assertEqual([tx.description for tx in rows], ["Medium", "Big", "Taxi"])
        rows = self.service.list_transactions(min_amount="25.00")
        self.assertEqual([tx.description for tx in rows], ["Big", "Taxi"])
        rows = self.service.list_transactions(min_amount="25.01")
        self.assertEqual([tx.description for tx in rows], ["Big"])
        self.assertEqual(len(self.service.list_transactions(min_amount="0")), 4)
        self.assertEqual(len(self.service.list_transactions(min_amount="0.00")), 4)
        self.assertEqual(len(self.service.list_transactions(min_amount=25)), 2)
        self.assertEqual(len(self.service.list_transactions()), 4)

    def test_service_combines_with_existing_filters(self):
        rows = self.service.list_transactions(category="food", kind="expense", min_amount="10.00")
        self.assertEqual([tx.description for tx in rows], ["Medium"])
        rows = self.service.list_transactions(
            kind="expense", min_amount="20.00", start_date="2026-12-01", end_date="2026-12-04"
        )
        self.assertEqual([tx.description for tx in rows], ["Taxi"])

    def test_service_rejects_invalid_min_amount(self):
        for value in ("-1", "-0.01", "not-money", "1.999", "  ", True, 1.5):
            with self.subTest(value=value):
                with self.assertRaises(ValidationError):
                    self.service.list_transactions(min_amount=value)

    def _cli(self, *args):
        return subprocess.run(
            [sys.executable, "-m", "ledgerly", "--data", str(self.data), *args],
            cwd=PROJECT,
            capture_output=True,
            text=True,
            env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"},
            timeout=30,
        )

    def test_cli_min_amount(self):
        proc = self._cli("list", "--min-amount", "25.01", "--json")
        self.assertEqual(proc.returncode, 0, proc.stderr)
        rows = json.loads(proc.stdout)["transactions"]
        self.assertEqual([tx["description"] for tx in rows], ["Big"])

        proc = self._cli("list", "--min-amount", "10.00", "--kind", "expense", "--json")
        self.assertEqual(proc.returncode, 0, proc.stderr)
        rows = json.loads(proc.stdout)["transactions"]
        self.assertEqual([tx["description"] for tx in rows], ["Medium", "Taxi"])

        proc = self._cli("list", "--min-amount", "not-money", "--json")
        self.assertEqual(proc.returncode, 2)
        self.assertIn("error:", proc.stderr.lower())
        self.assertEqual(proc.stdout.strip(), "")

    def test_http_min_amount(self):
        server = create_server("127.0.0.1", 0, self.data, quiet=True)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            base = f"http://127.0.0.1:{server.server_address[1]}"
            with urllib.request.urlopen(f"{base}/api/transactions?min_amount=25.00", timeout=5) as response:
                payload = json.loads(response.read())
            self.assertEqual(payload["count"], 2)
            self.assertEqual([tx["description"] for tx in payload["transactions"]], ["Big", "Taxi"])

            with urllib.request.urlopen(
                f"{base}/api/transactions?kind=expense&min_amount=10.00", timeout=5
            ) as response:
                payload = json.loads(response.read())
            self.assertEqual([tx["description"] for tx in payload["transactions"]], ["Medium", "Taxi"])

            try:
                urllib.request.urlopen(f"{base}/api/transactions?min_amount=not-money", timeout=5)
                self.fail("expected HTTP 400")
            except urllib.error.HTTPError as exc:
                self.assertEqual(exc.code, 400)
                self.assertIn("error", json.loads(exc.read()))
        finally:
            server.shutdown()
            server.server_close()
            thread.join(timeout=3)


if __name__ == "__main__":
    unittest.main()
