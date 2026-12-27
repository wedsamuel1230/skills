import copy
import unittest

from helpers import deep, frozen_contract, load_fixture
import verify_electrical


class ElectricalVerifierTests(unittest.TestCase):
    def setUp(self):
        self.buck = frozen_contract("contracts/buck_valid.json")
        self.buck_snap = load_fixture("designs/buck_valid.json")
        self.esp = frozen_contract("contracts/esp32_valid.json")
        self.esp_snap = load_fixture("designs/esp32_valid.json")

    def assert_fail(self, contract, snap, check_id=None):
        res = verify_electrical.verify(contract, snap)
        self.assertEqual(res["status"], "FAIL", res)
        if check_id:
            ids = {c["check_id"] for c in res["checks"] if c["status"] == "FAIL"}
            self.assertIn(check_id, ids, res)

    def test_valid_controls_pass(self):
        self.assertEqual(verify_electrical.verify(self.buck, self.buck_snap)["status"], "PASS")
        self.assertEqual(verify_electrical.verify(self.esp, self.esp_snap)["status"], "PASS")

    def test_F01_reverse_d1(self):
        s = deep(self.buck_snap); s["components"]["D1"]["terminals"] = {"A": "VIN", "K": "VIN_RAW"}
        self.assert_fail(self.buck, s, "D1.A.net")

    def test_F02_reverse_d2(self):
        s = deep(self.buck_snap); s["components"]["D2"]["terminals"] = {"A": "SW", "K": "GND"}
        self.assert_fail(self.buck, s, "D2.A.net")

    def test_F04_remove_gpio36_bias(self):
        s = deep(self.esp_snap); s["electrical"]["pulls"].pop("GPIO36")
        self.assert_fail(self.esp, s, "GPIO36.strap")

    def test_F05_competing_strap_resistor(self):
        s = deep(self.esp_snap); s["electrical"]["pulls"]["GPIO36"].append({"direction": "down", "resistance_ohm": 10000})
        self.assert_fail(self.esp, s, "GPIO36.strap")

    def test_F06_swap_usb_dp_dm(self):
        s = deep(self.esp_snap); u = s["electrical"]["usb"]["J1"]; u["dp_pin"], u["dm_pin"] = u["dm_pin"], u["dp_pin"]
        self.assert_fail(self.esp, s, "USB1.endpoint")

    def test_F07_wrong_usb_peripheral(self):
        s = deep(self.esp_snap); s["electrical"]["usb"]["J1"]["peripheral"] = "USB_OTG"
        self.assert_fail(self.esp, s, "USB1.endpoint")

    def test_F08_5v_pullup_on_3v3_only_input(self):
        s = deep(self.esp_snap); s["electrical"]["net_pullup_rails"]["SDA"] = ["5V"]
        self.assert_fail(self.esp, s, "SDA.domain")

    def test_missing_snapshot_blocked_and_unfrozen_rejected(self):
        self.assertEqual(verify_electrical.verify(self.buck, {})["status"], "BLOCKED")
        c = copy.deepcopy(self.buck); c["contract_digest"] = "0" * 64
        self.assertEqual(verify_electrical.verify(c, self.buck_snap)["status"], "FAIL")

    def test_missing_assertion_coverage_blocked(self):
        c = copy.deepcopy(self.buck); c["assertions"] = []; c["contract_digest"] = ""
        # empty assertions are rejected by contract validation / verifier
        res = verify_electrical.verify(c, self.buck_snap)
        self.assertNotEqual(res["status"], "PASS")


if __name__ == "__main__":
    unittest.main()
