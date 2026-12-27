import copy
import unittest

from helpers import load_fixture
import verify_layout


class LayoutVerifierTests(unittest.TestCase):
    def setUp(self):
        self.snap = load_fixture("layouts/layout_valid.json")

    def test_valid_control_passes(self):
        res = verify_layout.verify_layout(self.snap)
        self.assertEqual(res["status"], "PASS", res)

    def test_F11_body_over_pads(self):
        s = copy.deepcopy(self.snap)
        s["components"]["C3"]["body"] = {"x0": 0, "y0": 0, "x1": 9, "y1": 5}
        res = verify_layout.verify_layout(s)
        self.assertEqual(res["status"], "FAIL")
        self.assertTrue(any(c["check_id"].startswith("courtyard.") for c in res["checks"] if c["status"] == "FAIL"))

    def test_F12_antenna_copper(self):
        s = copy.deepcopy(self.snap)
        s["copper"].append({"id": "bad", "x0": 21, "y0": 21, "x1": 22, "y1": 22})
        res = verify_layout.verify_layout(s)
        self.assertEqual(res["status"], "FAIL")
        self.assertTrue(any(c["check_id"].startswith("antenna.copper") for c in res["checks"] if c["status"] == "FAIL"))

    def test_F13_reference_cut_under_usb(self):
        s = copy.deepcopy(self.snap)
        s["reference_cutouts"].append({"x0": 39, "y0": 4, "x1": 41, "y1": 6})
        res = verify_layout.verify_layout(s)
        self.assertEqual(res["status"], "FAIL")
        self.assertIn("reference_cut.USB_DP", {c["check_id"] for c in res["checks"] if c["status"] == "FAIL"})

    def test_F14_long_decoupling_path(self):
        s = copy.deepcopy(self.snap)
        s["decoupling"][0]["copper_path_mm"] = 12.0
        res = verify_layout.verify_layout(s)
        self.assertEqual(res["status"], "FAIL")
        self.assertIn("decoupling_path.C4", {c["check_id"] for c in res["checks"] if c["status"] == "FAIL"})

    def test_F17_empty_coverage_blocked(self):
        s = copy.deepcopy(self.snap)
        s["components"] = {}
        res = verify_layout.verify_layout(s)
        self.assertEqual(res["status"], "BLOCKED")

    def test_F19_missing_envelope_blocked(self):
        s = copy.deepcopy(self.snap)
        s["components"]["C4"].pop("body")
        res = verify_layout.verify_layout(s)
        self.assertEqual(res["status"], "BLOCKED")
        self.assertIn("envelope.C4", {c["check_id"] for c in res["checks"] if c["status"] == "BLOCKED"})


if __name__ == "__main__":
    unittest.main()
