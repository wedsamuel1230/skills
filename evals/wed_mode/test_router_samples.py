#!/usr/bin/env python3
"""Static contract tests for wed-mode router samples and playbook files."""

from __future__ import annotations

import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SAMPLES = ROOT / "evals" / "wed_mode" / "router_samples.json"
PLAYBOOKS = ROOT / "packs" / "wed-mode" / "skills" / "wed-mode" / "references" / "playbooks"
EXPECTED_PLAYBOOKS = (
    "pcb-review",
    "fyp-debug",
    "stt-tts",
    "competition",
    "repo-cleanup",
    "ig-audit",
    "generic",
)


class RouterSampleTests(unittest.TestCase):
    def test_samples_cover_all_playbooks_and_levels(self) -> None:
        data = json.loads(SAMPLES.read_text(encoding="utf-8"))
        samples = data.get("samples", [])
        self.assertGreaterEqual(len(samples), 10)
        playbooks = {s["expected_playbook"] for s in samples}
        levels = {s["expected_level"] for s in samples}
        self.assertEqual(playbooks, set(EXPECTED_PLAYBOOKS))
        self.assertEqual(levels, {"L1", "L2", "L3"})
        ids = [s["id"] for s in samples]
        self.assertEqual(len(ids), len(set(ids)))
        for sample in samples:
            self.assertTrue(sample["prompt"].strip())
            self.assertTrue(sample["expected_playbook"])
            self.assertIn(sample["expected_level"], {"L1", "L2", "L3"})

    def test_every_playbook_file_exists_and_has_steps(self) -> None:
        for name in EXPECTED_PLAYBOOKS:
            path = PLAYBOOKS / f"{name}.md"
            self.assertTrue(path.is_file(), f"missing playbook {name}")
            text = path.read_text(encoding="utf-8")
            self.assertGreater(len(text.strip()), 100, f"playbook {name} too short")
            self.assertRegex(text, r"(?m)^(#|\d+\.|- )", f"playbook {name} lacks steps")
            self.assertIn("L", text.upper())

    def test_bootstrap_stays_light_and_contains_levels(self) -> None:
        bootstrap = (
            ROOT
            / "packs"
            / "wed-mode"
            / "skills"
            / "wed-mode"
            / "references"
            / "bootstrap.md"
        ).read_text(encoding="utf-8")
        start = bootstrap.find("<!-- wed-bootstrap:start -->")
        end = bootstrap.find("<!-- wed-bootstrap:end -->")
        self.assertGreaterEqual(start, 0)
        self.assertGreater(end, start)
        block = bootstrap[start + len("<!-- wed-bootstrap:start -->") : end].strip()
        self.assertLessEqual(len(block), 1600)
        for token in ("wed-mode", "L1", "L2", "L3"):
            self.assertIn(token, block)


if __name__ == "__main__":
    unittest.main()
