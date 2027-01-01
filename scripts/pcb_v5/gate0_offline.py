"""Gate 0 offline unit/coverage fixtures (V5-05).

This proves the offline conversion/measurement code against known geometry and
fails closed on empty/partial data. It intentionally does not claim a live
EasyEDA qualification; V5-06/V5-16 remain BLOCKED until run with a real editor.
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path

MM_PER_MIL = 0.0254
TOL_MM = 0.01
SUPPORTED_MODES = {"rotated_component", "bottom_component", "mirrored_footprint", "non_circular_pad", "arc", "polygon", "locked_primitive", "filled_pour"}


def mil_to_mm(v: float) -> float:
    return v * MM_PER_MIL


def segment_length_mm(points: list[list[float]], unit: str = "mm") -> float:
    if len(points) < 2:
        raise ValueError("empty/partial segment list")
    scale = MM_PER_MIL if unit == "mil" else 1.0
    return sum(math.hypot((b[0] - a[0]) * scale, (b[1] - a[1]) * scale) for a, b in zip(points, points[1:]))


def pad_separation_mm(p1: dict, p2: dict) -> float:
    if not p1 or not p2:
        raise ValueError("missing pad")
    # center to center; fixtures use circular pads of radius 0
    return math.hypot(p2["x"] - p1["x"], p2["y"] - p1["y"])


def count_right_angles(points: list[list[float]]) -> int:
    if len(points) < 3:
        return 0
    count = 0
    for a, b, c in zip(points, points[1:], points[2:]):
        v1 = (b[0] - a[0], b[1] - a[1])
        v2 = (c[0] - b[0], c[1] - b[1])
        n1, n2 = math.hypot(*v1), math.hypot(*v2)
        if n1 == 0 or n2 == 0:
            continue
        cosang = max(-1.0, min(1.0, (v1[0] * v2[0] + v1[1] * v2[1]) / (n1 * n2)))
        ang = abs(math.degrees(math.acos(cosang)))
        if abs(ang - 90.0) <= 1e-6:
            count += 1
    return count


def rects_intersect(a: dict, b: dict) -> bool:
    return not (a["x1"] <= b["x0"] or b["x1"] <= a["x0"] or a["y1"] <= b["y0"] or b["y1"] <= a["y0"])


EXPECTED = {
    "segment_100mil_mm": 2.540,
    "trace_10mil_mm": 0.254,
    "board_1000mil_mm": 25.400,
    "pad_separation_5mm": 5.000,
    "known_via_count": 3,
    "right_angle_turn_count": 1,
    "antenna_intrusion_count": 1,
    "coverage_supported": True,
}


def _matches(name, value) -> bool:
    exp = EXPECTED.get(name)
    if isinstance(exp, bool):
        return value is exp
    if isinstance(exp, (int, float)) and isinstance(value, (int, float)):
        return abs(value - exp) <= TOL_MM
    return False


def run_fixtures(fixtures: dict) -> dict:
    checks = {}
    try:
        seg = fixtures.get("geometry", {}).get("segments", [])
        checks["segment_100mil_mm"] = segment_length_mm(seg[0], "mil") if seg else None
        checks["trace_10mil_mm"] = segment_length_mm(seg[1], "mil") if len(seg) > 1 else None
        board = fixtures.get("geometry", {}).get("board_mil", [])
        checks["board_1000mil_mm"] = mil_to_mm(board[0]) if board else None
        pads = fixtures.get("geometry", {}).get("pads", [])
        checks["pad_separation_5mm"] = pad_separation_mm(pads[0], pads[1]) if len(pads) >= 2 else None
        vias = fixtures.get("geometry", {}).get("vias", [])
        checks["known_via_count"] = len(vias) if vias else None
        turns = fixtures.get("geometry", {}).get("turn_polyline", [])
        checks["right_angle_turn_count"] = count_right_angles(turns) if turns else None
        antenna = fixtures.get("geometry", {}).get("antenna", {})
        copper = antenna.get("copper") or []
        keep = antenna.get("keepout")
        checks["antenna_intrusion_count"] = sum(1 for c in copper if rects_intersect(c, keep)) if (copper and keep) else None
        coverage = fixtures.get("geometry", {}).get("coverage", [])
        checks["coverage_supported"] = sorted(set(coverage)) == sorted(SUPPORTED_MODES)
    except ValueError as exc:
        return {"status": "BLOCKED", "error": str(exc), "checks": checks}
    # Every required fixture must produce a passing value; empty/partial/false is not PASS.
    missing = [k for k, v in checks.items() if v is None or v is False]
    failed = [k for k, v in checks.items() if v is not None and not _matches(k, v)]
    status = "FAIL" if (missing or failed) else "PASS"
    return {"status": status, "missing": missing, "failed": failed, "checks": checks}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--fixtures", default="evals/pcb_v5/fixtures/geometry/fixtures.json")
    args = ap.parse_args(argv)
    result = run_fixtures(json.loads(Path(args.fixtures).read_text(encoding="utf-8")))
    print(json.dumps(result, indent=2))
    return 0 if result["status"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
