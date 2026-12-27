import copy
import unittest

from helpers import load_fixture
import check_first_article


class FirstArticleTests(unittest.TestCase):
    def setUp(self):
        self.rec = load_fixture("first_article/valid.json")

    def test_valid_log_passes(self):
        res = check_first_article.validate_first_article(self.rec)
        self.assertEqual(res["status"], "PASS", res)

    def test_missing_steps_and_raw_fail(self):
        for key in ("unpowered_inspection", "current_limited_start", "cold_boot", "reset", "firmware_download", "usb_orientation", "simultaneous_power", "max_load_thermal", "converter_corners", "ripple_sw_overshoot", "thermal", "rails"):
            r = copy.deepcopy(self.rec)
            r.pop(key)
            self.assertEqual(check_first_article.validate_first_article(r)["status"], "FAIL", key)

    def test_polarity_fix_requires_restart(self):
        r = copy.deepcopy(self.rec)
        r["polarity_fix_after_test"] = True
        r["restart_from_step1"] = False
        self.assertEqual(check_first_article.validate_first_article(r)["status"], "FAIL")

    def test_equipment_missing_is_blocked_not_pass(self):
        r = copy.deepcopy(self.rec)
        r["equipment_unavailable"] = True
        self.assertEqual(check_first_article.validate_first_article(r)["status"], "BLOCKED")

    def test_missing_probe_method_fails(self):
        r = copy.deepcopy(self.rec)
        r["ripple_sw_overshoot"]["probe_method"] = ""
        self.assertEqual(check_first_article.validate_first_article(r)["status"], "FAIL")

    def test_claim_working_with_missing_data_fails(self):
        r = copy.deepcopy(self.rec)
        r["current_limited_start"]["performed"] = False
        r["claims_working"] = True
        self.assertEqual(check_first_article.validate_first_article(r)["status"], "FAIL")

    def test_measured_values_outside_envelope_fail(self):
        cases = [
            lambda x: x.update(measured_current_a=0.2),
            lambda x: x["rails"][0].update(measured_v=5.9),
            lambda x: x["max_load_thermal"].update(max_temp_c=90.0),
            lambda x: x["converter_corners"][0].update(measured_vout=5.8),
        ]
        for i, mutate in enumerate(cases):
            r = copy.deepcopy(self.rec)
            if i == 0:
                mutate(r["current_limited_start"])
            else:
                mutate(r)
            self.assertEqual(check_first_article.validate_first_article(r)["status"], "FAIL", i)


if __name__ == "__main__":
    unittest.main()
