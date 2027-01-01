"""Additive board profile selection (V5-02)."""
from __future__ import annotations

import json
from pathlib import Path


class ProfileError(ValueError):
    pass


def load_v5_rules(path: str | Path = "docs/pcb-numbers.json") -> dict:
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    return data["workflow_v5"]


def resolve_profiles(selected: list[str] | str, rules: dict | None = None) -> dict:
    """Return the additive required check IDs for a non-empty profile selection.

    Unknown profiles and empty selections are hard failures; the five-zone
    template cannot be selected as a profile.
    """
    if rules is None:
        rules = load_v5_rules()
    profiles = rules["profiles"]
    if isinstance(selected, str):
        selected = [selected]
    if not selected:
        raise ProfileError("empty profile selection")
    base = profiles["base"]
    mandatory = profiles["mandatory_check_ids"]
    selected = [p for p in selected if p]
    unknown = [p for p in selected if p not in base]
    if unknown:
        raise ProfileError(f"unknown profile(s): {', '.join(unknown)}")
    if len(set(selected)) != len(selected):
        raise ProfileError("duplicate profile selection")
    checks = sorted({check for p in selected for check in mandatory[p]})
    if not checks:
        raise ProfileError("profile selection produced no required checks")
    return {
        "profiles": selected,
        "additive": True,
        "check_ids": checks,
    }
