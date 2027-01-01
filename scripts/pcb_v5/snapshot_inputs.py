"""Freeze approved verification inputs into a read-only snapshot (V5-14)."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import stat
import sys
from pathlib import Path


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


def make_snapshot(source: str | Path, dest: str | Path, required_checks: list[str] | None = None, design_revision: str = "A") -> dict:
    src, dst = Path(source), Path(dest)
    if dst.exists():
        shutil.rmtree(dst)
    dst.mkdir(parents=True)
    files = {}
    for p in sorted(src.rglob("*")):
        if p.is_file():
            rel = p.relative_to(src)
            target = dst / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(p, target)
            os.chmod(target, stat.S_IRUSR | stat.S_IRGRP | stat.S_IROTH)
            files[str(rel)] = sha256_file(target)
    rel_files = sorted(files)
    artifact_path = next((x for x in rel_files if Path(x).name == "contract.json"), rel_files[0] if rel_files else None)
    rule_path = next((x for x in rel_files if Path(x).name.startswith("verifier")), next((x for x in rel_files if Path(x).name == "rules.json"), None))
    manifest = {
        "format": "pcb-v5-snapshot-1",
        "isolation_level": "process_readonly_dir",
        "note": "read-only files + separate verification process; not a claimed kernel/container sandbox",
        "design_revision": design_revision,
        "files": files,
        "required_checks": required_checks or [],
        "artifact_path": artifact_path,
        "artifact_digest": files.get(artifact_path) if artifact_path else None,
        "rule_path": rule_path,
        "rule_digest": files.get(rule_path) if rule_path else None,
    }
    (dst / "snapshot_manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    os.chmod(dst / "snapshot_manifest.json", stat.S_IRUSR | stat.S_IRGRP | stat.S_IROTH)
    return manifest


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--source", required=True)
    ap.add_argument("--dest", required=True)
    ap.add_argument("--required-checks", default="")
    args = ap.parse_args(argv)
    checks = [x for x in args.required_checks.split(",") if x]
    m = make_snapshot(args.source, args.dest, checks)
    print(json.dumps({"status": "PASS", "files": len(m["files"]), "required_checks": checks}, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
