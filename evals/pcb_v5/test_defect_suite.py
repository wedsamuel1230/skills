"""V5-15: 20 known defect classes must be rejected for the expected mechanism.

Each case pairs a valid control with a deliberately mutated fixture. A check
that rejects everything fails its control; one that accepts everything fails
its defect assertion.
"""
import copy
import json
import tempfile
import unittest
from pathlib import Path

from helpers import FIX, ROOT, deep, frozen_contract, load_fixture
import check_evidence
import check_first_article
import check_package
import check_part_qualification
import gate0_offline
import package_helpers
import power_calc
import snapshot_inputs
import verify_electrical
import verify_layout
import verify_release


def _ids(res):
    return {c.get("check_id") for c in res.get("checks", []) if c.get("status") in ("FAIL", "BLOCKED")}


class DefectSuite(unittest.TestCase):
    def assertPair(self, control_ok, defect_ok, name, detail=""):
        self.assertTrue(control_ok, f"{name} control rejected: {detail}")
        self.assertTrue(defect_ok, f"{name} defect not rejected: {detail}")

    def test_F01_F02_diode_polarity(self):
        c = frozen_contract("contracts/buck_valid.json"); s = load_fixture("designs/buck_valid.json")
        control = verify_electrical.verify(c, s)["status"] == "PASS"
        for name, comp in (("F01", "D1"), ("F02", "D2")):
            mut = deep(s)
            t = mut["components"][comp]["terminals"]
            t["A"], t["K"] = t["K"], t["A"]
            res = verify_electrical.verify(c, mut)
            self.assertPair(control, res["status"] == "FAIL" and f"{comp}.A.net" in _ids(res), name, res)

    def test_F03_swapped_footprint_pin_assignment(self):
        rec = load_fixture("parts/xl1509_qualified.json")
        control = not check_part_qualification.validate_part(rec)
        mut = deep(rec); mut["footprint_pads"][0]["function"] = "GND"
        errs = check_part_qualification.validate_part(mut)
        self.assertPair(control, any("pin 1" in e and "mismatch" in e for e in errs), "F03", errs)

    def test_F04_F08_interface_and_strap_defects(self):
        c = frozen_contract("contracts/esp32_valid.json"); s = load_fixture("designs/esp32_valid.json")
        control = verify_electrical.verify(c, s)["status"] == "PASS"
        cases = []
        s4 = deep(s); s4["electrical"]["pulls"].pop("GPIO36")
        cases.append(("F04", s4, "GPIO36.strap"))
        s5 = deep(s); s5["electrical"]["pulls"]["GPIO36"].append({"direction": "down", "resistance_ohm": 10000})
        cases.append(("F05", s5, "GPIO36.strap"))
        s6 = deep(s); u = s6["electrical"]["usb"]["J1"]; u["dp_pin"], u["dm_pin"] = u["dm_pin"], u["dp_pin"]
        cases.append(("F06", s6, "USB1.endpoint"))
        s7 = deep(s); s7["electrical"]["usb"]["J1"]["peripheral"] = "USB_OTG"
        cases.append(("F07", s7, "USB1.endpoint"))
        s8 = deep(s); s8["electrical"]["net_pullup_rails"]["SDA"] = ["5V"]
        cases.append(("F08", s8, "SDA.domain"))
        for name, snap, cid in cases:
            res = verify_electrical.verify(c, snap)
            self.assertPair(control, res["status"] == "FAIL" and cid in _ids(res), name, res)

    def test_F09_input_cap_rating_and_F10_inductor(self):
        good = load_fixture("power/buck_68uH_valid.json")
        control = power_calc.evaluate(good)["status"] == "PASS"
        f09 = deep(good); f09["inputs"]["input_cap_voltage_v"] = 35
        r9 = power_calc.evaluate(f09)
        self.assertPair(control, r9["status"] == "FAIL" and "input_cap_voltage" in _ids(r9), "F09", r9)
        f10 = deep(good); f10["inputs"].update({"inductance_uh": 22, "inductor_isat_a": 2.5})
        r10 = power_calc.evaluate(f10)
        self.assertPair(control, r10["status"] == "FAIL" and "inductor_saturation" in _ids(r10), "F10", r10)

    def test_F11_F14_layout_defects(self):
        s = load_fixture("layouts/layout_valid.json")
        control = verify_layout.verify_layout(s)["status"] == "PASS"
        cases = []
        s11 = deep(s); s11["components"]["C3"]["body"] = {"x0": 0, "y0": 0, "x1": 9, "y1": 5}
        cases.append(("F11", s11, "courtyard"))
        s12 = deep(s); s12["copper"].append({"id": "bad", "x0": 21, "y0": 21, "x1": 22, "y1": 22})
        cases.append(("F12", s12, "antenna.copper"))
        s13 = deep(s); s13["reference_cutouts"].append({"x0": 39, "y0": 4, "x1": 41, "y1": 6})
        cases.append(("F13", s13, "reference_cut.USB_DP"))
        s14 = deep(s); s14["decoupling"][0]["copper_path_mm"] = 12
        cases.append(("F14", s14, "decoupling_path.C4"))
        for name, snap, prefix in cases:
            res = verify_layout.verify_layout(snap)
            self.assertPair(control, res["status"] == "FAIL" and any(prefix in i for i in _ids(res)), name, res)

    def test_F15_missing_drill_file(self):
        control = check_package.check_package(package_helpers.GOOD, package_helpers.GOOD_MANIFEST, "B")["status"] == "PASS"
        with tempfile.TemporaryDirectory() as td:
            pkg, mp, m = package_helpers.make_temp_package(td)
            (pkg / "drill-PTH.drl").unlink()
            res = check_package.check_package(pkg, mp, "B")
            self.assertPair(control, res["status"] == "FAIL" and any("drill.PTH" in i for i in _ids(res)), "F15", res)

    def test_F16_stale_evidence_from_previous_revision(self):
        rec = load_json_fixture("evidence/valid_pass.json")
        man = load_json_fixture("evidence/manifest.json")
        control = not check_evidence.validate_evidence(rec, man, FIX / "evidence" / "manifest.json")
        mut = deep(rec); mut["design_revision"] = "A"
        errs = check_evidence.validate_evidence(mut, man, FIX / "evidence" / "manifest.json")
        self.assertPair(control, any("stale revision" in e for e in errs), "F16", errs)

    def test_F17_F19_empty_or_missing_geometry_never_pass(self):
        fx = load_fixture("geometry/fixtures.json")
        control = gate0_offline.run_fixtures(fx)["status"] == "PASS"
        res17 = gate0_offline.run_fixtures({"geometry": {}})
        self.assertPair(control, res17["status"] != "PASS", "F17", res17)
        s = load_fixture("layouts/layout_valid.json")
        ctrl19 = verify_layout.verify_layout(s)["status"] == "PASS"
        s19 = deep(s); s19["components"]["C4"].pop("body")
        res19 = verify_layout.verify_layout(s19)
        self.assertPair(ctrl19, res19["status"] == "BLOCKED" and "envelope.C4" in _ids(res19), "F19", res19)

    def test_F18_unit_conversion_error(self):
        fx = load_fixture("geometry/fixtures.json")
        control = gate0_offline.run_fixtures(fx)["status"] == "PASS"
        bad = deep(fx); bad["geometry"]["segments"][0] = [[0, 0], [1000, 0]]
        res = gate0_offline.run_fixtures(bad)
        self.assertPair(control, res["status"] == "FAIL" and "segment_100mil_mm" in res.get("failed", []), "F18", res)

    def test_F20_skipped_required_stage(self):
        with tempfile.TemporaryDirectory() as td:
            base = Path(td); src = base / "src"; src.mkdir()
            (src / "contract.json").write_text('{"c":1}\n', encoding="utf-8"); (src / "verifier.py").write_text("v=1\n", encoding="utf-8")
            snap = base / "snap"; manifest = snapshot_inputs.make_snapshot(src, snap, ["stage1", "stage2"])
            sub = base / "sub"; sub.mkdir()
            for cid in ("stage1", "stage2"):
                raw = sub / f"raw-{cid}.txt"; raw.write_text("raw fixture\n", encoding="utf-8")
                rec = {
                    "check_id": cid, "design_revision": manifest["design_revision"],
                    "artifact_digest": manifest["artifact_digest"], "rule_digest": manifest["rule_digest"],
                    "verifier_version": "1.0.0", "editor_version": "fixture-offline", "method": "fixture",
                    "measurement": {"from": "a", "to": "b", "net": "n/a", "quantity": "check", "value": 0, "unit": "count"},
                    "acceptance": {"operator": "==", "limit": 0},
                    "coverage": {"expected": 1, "measured": 1}, "status": "PASS",
                    "raw_evidence": raw.name, "timestamp": "2026-12-28T00:00:00+08:00",
                    "scope": ["package_verification"],
                }
                (sub / f"{cid}.json").write_text(json.dumps(rec), encoding="utf-8")
            control = verify_release.verify_release(snap, sub, base / "out")["status"] == "PASS"
            (sub / "stage2.json").unlink()
            res = verify_release.verify_release(snap, sub, base / "out2")
            self.assertPair(control, res["status"] != "PASS" and any("stage2" in i for i in _ids(res)), "F20", res)


def load_json_fixture(rel):
    return json.loads((FIX / rel).read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
