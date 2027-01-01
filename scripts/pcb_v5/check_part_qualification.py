"""Exact-MPN part/pinout qualification checker (V5-09)."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

REQUIRED = ["ref", "manufacturer", "full_mpn", "package", "package_drawing", "datasheet", "view", "pins", "symbol_pins", "footprint_pads", "exposed_pad", "exposed_pad_required", "land_pattern", "body_mm"]
FAMILY_ONLY = {"SS54", "SS36", "XL1509", "AMS1117", "SS34"}


def validate_part(record: dict) -> list[str]:
    errors: list[str] = []
    if not isinstance(record, dict):
        return ["record is not object"]
    for k in REQUIRED:
        if k not in record:
            errors.append(f"missing required field: {k}")
    mpn = record.get("full_mpn")
    if mpn in FAMILY_ONLY or (isinstance(mpn, str) and not any(ch.isdigit() for ch in mpn)):
        errors.append("family shorthand / unqualified MPN")
    if record.get("view") not in ("top", "bottom"):
        errors.append("view must be top or bottom")
    ds = record.get("datasheet") or {}
    if not isinstance(ds, dict) or not ds.get("page") or not ds.get("revision"):
        errors.append("datasheet page/revision required")
    body = record.get("body_mm") or {}
    for k in ("length", "width", "height", "tolerance"):
        if not isinstance(body.get(k), (int, float)) or body.get(k, 0) < 0:
            errors.append(f"body_mm.{k} must be non-negative number")
    if not (isinstance(body.get("length"), (int, float)) and body.get("length", 0) > 0 and body.get("width", 0) > 0 and body.get("height", 0) > 0):
        errors.append("body envelope must have positive length/width/height")
    if not isinstance(record.get("land_pattern"), str) or not record.get("land_pattern"):
        errors.append("land_pattern required")
    if record.get("exposed_pad_required") is True and record.get("exposed_pad") in (None, ""):
        errors.append("required exposed/thermal pad not assigned")
    # datasheet -> symbol -> footprint function equality and coverage
    def map_pins(items, key="number"):
        if not isinstance(items, list) or not items:
            errors.append("pin table empty/partial")
            return {}
        out = {}
        for it in items:
            if not isinstance(it, dict) or key not in it or "function" not in it:
                errors.append("pin entry missing number/function")
                continue
            n = str(it[key])
            if n in out and out[n] != it["function"]:
                errors.append(f"duplicate/conflicting pin number {n}")
            out[n] = it["function"]
        return out

    ds_map = map_pins(record.get("pins"))
    sy_map = map_pins(record.get("symbol_pins"))
    fp_map = map_pins(record.get("footprint_pads"))
    if ds_map and sy_map and set(ds_map) != set(sy_map):
        errors.append("symbol pin coverage does not match datasheet pins")
    if ds_map and fp_map and set(ds_map) != set(fp_map):
        errors.append("footprint pad coverage does not match datasheet pins")
    for n in sorted(set(ds_map) & set(sy_map) & set(fp_map)):
        if not (ds_map[n] == sy_map[n] == fp_map[n]):
            errors.append(f"pin {n} function mismatch: datasheet={ds_map[n]} symbol={sy_map[n]} footprint={fp_map[n]}")
    if record.get("kind") == "module":
        mod = record.get("module") or {}
        for k in ("board_length_mm", "board_width_mm", "header_pitch_mm", "row_spacing_mm", "pin1_marked", "viewed_from"):
            if k not in mod or mod.get(k) in (None, ""):
                errors.append(f"module field missing: {k}")
    return errors


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--records", required=True)
    args = ap.parse_args(argv)
    root = Path(args.records)
    files = sorted(root.glob("*.json")) if root.is_dir() else [root]
    results = {}
    for p in files:
        rec = json.loads(p.read_text(encoding="utf-8"))
        errs = validate_part(rec)
        results[str(p)] = {"status": "PASS" if not errs else "FAIL", "errors": errs}
    status = "PASS" if all(v["status"] == "PASS" for v in results.values()) and results else "FAIL"
    print(json.dumps({"status": status, "records": results}, indent=2))
    return 0 if status == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
