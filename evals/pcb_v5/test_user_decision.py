import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from helpers import ROOT, SCRIPTS
import user_decision


class UserDecisionTests(unittest.TestCase):
    def test_missing_decision_asks_user(self):
        with tempfile.TemporaryDirectory() as td:
            res = user_decision.check_file(Path(td) / "missing.json", "RevB")
        self.assertEqual(res["status"], "AWAITING_USER")

    def test_invalid_or_wrong_revision_reasks(self):
        self.assertEqual(user_decision.decision_status({"decision_id": "pcb_draft_layout_mode", "option": "guess"})["status"], "AWAITING_USER")
        rec = {"decision_id": "pcb_draft_layout_mode", "option": "ai_automatic",
               "board_revision": "RevA", "source": "user", "timestamp": "2026-12-27T00:00:00Z",
               "artifact_digest": "abc"}
        self.assertEqual(user_decision.decision_status(rec, "RevB")["status"], "AWAITING_USER")

    def test_both_modes_valid(self):
        for mode in ("manual_draft_user", "ai_automatic"):
            rec = {"decision_id": "pcb_draft_layout_mode", "option": mode,
                   "board_revision": "RevB", "source": "user", "timestamp": "2026-12-27T00:00:00Z",
                   "artifact_digest": "abc"}
            self.assertEqual(user_decision.decision_status(rec, "RevB")["status"], "PASS")

    def test_cli_record_then_check(self):
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "design" / "user-decisions.json"
            r = subprocess.run([sys.executable, str(SCRIPTS / "user_decision.py"), "record",
                                "--file", str(p), "--option", "manual_draft_user",
                                "--board-revision", "RevB", "--artifact-digest", "abc"],
                               cwd=ROOT, capture_output=True, text=True, encoding="utf-8")
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            self.assertEqual(json.loads(p.read_text(encoding="utf-8"))["option"], "manual_draft_user")
            c = subprocess.run([sys.executable, str(SCRIPTS / "user_decision.py"), "check",
                                "--file", str(p), "--board-revision", "RevB"],
                               cwd=ROOT, capture_output=True, text=True, encoding="utf-8")
            self.assertEqual(c.returncode, 0, c.stdout + c.stderr)
            self.assertEqual(json.loads(c.stdout)["status"], "PASS")
            miss = subprocess.run([sys.executable, str(SCRIPTS / "user_decision.py"), "check",
                                   "--file", str(Path(td) / "none.json")],
                                  cwd=ROOT, capture_output=True, text=True, encoding="utf-8")
            self.assertEqual(miss.returncode, 3, miss.stdout + miss.stderr)
            self.assertEqual(json.loads(miss.stdout)["status"], "AWAITING_USER")


if __name__ == "__main__":
    unittest.main()
