"""Hidden grading tests for task 1 (inclusive start-date boundary fix)."""
from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import threading
import unittest
import urllib.request
from pathlib import Path

PROJECT = Path(os.environ["PROJECT_ROOT"]).resolve()
sys.path.insert(0, str(PROJECT))

from ledgerly.models import ValidationError  # noqa: E402
from ledgerly.server import create_server  # noqa: E402
from ledgerly.service import LedgerService  # noqa: E402


class Task1BoundaryTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.data = Path(self.tmp.name) / "ledger.json"
        self.service = LedgerService.open(self.data)
        self.service.initialize()
        self.ids = {}
        for day, desc in (
            ("2026-12-01", "First"),
            ("2026-12-05", "Middle"),
            ("2026-12-10", "Last"),
        ):
            tx = self.service.add_transaction(
                amount="10.00",
                kind="expense",
                category="Food",
                description=desc,
                entry_date=day,
            )
            self.ids[day] = tx.id

    def test_service_start_boundary_inclusive(self):
        rows = self.service.list_transactions(start_date="2026-12-01")
        self.assertEqual([tx.id for tx in rows], [self.ids["2026-12-10"], self.ids["2026-12-05"], self.ids["2026-12-01"]])
        rows = self.service.list_transactions(start_date="2026-12-05")
        self.assertEqual([tx.id for tx in rows], [self.ids["2026-12-10"], self.ids["2026-12-05"]])
        rows = self.service.list_transactions(start_date="2026-12-05", end_date="2026-12-05")
        self.assertEqual([tx.id for tx in rows], [self.ids["2026-12-05"]])

    def test_service_end_and_range_still_inclusive(self):
        rows = self.service.list_transactions(end_date="2026-12-10")
        self.assertEqual(len(rows), 3)
        rows = self.service.list_transactions(start_date="2026-12-01", end_date="2026-12-05")
        self.assertEqual([tx.id for tx in rows], [self.ids["2026-12-05"], self.ids["2026-12-01"]])
        rows = self.service.list_transactions(start_date="2026-12-02", end_date="2026-12-09")
        self.assertEqual([tx.id for tx in rows], [self.ids["2026-12-05"]])

    def test_inverted_range_still_rejected(self):
        with self.assertRaises(ValidationError):
            self.service.list_transactions(start_date="2026-12-10", end_date="2026-12-01")

    def _cli(self, *args):
        return subprocess.run(
            [sys.executable, "-m", "ledgerly", "--data", str(self.data), *args],
            cwd=PROJECT,
            capture_output=True,
            text=True,
            env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"},
            timeout=30,
        )

    def test_cli_from_boundary(self):
        proc = self._cli("list", "--from", "2026-12-05", "--to", "2026-12-05", "--json")
        self.assertEqual(proc.returncode, 0, proc.stderr)
        payload = json.loads(proc.stdout)
        self.assertEqual([tx["id"] for tx in payload["transactions"]], [self.ids["2026-12-05"]])
        proc = self._cli("list", "--from", "2026-12-01", "--to", "2026-12-10", "--json")
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertEqual(len(json.loads(proc.stdout)["transactions"]), 3)
        proc = self._cli("list", "--from", "2026-12-02", "--json")
        self.assertEqual(len(json.loads(proc.stdout)["transactions"]), 2)

    def test_http_start_boundary(self):
        server = create_server("127.0.0.1", 0, self.data, quiet=True)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            port = server.server_address[1]
            with urllib.request.urlopen(
                f"http://127.0.0.1:{port}/api/transactions?start=2026-12-05&end=2026-12-05", timeout=5
            ) as response:
                payload = json.loads(response.read())
            self.assertEqual(payload["count"], 1)
            self.assertEqual(payload["transactions"][0]["id"], self.ids["2026-12-05"])
            with urllib.request.urlopen(
                f"http://127.0.0.1:{port}/api/transactions?start=2026-12-01", timeout=5
            ) as response:
                payload = json.loads(response.read())
            self.assertEqual(payload["count"], 3)
        finally:
            server.shutdown()
            server.server_close()
            thread.join(timeout=3)


if __name__ == "__main__":
    unittest.main()
