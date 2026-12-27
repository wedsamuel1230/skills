import unittest

from helpers import FIX, load_fixture
import gate0_offline


class Gate0OfflineTests(unittest.TestCase):
    def test_positive_fixtures(self):
        fx = load_fixture("geometry/fixtures.json")
        res = gate0_offline.run_fixtures(fx)
        self.assertEqual(res["status"], "PASS", res)
        c = res["checks"]
        self.assertAlmostEqual(c["segment_100mil_mm"], 2.540, delta=0.01)
        self.assertAlmostEqual(c["trace_10mil_mm"], 0.254, delta=0.01)
        self.assertAlmostEqual(c["board_1000mil_mm"], 25.400, delta=0.01)
        self.assertAlmostEqual(c["pad_separation_5mm"], 5.0, delta=0.01)
        self.assertEqual(c["known_via_count"], 3)
        self.assertEqual(c["right_angle_turn_count"], 1)
        self.assertEqual(c["antenna_intrusion_count"], 1)
        self.assertTrue(c["coverage_supported"])

    def test_empty_or_partial_fails_closed(self):
        self.assertNotEqual(gate0_offline.run_fixtures({"geometry": {}})["status"], "PASS")
        with self.assertRaises(ValueError):
            gate0_offline.segment_length_mm([], "mil")
        fx = load_fixture("geometry/fixtures.json")
        fx["geometry"]["segments"] = fx["geometry"]["segments"][:1]
        res = gate0_offline.run_fixtures(fx)
        self.assertEqual(res["status"], "FAIL")
        self.assertIn("trace_10mil_mm", res["missing"])
        fx = load_fixture("geometry/fixtures.json")
        fx["geometry"]["coverage"] = fx["geometry"]["coverage"][:-1]
        self.assertNotEqual(gate0_offline.run_fixtures(fx)["status"], "PASS")

    def test_unit_conversion_and_intrusion(self):
        self.assertAlmostEqual(gate0_offline.mil_to_mm(10), 0.254)
        self.assertEqual(gate0_offline.count_right_angles([[0, 0], [10, 0], [10, 10], [0, 10]]), 2)
        self.assertTrue(gate0_offline.rects_intersect({"x0": 0, "y0": 0, "x1": 2, "y1": 2}, {"x0": 1, "y0": 1, "x1": 3, "y1": 3}))


if __name__ == "__main__":
    unittest.main()
