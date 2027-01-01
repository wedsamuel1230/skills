"""T12 first-article plan/measurement-log validator (V5-13)."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def _has_raw(obj: dict) -> bool:
    return bool(obj.get("raw")) and bool(obj.get("timestamp")) and obj.get("performed") is True


def validate_first_article(record: dict) -> dict:
    errors: list[str] = []
    if not isinstance(record, dict):
        return {"status": "FAIL", "errors": ["record not object"]}
    if record.get("status") == "BLOCKED" or record.get("equipment_unavailable"):
        return {"status": "BLOCKED", "errors": ["measurement equipment unavailable; not PASS"]}
    for key in ("board", "revision"):
        if not record.get(key):
            errors.append(f"missing {key}")
    checks = {}

    def step(name, ok, msg):
        checks[name] = "PASS" if ok else "FAIL"
        if not ok:
            errors.append(msg)

    u = record.get("unpowered_inspection", {})
    step("unpowered_inspection", _has_raw(u) and u.get("shorts", 1) == 0 and u.get("polarity_discrepancies", 1) == 0,
         "unpowered continuity/diode/polarity inspection incomplete or non-zero")
    c = record.get("current_limited_start", {})
    step("current_limited_start", _has_raw(c) and c.get("voltage_v", 0) > 0 and c.get("current_limit_a", 0) > 0
         and c.get("measured_current_a") is not None and 0 <= c.get("measured_current_a", 1) <= c.get("current_limit_a", 0),
         "current-limited low-stress first start missing or measured current exceeded limit")
    rails = record.get("rails", [])
    step("rails", bool(rails) and all(
        r.get("measured_v") is not None and r.get("min_v") is not None and r.get("max_v") is not None
        and float(r["min_v"]) <= float(r["measured_v"]) <= float(r["max_v"])
        and r.get("raw") and r.get("timestamp") and r.get("performed") is True for r in rails),
         "rail measurements missing raw/timestamp/values or measured value outside approved envelope")
    for name, need in (("cold_boot", 20), ("reset", 20), ("firmware_download", 5)):
        obj = record.get(name, {})
        ok = obj.get("performed") is True and obj.get("attempts", 0) >= need and obj.get("passed") == obj.get("attempts") and bool(obj.get("raw")) and bool(obj.get("timestamp"))
        step(name, ok, f"{name} requires {need}/{need} with raw timestamped log")
    usb = record.get("usb_orientation", {})
    step("usb_orientation", usb.get("performed") is True and usb.get("orientation_1") is True and usb.get("orientation_2") is True and bool(usb.get("raw")) and bool(usb.get("timestamp")),
         "both USB-C orientations must be tested when USB is present")
    sim = record.get("simultaneous_power", {})
    step("simultaneous_power", sim.get("performed") is True and sim.get("backfeed_prohibited") is True and bool(sim.get("raw")) and bool(sim.get("timestamp")),
         "simultaneous power-source backfeed test missing")
    ml = record.get("max_load_thermal", {})
    step("max_load_thermal", ml.get("performed") is True and ml.get("stabilized") is True and ml.get("max_temp_c") is not None
         and ml.get("max_temp_limit_c") is not None and float(ml["max_temp_c"]) <= float(ml["max_temp_limit_c"])
         and bool(ml.get("raw")) and bool(ml.get("timestamp")),
         "max intended load thermal stabilization missing or temperature exceeds limit")
    corners = record.get("converter_corners", [])
    def corner_ok(x):
        try:
            nom = float(x["nominal_vout_v"]); tol = float(x["nominal_vout_v"]) * float(x["tolerance_percent"]) / 100.0
            return (x.get("passed") is True and x.get("vin_v") is not None and float(x["measured_vout"]) is not None
                    and abs(float(x["measured_vout"]) - nom) <= tol and x.get("raw") and x.get("timestamp"))
        except (KeyError, TypeError, ValueError):
            return False
    step("converter_corners", bool(corners) and all(corner_ok(x) for x in corners),
         "converter VIN/load corner measurements missing or outside VOUT tolerance")
    ripple = record.get("ripple_sw_overshoot", {})
    step("ripple_sw_overshoot", ripple.get("performed") is True and bool(ripple.get("probe_method")) and bool(ripple.get("raw")) and bool(ripple.get("timestamp")),
         "ripple/SW overshoot probe method + measurements missing")
    th = record.get("thermal", {})
    step("thermal", th.get("performed") is True and bool(th.get("raw")) and bool(th.get("timestamp")) and bool(th.get("temperatures")),
         "thermal measurement map missing")
    if record.get("polarity_fix_after_test") is True and record.get("restart_from_step1") is not True:
        errors.append("polarity fix requires restart from step 1")
    if record.get("claims_working") is True and errors:
        errors.append("cannot claim working/production with incomplete first-article evidence")
    status = "PASS" if not errors else "FAIL"
    return {"status": status, "errors": errors, "checks": checks}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--log", required=True)
    args = ap.parse_args(argv)
    result = validate_first_article(json.loads(Path(args.log).read_text(encoding="utf-8")))
    print(json.dumps(result, indent=2))
    return 0 if result["status"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
