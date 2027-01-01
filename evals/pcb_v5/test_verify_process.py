import json
import tempfile
import unittest
from pathlib import Path

import snapshot_inputs
import verify_release


class VerifyProcessTests(unittest.TestCase):
    def make(self, td: str, with_verifier: bool = True, required=("stage1", "stage2")):
        base = Path(td)
        src = base / "src"; src.mkdir()
        (src / "contract.json").write_text('{"contract":"frozen"}\n', encoding="utf-8")
        if with_verifier:
            (src / "verifier.py").write_text("def verify():\n    return True\n", encoding="utf-8")
        snap = base / "snap"
        manifest = snapshot_inputs.make_snapshot(src, snap, list(required))
        sub = base / "sub"; sub.mkdir()
        for cid in required:
            raw = sub / f"raw-{cid}.txt"
            raw.write_text("raw measurement fixture\n", encoding="utf-8")
            rec = {
                "check_id": cid,
                "design_revision": manifest["design_revision"],
                "artifact_digest": manifest["artifact_digest"],
                "rule_digest": manifest["rule_digest"],
                "verifier_version": "1.0.0",
                "editor_version": "fixture-offline",
                "method": "fixture",
                "measurement": {"from": "a", "to": "b", "net": "n/a", "quantity": "check", "value": 0, "unit": "count"},
                "acceptance": {"operator": "==", "limit": 0},
                "coverage": {"expected": 1, "measured": 1},
                "status": "PASS",
                "raw_evidence": raw.name,
                "timestamp": "2026-12-28T00:00:00+08:00",
                "scope": ["package_verification"],
            }
            (sub / f"{cid}.json").write_text(json.dumps(rec), encoding="utf-8")
        out = base / "out"
        return base, snap, sub, out

    def test_valid_separate_release_passes_and_report_is_immutable(self):
        with tempfile.TemporaryDirectory() as td:
            base, snap, sub, out = self.make(td)
            res = verify_release.verify_release(snap, sub, out)
            self.assertEqual(res["status"], "PASS", res)
            self.assertEqual(res["isolation_level"], "process_readonly_dir")
            report = out / "release-report.json"
            self.assertTrue(report.is_file())
            res2 = verify_release.verify_release(snap, sub, out)
            self.assertEqual(res2["status"], "FAIL")
            self.assertIn("immutable", " ".join(res2["errors"]))

    def test_modified_or_writable_snapshot_fails(self):
        with tempfile.TemporaryDirectory() as td:
            base, snap, sub, out = self.make(td)
            p = snap / "contract.json"
            import os, stat
            os.chmod(p, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP)
            res = verify_release.verify_release(snap, sub, Path(td) / "out2")
            self.assertEqual(res["status"], "FAIL")
            self.assertTrue(any("writable" in e for e in res["errors"]))
        with tempfile.TemporaryDirectory() as td:
            base, snap, sub, out = self.make(td)
            import os, stat
            p = snap / "contract.json"
            os.chmod(p, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP)
            p.write_text('{"contract":"tampered"}\n', encoding="utf-8")
            os.chmod(p, stat.S_IRUSR | stat.S_IRGRP)
            res = verify_release.verify_release(snap, sub, Path(td) / "out2")
            self.assertEqual(res["status"], "FAIL")
            self.assertTrue(any("modified" in e for e in res["errors"]))

    def test_missing_verifier_blocked(self):
        with tempfile.TemporaryDirectory() as td:
            base, snap, sub, out = self.make(td, with_verifier=False)
            res = verify_release.verify_release(snap, sub, out)
            self.assertEqual(res["status"], "BLOCKED")
            self.assertIn("verifier", " ".join(res["errors"]))

    def test_missing_required_check_fails_not_passes(self):
        with tempfile.TemporaryDirectory() as td:
            base, snap, sub, out = self.make(td)
            (sub / "stage2.json").unlink()
            res = verify_release.verify_release(snap, sub, out)
            self.assertEqual(res["status"], "BLOCKED")
            self.assertTrue(any("stage2" in e for e in res["errors"]))

    def test_bare_pass_stub_rejected(self):
        with tempfile.TemporaryDirectory() as td:
            base, snap, sub, out = self.make(td)
            (sub / "stage1.json").write_text('{"check_id":"stage1","status":"PASS"}', encoding="utf-8")
            res = verify_release.verify_release(snap, sub, out)
            self.assertEqual(res["status"], "FAIL")
            self.assertTrue(any("unbound/invalid evidence" in e for e in res["errors"]), res["errors"])


if __name__ == "__main__":
    unittest.main()
