import json
import subprocess
import sys
import unittest

from helpers import FIX, ROOT, SCRIPTS
import invalidate


class InvalidationTests(unittest.TestCase):
    def setUp(self):
        self.graph = invalidate.load_graph(ROOT / "docs" / "pcb-numbers.json")
        self.records = [
            {"check_id": "r.courtyard", "scope": ["courtyard", "distances"]},
            {"check_id": "r.drc", "scope": ["drc", "geometry_lint"]},
            {"check_id": "r.package", "scope": ["package", "package_verification"]},
            {"check_id": "r.elec", "scope": ["electrical", "pin_map", "ratings"]},
            {"check_id": "r.fixture", "scope": ["fixture_tests", "verification_results"]},
            {"check_id": "r.misc", "scope": ["courtyard"]},
        ]

    def test_each_change_class(self):
        cases = {
            "component_position": {"r.courtyard", "r.misc", "r.package"},
            "component_mpn": {"r.elec", "r.package"},
            "routing": {"r.drc", "r.package"},
            "export_settings": {"r.package"},
            "stackup": {"r.package"},
            "schematic_connectivity": {"r.elec"},
            "verifier_code_change": {"r.fixture"},
            "rule_change": {"r.courtyard", "r.drc", "r.package", "r.elec", "r.fixture", "r.misc"},
        }
        for changed, expected in cases.items():
            got = set(invalidate.invalidate_check_ids(changed, self.records, self.graph)["invalidated_check_ids"])
            self.assertEqual(got, expected, changed)

    def test_no_change_and_unknown(self):
        # A change class with no matching record scope leaves evidence reusable.
        self.assertEqual(invalidate.invalidate_check_ids("schematic_connectivity", [{"check_id": "r.none", "scope": ["fixture_tests"]}], self.graph)["invalidated_check_ids"], [])
        self.assertIn("error", invalidate.invalidate_check_ids("not_a_class", self.records, self.graph))

    def test_cli(self):
        p = subprocess.run([sys.executable, str(SCRIPTS / "invalidate.py"), "--changed", "component_position:C3",
                            "--evidence", str(FIX / "evidence")], cwd=ROOT, capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        out = json.loads(p.stdout)
        self.assertIn("V5.FIXTURE.COURTYARD", out["invalidated_check_ids"])


if __name__ == "__main__":
    unittest.main()
