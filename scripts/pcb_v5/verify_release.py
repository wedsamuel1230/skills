"""Separate release verifier: verifies snapshot integrity + required PASS evidence (V5-14)."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import stat
import sys
from pathlib import Path

from check_evidence import validate_evidence


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


def _is_writable(path: Path) -> bool:
    mode = path.stat().st_mode
    return bool(mode & (stat.S_IWUSR | stat.S_IWGRP | stat.S_IWOTH))


def verify_release(snapshot: str | Path, submission: str | Path, out: str | Path) -> dict:
    snap, sub, out = Path(snapshot), Path(submission), Path(out)
    errors, checks = [], []

    def add(cid, st, detail):
        checks.append({"check_id": cid, "status": st, "detail": detail})
        if st != "PASS":
            errors.append(detail)

    manifest_path = snap / "snapshot_manifest.json"
    if not manifest_path.is_file():
        add("snapshot.manifest", "BLOCKED", "snapshot manifest missing")
        return {"status": "BLOCKED", "errors": errors, "checks": checks}
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    files = manifest.get("files", {}) or {}
    if not files:
        add("snapshot.files", "BLOCKED", "snapshot has no files")
    for rel, digest in files.items():
        p = snap / rel
        if not p.is_file():
            add(f"snapshot.file.{rel}", "FAIL", f"snapshot file missing: {rel}")
            continue
        if sha256_file(p) != digest:
            add(f"snapshot.hash.{rel}", "FAIL", f"snapshot file modified: {rel}")
        if _is_writable(p):
            add(f"snapshot.readonly.{rel}", "FAIL", f"snapshot file is writable: {rel}")
    if not any(Path(x).name.lower().startswith("verifier") for x in files):
        add("snapshot.verifier", "BLOCKED", "verifier missing from snapshot")
        return {"status": "BLOCKED", "isolation_level": manifest.get("isolation_level", "none"),
                "required_checks": manifest.get("required_checks", []), "checks": checks, "errors": errors}
    # load submission evidence
    records = {}
    if sub.is_dir():
        for p in sorted(sub.glob("*.json")):
            try:
                obj = json.loads(p.read_text(encoding="utf-8"))
            except Exception:
                continue
            if isinstance(obj, dict) and obj.get("check_id"):
                records[obj["check_id"]] = obj
    else:
        add("submission.dir", "BLOCKED", "submission directory missing")
    required = manifest.get("required_checks", []) or []
    if not required:
        add("submission.required_checks", "BLOCKED", "no required checks declared in snapshot manifest")
    for cid in required:
        rec = records.get(cid)
        if rec is None:
            add(f"submission.{cid}", "BLOCKED", f"required evidence missing: {cid}")
            continue
        # The release verifier must not trust bare {check_id,status} stubs:
        # every required PASS record is bound to the frozen snapshot's revision,
        # artifact/rule digests, coverage and raw evidence.
        errs = validate_evidence(rec, manifest, manifest_path, raw_base=sub)
        if errs:
            add(f"submission.{cid}", "FAIL", f"{cid} unbound/invalid evidence: {'; '.join(errs)}")
        elif rec.get("status") != "PASS":
            add(f"submission.{cid}", rec.get("status", "FAIL"), f"{cid} status {rec.get('status')}")
        else:
            add(f"submission.{cid}", "PASS", f"{cid} PASS (revision/digest/coverage bound)")
    status = "FAIL" if any(c["status"] == "FAIL" for c in checks) else ("BLOCKED" if any(c["status"] == "BLOCKED" for c in checks) else "PASS")
    report = {
        "status": status,
        "isolation_level": manifest.get("isolation_level", "none"),
        "snapshot_manifest_sha256": sha256_file(manifest_path),
        "required_checks": required,
        "checks": checks,
        "errors": errors,
    }
    out.mkdir(parents=True, exist_ok=True)
    report_path = out / "release-report.json"
    if report_path.exists():
        # Never overwrite a previously issued release report.
        return {**report, "status": "FAIL", "errors": [*errors, "release report already exists (immutable)"]}
    report_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    return report


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--snapshot", required=True)
    ap.add_argument("--submission", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args(argv)
    result = verify_release(args.snapshot, args.submission, args.out)
    print(json.dumps(result, indent=2))
    return 0 if result["status"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
