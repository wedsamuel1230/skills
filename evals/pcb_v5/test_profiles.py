import unittest

from helpers import ROOT, load_json
import profiles


class ProfileTests(unittest.TestCase):
    def setUp(self):
        self.rules = load_json(ROOT / "docs" / "pcb-numbers.json")["workflow_v5"]

    def test_each_profile_has_checks(self):
        for name in self.rules["profiles"]["base"]:
            r = profiles.resolve_profiles([name], self.rules)
            self.assertEqual(r["profiles"], [name])
            self.assertEqual(r["check_ids"], sorted(self.rules["profiles"]["mandatory_check_ids"][name]))

    def test_additive_union_and_no_duplicates(self):
        combo = self.rules["profiles"]["example_combinations"]["esp32_carrier_with_buck"]
        r = profiles.resolve_profiles(combo, self.rules)
        expected = sorted({c for p in combo for c in self.rules["profiles"]["mandatory_check_ids"][p]})
        self.assertEqual(r["check_ids"], expected)
        self.assertEqual(len(r["check_ids"]), len(set(r["check_ids"])))
        self.assertEqual(r["profiles"], combo)

    def test_unknown_empty_and_duplicate_rejected(self):
        with self.assertRaises(profiles.ProfileError):
            profiles.resolve_profiles([], self.rules)
        with self.assertRaises(profiles.ProfileError):
            profiles.resolve_profiles(["unknown"], self.rules)
        with self.assertRaises(profiles.ProfileError):
            profiles.resolve_profiles(["buck_power", "buck_power"], self.rules)


if __name__ == "__main__":
    unittest.main()
