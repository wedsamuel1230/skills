"""Helpers for package fixture checks in tests and defect suite."""
from __future__ import annotations

import hashlib
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
GOOD = ROOT / "evals" / "pcb_v5" / "fixtures" / "packages" / "good"
GOOD_MANIFEST = ROOT / "evals" / "pcb_v5" / "fixtures" / "packages" / "good.manifest.json"


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


def make_temp_package(tmp: str) -> tuple[Path, Path, dict]:
    base = Path(tmp)
    pkg = base / "pkg"
    shutil.copytree(GOOD, pkg)
    manifest = json.loads(GOOD_MANIFEST.read_text(encoding="utf-8"))
    mpath = base / "manifest.json"
    mpath.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    return pkg, mpath, manifest


def save_manifest(mpath: Path, manifest: dict) -> None:
    mpath.write_text(json.dumps(manifest, indent=2), encoding="utf-8")


def refresh_hash(manifest: dict, pkg: Path, name: str) -> None:
    manifest["files"][name] = sha256_file(pkg / name)
