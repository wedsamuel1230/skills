"""Physical placement / routed-path / keepout / return-path verifier (V5-11)."""
from __future__ import annotations

import json
import sys
from pathlib import Path


def rects_intersect(a: dict, b: dict) -> bool:
    return not (a["x1"] <= b["x0"] or b["x1"] <= a["x0"] or a["y1"] <= b["y0"] or b["y1"] <= a["y0"])


def _seg_intersects_rect(p1, p2, r) -> bool:
    # axis-aligned or general segment vs rectangle: sample-free Liang-Barsky
    x1, y1 = p1
    x2, y2 = p2
    dx, dy = x2 - x1, y2 - y1
    p = [-dx, dx, -dy, dy]
    q = [x1 - r["x0"], r["x1"] - x1, y1 - r["y0"], r["y1"] - y1]
    u1, u2 = 0.0, 1.0
    for pi, qi in zip(p, q):
        if pi == 0:
            if qi < 0:
                return False
        else:
            t = qi / pi
            if pi < 0:
                u1 = max(u1, t)
            else:
                u2 = min(u2, t)
    return u1 <= u2


def verify_layout(snapshot: dict) -> dict:
    if not isinstance(snapshot, dict) or not snapshot:
        return {"status": "BLOCKED", "errors": ["empty snapshot"], "checks": []}
    checks = []
    comps = snapshot.get("components", {}) or {}
    expected_components = snapshot.get("expected_components", len(comps))
    if expected_components != len(comps) or not comps:
        checks.append({"check_id": "coverage.components", "status": "BLOCKED",
                       "detail": f"expected {expected_components} components, got {len(comps)}"})
    for ref, c in comps.items():
        if not c.get("body"):
            checks.append({"check_id": f"envelope.{ref}", "status": "BLOCKED",
                           "detail": f"missing body envelope for {ref}"})
    # body-vs-body and body-vs-other-pad intersections
    names = list(comps)
    for i, r1 in enumerate(names):
        b1 = comps[r1].get("body")
        if not b1:
            continue
        for r2 in names[i + 1:]:
            b2 = comps[r2].get("body")
            if b2 and rects_intersect(b1, b2):
                checks.append({"check_id": f"courtyard.body.{r1}-{r2}", "status": "FAIL",
                               "detail": f"body envelopes overlap: {r1}, {r2}"})
            for pad in comps[r2].get("pads", []) or []:
                if rects_intersect(b1, pad):
                    checks.append({"check_id": f"courtyard.body_pad.{r1}-{r2}", "status": "FAIL",
                                   "detail": f"{r1} body overlaps {r2} pad"})
    # antenna keepout copper exclusion
    keep = snapshot.get("antenna_keepout")
    if keep:
        for c in snapshot.get("copper", []) or []:
            if rects_intersect(c, keep):
                checks.append({"check_id": f"antenna.copper.{c.get('id','feature')}", "status": "FAIL",
                               "detail": "copper in antenna exclusion region"})
        for ref, c in comps.items():
            if c.get("body") and rects_intersect(c["body"], keep):
                checks.append({"check_id": f"antenna.component.{ref}", "status": "FAIL",
                               "detail": "component in antenna exclusion region"})
    # reference plane cuts under critical routes
    critical = set(snapshot.get("critical_nets", []) or [])
    for route in snapshot.get("routes", []) or []:
        net = route.get("net")
        pts = route.get("points", [])
        if net in critical:
            for cut in snapshot.get("reference_cutouts", []) or []:
                if any(_seg_intersects_rect(a, b, cut) for a, b in zip(pts, pts[1:])):
                    checks.append({"check_id": f"reference_cut.{net}", "status": "FAIL",
                                   "detail": f"reference-plane cut under critical net {net}"})
    # actual copper path length for decoupling (not pad distance)
    for req in snapshot.get("decoupling", []) or []:
        path = req.get("copper_path_mm")
        limit = req.get("max_path_mm")
        if path is None:
            checks.append({"check_id": f"decoupling_path.{req.get('cap')}", "status": "BLOCKED",
                           "detail": "copper path length missing"})
        elif path > limit:
            checks.append({"check_id": f"decoupling_path.{req.get('cap')}", "status": "FAIL",
                           "detail": f"routed path {path} mm exceeds {limit} mm (pad distance {req.get('pad_distance_mm')} mm)"})
        else:
            checks.append({"check_id": f"decoupling_path.{req.get('cap')}", "status": "PASS",
                           "detail": f"routed path {path} mm <= {limit} mm"})
    status = "FAIL" if any(c["status"] == "FAIL" for c in checks) else ("BLOCKED" if any(c["status"] == "BLOCKED" for c in checks) else "PASS")
    return {"status": status, "checks": checks, "coverage": {"components": len(comps), "expected": expected_components}}


def main(argv: list[str] | None = None) -> int:
    import argparse
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--snapshot", required=True)
    args = ap.parse_args(argv)
    result = verify_layout(json.loads(Path(args.snapshot).read_text(encoding="utf-8")))
    print(json.dumps(result, indent=2))
    return 0 if result["status"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
