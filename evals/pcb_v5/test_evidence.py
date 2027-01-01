import copy
import json
import unittest

from helpers import FIX, load_json
import check_evidence


class EvidenceTests(unittest.TestCase):
    def setUp(self):
        self.manifest = load_json(FIX / "evidence" / "manifest.json")
        self.record = load_json(FIX / "evidence" / "valid_pass.json")
        self.manifest_path = FIX / "evidence" / "manifest.json"

    def test_valid_record_passes(self):
        res = check_evidence.evaluate_file(FIX / "evidence" / "valid_pass.json", self.manifest_path)
        self.assertEqual(res["status"], "PASS", res)
        self.assertEqual(res["errors"], [])

    def test_stale_revision_fails(self):
        rec = copy.deepcopy(self.record)
        rec["design_revision"] = "A"
        self.assertTrue(check_evidence.validate_evidence(rec, self.manifest, self.manifest_path))

    def test_wrong_artifact_and_rule_digests_fail(self):
        for field in ("artifact_digest", "rule_digest"):
            rec = copy.deepcopy(self.record)
            rec[field] = "0" * 64
            self.assertTrue(check_evidence.validate_evidence(rec, self.manifest, self.manifest_path))

    def test_missing_raw_evidence_fails(self):
        rec = copy.deepcopy(self.record)
        rec["raw_evidence"] = "raw/does-not-exist.json"
        self.assertTrue(check_evidence.validate_evidence(rec, self.manifest, self.manifest_path))

    def test_coverage_zero_or_mismatch_fails(self):
        for measured, expected in ((0, 2), (1, 2)):
            rec = copy.deepcopy(self.record)
            rec["coverage"] = {"expected": expected, "measured": measured}
            self.assertTrue(check_evidence.validate_evidence(rec, self.manifest, self.manifest_path))

    def test_unknown_never_pass(self):
        rec = copy.deepcopy(self.record)
        rec["status"] = "UNKNOWN"
        errors = check_evidence.validate_evidence(rec, self.manifest, self.manifest_path)
        self.assertFalse(errors)
        # Validator returns UNKNOWN, never PASS.
        p = FIX / "evidence" / "_tmp_unknown.json"
        p.write_text(json.dumps(rec), encoding="utf-8")
        try:
            res = check_evidence.evaluate_file(p, self.manifest_path)
            self.assertNotEqual(res["status"], "PASS")
            self.assertEqual(res["status"], "UNKNOWN")
        finally:
            p.unlink()

    def test_missing_required_field_fails(self):
        rec = copy.deepcopy(self.record)
        rec.pop("method")
        self.assertTrue(check_evidence.validate_evidence(rec, self.manifest, self.manifest_path))

    def test_unknown_scope_tag_fails_closed(self):
        rec = copy.deepcopy(self.record)
        rec["scope"] = ["courtyard", "made_up_scope"]
        errs = check_evidence.validate_evidence(rec, self.manifest, self.manifest_path)
        self.assertTrue(any("unknown scope" in e for e in errs), errs)


if __name__ == "__main__":
    unittest.main()
