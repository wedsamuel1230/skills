import json
import unittest
from pathlib import Path

from helpers import ROOT, load_json


class RulesTests(unittest.TestCase):
    def setUp(self):
        self.rules = load_json(ROOT / "docs" / "pcb-numbers.json")["workflow_v5"]

    def test_v5_is_authoritative(self):
        self.assertEqual(self.rules["precedence"][0], "workflow_v5")
        self.assertIn("workflow_v4_1", self.rules["precedence"])
        ar = self.rules["authoritative_rules"]
        self.assertEqual(ar["courtyard_overlap_pairs_max"], 0)
        self.assertEqual(ar["non_critical_hand_solder_body_gap_recommended_mm"], 2.0)
        self.assertTrue(ar["usb_skew_0_25_is_project_target_not_usb_spec"])
        self.assertEqual(ar["non_high_speed_90_corner"], "advisory_not_release_blocker")
        self.assertEqual(ar["single_pin_nets"], "unexplained single-pin nets max 0; allowlisted NC/test provisions explicitly classified")
        self.assertIn("no universal <=2 signal via cap", ar["via_budget"])
        self.assertIn("return-path coverage", ar["stitching"])
        self.assertTrue(ar["unknown_state_blocks_release"])

    def test_superseded_rules_are_explicit(self):
        ids = {r["id"] for r in self.rules["superseded_rules"]}
        for expected in ["v3_90deg_zero", "v3_signal_via_le_2", "v3_stitching_uniform_5_10",
                         "v3_five_zones_universal", "v3_1pin_net_zero", "v3_full_board_3v3_pour_ban",
                         "v3_pour_never_trunk", "v3_blanket_2mm_body_gap", "v3_usb_skew_0_25_hard",
                         "v3_title_block_instant_reject", "v3_decoupling_3mm_pass"]:
            self.assertIn(expected, ids)
        for r in self.rules["superseded_rules"]:
            self.assertIn(r["status"], {"downgraded", "superseded", "refined"})
            self.assertTrue(r["replacement"])

    def test_docs_declare_v5_precedence_not_silent_old_gate(self):
        w = (ROOT / "docs" / "easyeda-workflow.md").read_text(encoding="utf-8")
        g = (ROOT / "docs" / "pcb-design-guardrails.md").read_text(encoding="utf-8")
        r = (ROOT / "easyeda-official-skill-workflow" / "RUNBOOK.md").read_text(encoding="utf-8")
        c = (ROOT / ".opencode" / "commands" / "easyeda.md").read_text(encoding="utf-8")
        for text in (w, g, r, c):
            self.assertIn("v5", text)
            self.assertIn("supersed", text.lower())
        self.assertIn("Gate 0", w)
        self.assertIn("## 20.", g)
        self.assertIn("workflow_v5", w)
        self.assertIn("0.25 mm USB skew", w)
        self.assertIn("2 mm body gap", w)

    def test_ticket_plan_exists(self):
        p = ROOT / "memory-bank" / "plans" / "2026-12-27-pcb-workflow-v5" / "tickets.md"
        self.assertTrue(p.is_file())
        t = p.read_text(encoding="utf-8")
        for i in range(1, 20):
            self.assertIn(f"V5-{i:02d}", t)


if __name__ == "__main__":
    unittest.main()
