"""Evidence record validator with revision/artifact/rule binding (V5-03)."""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

STATES = {"PASS", "FAIL", "BLOCKED", "UNKNOWN", "N/A"}
REQUIRED = [
    "check_id", "design_revision", "artifact_digest", "rule_digest",
    "verifier_version", "editor_version", "method", "measurement",
    "acceptance", "coverage", "status", "raw_evidence", "timestamp",
]
MEASUREMENT = ["from", "to", "net", "quantity", "value", "unit"]
ACCEPTANCE = ["operator", "limit"]
COVERAGE = ["expected", "measured"]
SCOPE_VOCAB = {
    "ratings", "package", "pin_map", "footprint", "electrical", "mechanical",
    "part_qualification", "netlist", "erc", "pcb_agreement", "routing",
    "functional_assertions", "layout", "manufacturing", "distances", "courtyard",
    "3d", "drc", "geometry_lint", "return_paths", "manufacturing_outputs",
    "ground_continuity", "keepouts", "copper_path", "impedance", "via_assumptions",
    "fab_rules", "package_verification", "every_dependent_verification_result",
    "fixture_tests", "verification_results",
}


def sha256_file(path: str | Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


def _resolve(path: str, base: Path, evidence_dir: Path | None = None) -> Path | None:
    if not path:
        return None
    p = Path(path)
    candidates = [p] if p.is_absolute() else []
    if not p.is_absolute():
        candidates.append(base / p)
        if evidence_dir is not None:
            candidates.append(evidence_dir / p)
    for c in candidates:
        if c.exists():
            return c
    return None


def validate_evidence(record: dict, manifest: dict, manifest_path: str | Path | None = None, raw_base: Path | None = None) -> list[str]:
    errors: list[str] = []
    if not isinstance(record, dict):
        return ["record is not an object"]
    missing = [k for k in REQUIRED if k not in record or record.get(k) in ("", None)]
    if missing:
        errors.append("missing required field(s): " + ", ".join(missing))
    status = record.get("status")
    if status not in STATES:
        errors.append(f"invalid status: {status!r}")
    if "scope" in record:
        scope = record.get("scope")
        if not isinstance(scope, list) or not scope:
            errors.append("scope must be a non-empty list when present")
        else:
            unknown = [s for s in scope if s not in SCOPE_VOCAB]
            if unknown:
                errors.append("unknown scope tag(s): " + ", ".join(map(str, unknown)))
    if isinstance(record.get("measurement"), dict):
        miss = [k for k in MEASUREMENT if k not in record["measurement"]]
        if miss:
            errors.append("measurement missing: " + ", ".join(miss))
    if isinstance(record.get("acceptance"), dict):
        miss = [k for k in ACCEPTANCE if k not in record["acceptance"]]
        if miss:
            errors.append("acceptance missing: " + ", ".join(miss))
    cov = record.get("coverage")
    if not isinstance(cov, dict) or any(k not in cov for k in COVERAGE):
        errors.append("coverage must contain expected and measured")
    else:
        exp, meas = cov.get("expected"), cov.get("measured")
        if not isinstance(exp, int) or not isinstance(meas, int):
            errors.append("coverage values must be integers")
        else:
            if status == "PASS":
                if meas <= 0:
                    errors.append("PASS requires positive coverage.measured")
                if meas != exp:
                    errors.append("PASS requires coverage.measured == coverage.expected")
            if exp < 0 or meas < 0:
                errors.append("coverage cannot be negative")

    if not isinstance(manifest, dict):
        errors.append("manifest is not an object")
        return errors
    base = Path(manifest_path).resolve().parent if manifest_path else Path(".")
    rev = manifest.get("design_revision")
    if rev is not None and record.get("design_revision") != rev:
        errors.append(f"stale revision: record={record.get('design_revision')!r} manifest={rev!r}")

    def check_digest(field: str, manifest_digest_key: str, manifest_path_key: str) -> None:
        expected = manifest.get(manifest_digest_key)
        artifact_path = manifest.get(manifest_path_key)
        if expected is None:
            errors.append(f"manifest missing {manifest_digest_key}")
            return
        if artifact_path:
            resolved = _resolve(artifact_path, base)
            if resolved is None:
                errors.append(f"manifest file missing: {artifact_path}")
                return
            actual = sha256_file(resolved)
            if actual != expected:
                errors.append(f"manifest digest mismatch for {manifest_digest_key}")
            if field in record and record.get(field) != actual:
                errors.append(f"{field} does not match manifest artifact")
        elif field in record and record.get(field) != expected:
            errors.append(f"{field} does not match manifest {manifest_digest_key}")

    check_digest("artifact_digest", "artifact_digest", "artifact_path")
    check_digest("rule_digest", "rule_digest", "rule_path")

    raw = record.get("raw_evidence")
    if raw:
        ev_dir = raw_base if raw_base is not None else (Path(manifest_path).resolve().parent if manifest_path else None)
        if _resolve(raw, base, ev_dir) is None:
            errors.append(f"raw_evidence not found: {raw}")
    # A missing raw file or failed digest cannot be rescued by a PASS comment.
    return errors


def evaluate_file(evidence_path: str | Path, manifest_path: str | Path) -> dict:
    record = json.loads(Path(evidence_path).read_text(encoding="utf-8"))
    manifest = json.loads(Path(manifest_path).read_text(encoding="utf-8"))
    errors = validate_evidence(record, manifest, manifest_path, raw_base=Path(evidence_path).resolve().parent)
    status = "PASS" if not errors and record.get("status") == "PASS" else "FAIL"
    if record.get("status") in ("BLOCKED", "UNKNOWN") and not errors:
        status = record["status"]
    return {"status": status, "check_id": record.get("check_id"), "errors": errors}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--evidence", required=True)
    ap.add_argument("--manifest", required=True)
    args = ap.parse_args(argv)
    result = evaluate_file(args.evidence, args.manifest)
    print(json.dumps(result, indent=2))
    return 0 if result["status"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
