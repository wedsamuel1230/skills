"""Shared paths and fixture helpers for pcb_v5 offline tests."""
from __future__ import annotations

import copy
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCRIPTS = ROOT / "scripts" / "pcb_v5"
FIX = ROOT / "evals" / "pcb_v5" / "fixtures"
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))
if str(Path(__file__).resolve().parent) not in sys.path:
    sys.path.insert(0, str(Path(__file__).resolve().parent))


def load_json(path: str | Path) -> dict:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def load_fixture(rel: str) -> dict:
    return load_json(FIX / rel)


def deep(obj):
    return copy.deepcopy(obj)


def frozen_contract(rel: str) -> dict:
    import freeze_contract
    return freeze_contract.freeze_contract(load_fixture(rel))
