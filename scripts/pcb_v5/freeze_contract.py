"""Freeze an independently authored electrical contract (V5-07)."""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

from profiles import ProfileError, resolve_profiles

ASSERTION_REQUIRED = {
    "terminal_net": ["ref", "terminal", "net", "mechanism"],
    "pin_net": ["ref", "pin", "net", "mechanism"],
    "exact_mpn": ["ref", "mpn", "package", "mechanism"],
    "distinct_nets": ["nets", "mechanism"],
    "required_connection": ["from", "to", "mechanism"],
    "forbidden_connection": ["from", "to", "mechanism"],
    "strap": ["net", "expected", "min_v", "max_v", "mechanism"],
    "usb_endpoint": ["connector", "expected", "mechanism"],
    "voltage_domain": ["net", "max_v", "mechanism"],
    "logic_threshold": ["driver", "receiver", "mechanism"],
    "backfeed_forbidden": ["from", "to", "mechanism"],
    "interface_keying": ["connectors", "mechanism"],
}


def canonical_digest(contract: dict) -> str:
    body = {k: v for k, v in contract.items() if k != "contract_digest"}
    blob = json.dumps(body, sort_keys=True, separators=(",", ":")).encode()
    return hashlib.sha256(blob).hexdigest()


def validate_contract(contract: dict) -> list[str]:
    errors: list[str] = []
    for key in ("board", "revision", "sources", "rails", "assertions", "profiles"):
        if key not in contract or contract.get(key) in ("", None, []):
            errors.append(f"missing contract field: {key}")
    if not isinstance(contract.get("sources"), list) or not contract.get("sources"):
        errors.append("contract requires at least one source reference")
    # profiles
    if contract.get("profiles"):
        try:
            resolve_profiles(contract["profiles"])
        except ProfileError as exc:
            errors.append(f"profile error: {exc}")
    # rails: mandatory continuous/peak current fields
    for i, rail in enumerate(contract.get("rails", []) or []):
        for field in ("name", "voltage_min", "voltage_max", "continuous_current_a", "peak_current_a"):
            if field not in rail or rail.get(field) in ("", None):
                errors.append(f"rail[{i}] missing {field}")
            elif field.endswith("_a") and not isinstance(rail[field], (int, float)):
                errors.append(f"rail[{i}] {field} must be numeric")
    # assertions
    assertions = contract.get("assertions", []) or []
    if not isinstance(assertions, list) or not assertions:
        errors.append("contract requires non-empty assertions")
    seen = set()
    required_pairs = set()
    forbidden_pairs = set()
    for i, a in enumerate(assertions or []):
        if not isinstance(a, dict):
            errors.append(f"assertion[{i}] not an object")
            continue
        aid = a.get("id")
        if not aid:
            errors.append(f"assertion[{i}] missing id")
        elif aid in seen:
            errors.append(f"duplicate assertion id: {aid}")
        seen.add(aid)
        atype = a.get("type")
        if atype not in ASSERTION_REQUIRED:
            errors.append(f"assertion {aid}: unknown type {atype!r}")
            continue
        for field in ASSERTION_REQUIRED[atype]:
            if field not in a or a.get(field) in ("", None):
                errors.append(f"assertion {aid}: missing {field}")
        if atype == "required_connection":
            required_pairs.add((a.get("from"), a.get("to")))
        if atype == "forbidden_connection":
            forbidden_pairs.add((a.get("from"), a.get("to")))
        if atype in ("strap", "voltage_domain") and a.get("max_v") is not None and not isinstance(a.get("max_v"), (int, float)):
            errors.append(f"assertion {aid}: numeric limit required")
    if required_pairs & forbidden_pairs:
        errors.append(f"contradictory required/forbidden connection: {sorted(required_pairs & forbidden_pairs)}")
    return errors


def freeze_contract(contract: dict) -> dict:
    errors = validate_contract(contract)
    if errors:
        raise ValueError("; ".join(errors))
    frozen = json.loads(json.dumps(contract))
    frozen["contract_digest"] = canonical_digest(contract)
    return frozen


def verify_frozen(contract: dict) -> tuple[bool, list[str]]:
    errors = validate_contract(contract)
    if not contract.get("contract_digest"):
        errors.append("contract is not frozen (missing contract_digest)")
    elif contract.get("contract_digest") != canonical_digest(contract):
        errors.append("contract_digest mismatch (contract modified after freeze)")
    return (not errors), errors


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--contract", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args(argv)
    contract = json.loads(Path(args.contract).read_text(encoding="utf-8"))
    try:
        frozen = freeze_contract(contract)
    except ValueError as exc:
        print(json.dumps({"status": "FAIL", "errors": str(exc).split("; ")}, indent=2))
        return 1
    Path(args.out).write_text(json.dumps(frozen, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": "PASS", "contract_digest": frozen["contract_digest"]}, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
