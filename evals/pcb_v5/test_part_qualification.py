import copy
import unittest

from helpers import load_fixture
import check_part_qualification


class PartQualificationTests(unittest.TestCase):
    def setUp(self):
        self.rec = load_fixture("parts/xl1509_qualified.json")

    def test_valid_part_passes(self):
        self.assertEqual(check_part_qualification.validate_part(self.rec), [])

    def test_swapped_footprint_pin_fails(self):
        r = copy.deepcopy(self.rec)
        r["footprint_pads"][0]["function"] = "GND"
        errs = check_part_qualification.validate_part(r)
        self.assertTrue(any("pin 1" in e and "mismatch" in e for e in errs), errs)

    def test_family_shorthand_and_missing_fields_fail(self):
        for mutate in (
            lambda x: x.update(full_mpn="XL1509"),
            lambda x: x.update(view="unknown"),
            lambda x: x.pop("body_mm"),
            lambda x: x["datasheet"].pop("page"),
            lambda x: x.update(exposed_pad_required=True, exposed_pad=None),
            lambda x: x["footprint_pads"].pop(),
        ):
            r = copy.deepcopy(self.rec)
            mutate(r)
            self.assertTrue(check_part_qualification.validate_part(r))

    def test_missing_envelope_fails(self):
        r = copy.deepcopy(self.rec)
        r["body_mm"]["height"] = 0
        self.assertTrue(any("envelope" in e for e in check_part_qualification.validate_part(r)))


if __name__ == "__main__":
    unittest.main()
