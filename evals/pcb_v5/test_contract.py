import copy
import unittest

from helpers import load_fixture
import freeze_contract


class ContractTests(unittest.TestCase):
    def setUp(self):
        self.contract = load_fixture("contracts/buck_valid.json")

    def test_freeze_and_verify(self):
        frozen = freeze_contract.freeze_contract(self.contract)
        self.assertEqual(len(frozen["contract_digest"]), 64)
        ok, errors = freeze_contract.verify_frozen(frozen)
        self.assertTrue(ok, errors)

    def test_invalid_contracts_rejected(self):
        bads = []
        c = copy.deepcopy(self.contract); c["rails"][0]["continuous_current_a"] = None; bads.append(c)
        c = copy.deepcopy(self.contract); c["sources"] = []; bads.append(c)
        c = copy.deepcopy(self.contract); c["profiles"] = []; bads.append(c)
        c = copy.deepcopy(self.contract); c["profiles"] = ["unknown"]; bads.append(c)
        c = copy.deepcopy(self.contract); c["assertions"].append(copy.deepcopy(c["assertions"][0])); bads.append(c)
        c = copy.deepcopy(self.contract); del c["assertions"][0]["terminal"]; bads.append(c)
        c = copy.deepcopy(self.contract)
        c["assertions"].append({"id": "contradiction", "type": "forbidden_connection", "from": "D1.A", "to": "VIN_RAW", "mechanism": "erc"})
        c["assertions"].append({"id": "contradiction.req", "type": "required_connection", "from": "D1.A", "to": "VIN_RAW", "mechanism": "erc"})
        bads.append(c)
        for i, bad in enumerate(bads):
            with self.subTest(i=i):
                with self.assertRaises(ValueError):
                    freeze_contract.freeze_contract(bad)

    def test_modified_frozen_contract_fails(self):
        frozen = freeze_contract.freeze_contract(self.contract)
        frozen["assertions"][0]["net"] = "GND"
        ok, errors = freeze_contract.verify_frozen(frozen)
        self.assertFalse(ok)
        self.assertTrue(any("digest" in e for e in errors))


if __name__ == "__main__":
    unittest.main()
