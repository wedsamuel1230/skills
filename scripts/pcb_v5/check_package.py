"""Manufacturing package manifest + independent fixture checker (V5-12)."""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

from gerber_drill_parser import outline_is_closed, parse_drill, parse_gerber, point_in_rect, segment_intersects_rect


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


def check_package(package_dir: str | Path, manifest_path: str | Path, expected_revision: str | None = None) -> dict:
    root = Path(package_dir)
    manifest = json.loads(Path(manifest_path).read_text(encoding="utf-8"))
    checks = []
    def add(cid, status, detail):
        checks.append({"check_id": cid, "status": status, "detail": detail})
    if expected_revision and manifest.get("revision") != expected_revision:
        add("package.revision", "FAIL", f"manifest revision {manifest.get('revision')} != expected {expected_revision}")
    else:
        add("package.revision", "PASS", f"revision {manifest.get('revision')}")
    files = manifest.get("files", {}) or {}
    required = manifest.get("required_files", list(files))
    missing = [f for f in required if not (root / f).is_file()]
    if missing:
        add("package.required_files", "FAIL", f"missing required files: {missing}")
    for name, dig in files.items():
        p = root / name
        if not p.is_file():
            continue
        if sha256_file(p) != dig:
            add(f"package.hash.{name}", "FAIL", "manifest hash mismatch")
    # layer set
    parsed = {}
    layers = []
    for p in sorted(root.iterdir()):
        if p.suffix in (".gtl", ".gbl", ".gko", ".gto", ".gbo"):
            g = parse_gerber(p.read_text(encoding="utf-8", errors="ignore"))
            parsed[p.name] = g
            layers.extend(g["layers"])
    for expected in manifest.get("expected_layers", []):
        if not any(expected.lower() in layer.lower() for layer in layers):
            add(f"package.layer.{expected}", "FAIL", f"layer {expected} missing")
    if not manifest.get("expected_layers") or all(not any(e.lower() in l.lower() for l in layers) for e in ["Copper,L1,Top"]):
        add("package.layers", "FAIL", "expected copper layer headers missing")
    # outline closure + bbox
    outline_files = [n for n in parsed if n.endswith(".gko")]
    if not outline_files:
        add("package.outline", "FAIL", "outline file missing")
    else:
        segs = []
        coords = []
        for n in outline_files:
            segs.extend(parsed[n]["segments"])
            coords.extend(parsed[n]["coords"])
        if not outline_is_closed(segs):
            add("package.outline_closed", "FAIL", "outline is not closed")
        if coords:
            xs = [p[0] for p in coords]; ys = [p[1] for p in coords]
            width, height = max(xs) - min(xs), max(ys) - min(ys)
            exp = manifest.get("board_mm", [0, 0])
            tol = float(manifest.get("board_tolerance_mm", 0.5))
            if abs(width - exp[0]) > tol or abs(height - exp[1]) > tol:
                add("package.board_dimensions", "FAIL", f"outline {width:.3f}x{height:.3f} mm != {exp} +/- {tol}")
            else:
                add("package.board_dimensions", "PASS", f"{width:.3f}x{height:.3f} mm")
    # antenna keepout
    keep = manifest.get("antenna_keepout_mm")
    if keep:
        for name, g in parsed.items():
            for a, b in g["segments"]:
                if segment_intersects_rect(a, b, keep):
                    add(f"package.antenna.{name}", "FAIL", f"copper in antenna exclusion region in {name}")
            for pt in g.get("flashes", []):
                if point_in_rect(pt, keep):
                    add(f"package.antenna.{name}", "FAIL", f"pad flash in antenna exclusion region in {name}")
    # drill completeness
    for kind in ("PTH", "NPTH"):
        candidates = [p for p in root.iterdir() if p.suffix == ".drl" and (p.stem.upper() == kind or p.stem.upper().endswith("-" + kind))]
        if not candidates:
            add(f"package.drill.{kind}", "FAIL", f"missing {kind} drill file")
            continue
        holes = sum(parse_drill(p.read_text(encoding="utf-8", errors="ignore"))["count"] for p in candidates)
        expected = manifest.get(f"drill_{kind.lower()}_count")
        if expected is not None and holes != expected:
            add(f"package.drill.{kind}", "FAIL", f"{kind} holes {holes} != expected {expected}")
        else:
            add(f"package.drill.{kind}", "PASS", f"{holes} {kind} holes")
    status = "FAIL" if any(c["status"] == "FAIL" for c in checks) else "PASS"
    return {"status": status, "checks": checks, "revision": manifest.get("revision")}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--package", required=True)
    ap.add_argument("--manifest", required=True)
    ap.add_argument("--expected-revision", default=None)
    args = ap.parse_args(argv)
    result = check_package(args.package, args.manifest, args.expected_revision)
    print(json.dumps(result, indent=2))
    return 0 if result["status"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
