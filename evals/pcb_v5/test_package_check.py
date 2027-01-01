import tempfile
import unittest
from pathlib import Path

from helpers import ROOT
import check_package
from package_helpers import make_temp_package, refresh_hash, save_manifest, sha256_file


class PackageCheckTests(unittest.TestCase):
    def test_good_package_passes(self):
        res = check_package.check_package(ROOT / "evals/pcb_v5/fixtures/packages/good",
                                          ROOT / "evals/pcb_v5/fixtures/packages/good.manifest.json", "B")
        self.assertEqual(res["status"], "PASS", res)

    def test_F12_antenna_copper(self):
        with tempfile.TemporaryDirectory() as td:
            pkg, mp, m = make_temp_package(td)
            p = pkg / "top.gtl"
            # endpoints 25 and 45 are both outside keepout 30..40; the segment crosses it
            p.write_text(p.read_text(encoding="utf-8").replace("M02*", "X25.0Y2.0D02*\nX45.0Y2.0D01*\nM02*"), encoding="utf-8")
            refresh_hash(m, pkg, "top.gtl"); save_manifest(mp, m)
            res = check_package.check_package(pkg, mp, "B")
            self.assertEqual(res["status"], "FAIL")
            self.assertTrue(any(c["check_id"].startswith("package.antenna") and c["status"] == "FAIL" for c in res["checks"]))
        with tempfile.TemporaryDirectory() as td:
            pkg, mp, m = make_temp_package(td)
            p = pkg / "top.gtl"
            # D03 flash inside keepout is detected even with no track segment
            p.write_text(p.read_text(encoding="utf-8").replace("M02*", "X35.0Y5.0D03*\nM02*"), encoding="utf-8")
            refresh_hash(m, pkg, "top.gtl"); save_manifest(mp, m)
            res = check_package.check_package(pkg, mp, "B")
            self.assertEqual(res["status"], "FAIL")
            self.assertTrue(any(c["check_id"].startswith("package.antenna") and c["status"] == "FAIL" for c in res["checks"]))

    def test_F15_missing_drill(self):
        with tempfile.TemporaryDirectory() as td:
            pkg, mp, m = make_temp_package(td)
            (pkg / "drill-PTH.drl").unlink()
            res = check_package.check_package(pkg, mp, "B")
            self.assertEqual(res["status"], "FAIL")
            self.assertTrue(any("drill.PTH" in c["check_id"] for c in res["checks"] if c["status"] == "FAIL"))

    def test_stale_revision_wrong_layer_open_outline(self):
        with tempfile.TemporaryDirectory() as td:
            pkg, mp, m = make_temp_package(td)
            res = check_package.check_package(pkg, mp, "C")
            self.assertEqual(res["status"], "FAIL")
            self.assertIn("package.revision", {c["check_id"] for c in res["checks"] if c["status"] == "FAIL"})
        with tempfile.TemporaryDirectory() as td:
            pkg, mp, m = make_temp_package(td)
            p = pkg / "bottom.gbl"
            p.write_text(p.read_text(encoding="utf-8").replace("Copper,L2,Bot", "Copper,L1,Top"), encoding="utf-8")
            refresh_hash(m, pkg, "bottom.gbl"); save_manifest(mp, m)
            res = check_package.check_package(pkg, mp, "B")
            self.assertEqual(res["status"], "FAIL")
            self.assertTrue(any("layer" in c["check_id"] for c in res["checks"] if c["status"] == "FAIL"))
        with tempfile.TemporaryDirectory() as td:
            pkg, mp, m = make_temp_package(td)
            p = pkg / "outline.gko"
            p.write_text(p.read_text(encoding="utf-8").replace("X0.0Y0.0D01*\nM02*", "M02*"), encoding="utf-8")
            refresh_hash(m, pkg, "outline.gko"); save_manifest(mp, m)
            res = check_package.check_package(pkg, mp, "B")
            self.assertEqual(res["status"], "FAIL")
            self.assertIn("package.outline_closed", {c["check_id"] for c in res["checks"] if c["status"] == "FAIL"})

    def test_hash_mismatch_fails(self):
        with tempfile.TemporaryDirectory() as td:
            pkg, mp, m = make_temp_package(td)
            (pkg / "top.gtl").write_text("tampered", encoding="utf-8")
            res = check_package.check_package(pkg, mp, "B")
            self.assertEqual(res["status"], "FAIL")
            self.assertTrue(any("hash" in c["check_id"] for c in res["checks"] if c["status"] == "FAIL"))


if __name__ == "__main__":
    unittest.main()
