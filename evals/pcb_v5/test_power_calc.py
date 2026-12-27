import copy
import unittest

from helpers import load_fixture
import power_calc


class PowerCalcTests(unittest.TestCase):
    def test_buck_fixtures(self):
        good = power_calc.evaluate(load_fixture("power/buck_68uH_valid.json"))
        self.assertEqual(good["status"], "PASS", good)
        bad = power_calc.evaluate(load_fixture("power/buck_22uH_inadequate.json"))
        self.assertEqual(bad["status"], "FAIL", bad)
        self.assertTrue(any(c["check_id"] == "input_cap_voltage" and c["status"] == "FAIL" for c in bad["checks"]))
        self.assertTrue(any(c["check_id"] == "inductor_saturation" and c["status"] == "FAIL" for c in bad["checks"]))
        self.assertTrue(any(c["check_id"] == "input_cap_ripple" and c["status"] == "FAIL" for c in bad["checks"]))

    def test_buck_numbers_match_review(self):
        good = power_calc.evaluate(load_fixture("power/buck_68uH_valid.json"))
        d = good["derived"]
        self.assertAlmostEqual(d["delta_i_a"], 0.422, places=2)
        self.assertAlmostEqual(d["peak_i_a"], 2.211, places=2)
        self.assertAlmostEqual(d["input_cap_rms_a"], 0.692, places=2)
        p = load_fixture("power/buck_68uH_valid.json")
        p["inputs"]["f_sw_khz"] = 127
        d127 = power_calc.evaluate(p)["derived"]
        self.assertAlmostEqual(d127["delta_i_a"], 0.499, places=2)

    def test_ldo_thermal(self):
        bad = power_calc.evaluate(load_fixture("power/ldo_overheat.json"))
        self.assertEqual(bad["status"], "FAIL")
        self.assertAlmostEqual(bad["derived"]["pd_w"], 1.02, places=2)
        self.assertAlmostEqual(bad["derived"]["tj_c"], 131.8, places=1)
        good = power_calc.evaluate(load_fixture("power/ldo_valid.json"))
        self.assertEqual(good["status"], "PASS")

    def test_unknown_kind_blocked(self):
        self.assertEqual(power_calc.evaluate({"kind": "boost"})["status"], "BLOCKED")


if __name__ == "__main__":
    unittest.main()
