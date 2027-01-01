"""Deterministic electrical/interface/ERC verifier against a frozen contract (V5-08).

The snapshot is a normalized JSON model (synthetic fixtures now; a live EasyEDA
snapshot adapter is BLOCKED until Gate 0 is qualified). This module never claims
a live-board result.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from freeze_contract import verify_frozen


def _pair(value) -> tuple:
    if isinstance(value, dict):
        return (value.get("from"), value.get("to"))
    if isinstance(value, (list, tuple)) and len(value) >= 2:
        return (value[0], value[1])
    return (None, None)


def _effective_r(rlist: list[float]) -> float | None:
    vals = [r for r in rlist if isinstance(r, (int, float)) and r > 0]
    if not vals:
        return None
    return 1.0 / sum(1.0 / r for r in vals)


def _check_assertion(a: dict, snapshot: dict) -> tuple[str, str]:
    atype = a.get("type")
    comps = snapshot.get("components", {}) or {}
    elec = snapshot.get("electrical", {}) or {}
    if atype == "terminal_net":
        comp = comps.get(a.get("ref"))
        if comp is None:
            return "FAIL", f"component {a.get('ref')} missing"
        actual = (comp.get("terminals") or {}).get(str(a.get("terminal")))
        return ("PASS", f"{a['ref']}.{a['terminal']}={actual}") if actual == a.get("net") else ("FAIL", f"expected {a['ref']}.{a['terminal']}={a['net']}, got {actual}")
    if atype == "pin_net":
        comp = comps.get(a.get("ref"))
        if comp is None:
            return "FAIL", f"component {a.get('ref')} missing"
        actual = (comp.get("pins") or {}).get(str(a.get("pin")))
        return ("PASS", f"{a['ref']}.{a['pin']}={actual}") if actual == a.get("net") else ("FAIL", f"expected {a['ref']}.{a['pin']}={a['net']}, got {actual}")
    if atype == "exact_mpn":
        comp = comps.get(a.get("ref"))
        if comp is None:
            return "FAIL", f"component {a.get('ref')} missing"
        ok = comp.get("mpn") == a.get("mpn") and comp.get("package") == a.get("package")
        return ("PASS", f"{a['ref']} exact identity") if ok else ("FAIL", f"expected {a.get('mpn')}/{a.get('package')}, got {comp.get('mpn')}/{comp.get('package')}")
    if atype == "distinct_nets":
        nets = snapshot.get("nets", {}) or {}
        sets = {}
        for n in a.get("nets", []):
            if n not in nets:
                return "FAIL", f"net {n} missing"
            sets[n] = set(nets[n])
        names = list(sets)
        for i, n1 in enumerate(names):
            for n2 in names[i + 1:]:
                if sets[n1] & sets[n2]:
                    return "FAIL", f"nets {n1} and {n2} share nodes: {sorted(sets[n1] & sets[n2])}"
        return "PASS", "nets are distinct"
    if atype in ("required_connection", "forbidden_connection"):
        conns = {_pair(c) for c in (snapshot.get("connections", []) or [])}
        pair = (a.get("from"), a.get("to"))
        if atype == "required_connection":
            return ("PASS", f"required {pair} present") if pair in conns else ("FAIL", f"required connection missing: {pair}")
        return ("FAIL", f"forbidden connection present: {pair}") if pair in conns else ("PASS", f"forbidden {pair} absent")
    if atype == "strap":
        net = a.get("net")
        pulls = (elec.get("pulls", {}) or {}).get(net, [])
        rails = elec.get("rails", {}) or {}
        if not pulls:
            return "FAIL", f"strap {net} has no bias network"
        ups, downs = [], []
        up_voltages = []
        for p in pulls:
            direction = p.get("direction")
            r = p.get("resistance_ohm")
            if direction == "up":
                ups.append(r)
                up_voltages.append(rails.get(p.get("rail"), 0.0))
            elif direction == "down":
                downs.append(r)
        rup, rdown = _effective_r(ups), _effective_r(downs)
        if rup is None:
            v = 0.0
        elif rdown is None:
            v = min(up_voltages) if up_voltages else 0.0
        else:
            v = (min(up_voltages) if up_voltages else 0.0) * rdown / (rup + rdown)
        expected = a.get("expected")
        ok = (v >= float(a["min_v"])) if expected == "high" else (v <= float(a["max_v"]))
        return ("PASS", f"{net} strap voltage={v:.3f} V") if ok else ("FAIL", f"{net} strap voltage={v:.3f} V violates {expected} {a['min_v']}..{a['max_v']} V")
    if atype == "usb_endpoint":
        data = (elec.get("usb", {}) or {}).get(a.get("connector"), {})
        expected = a.get("expected", {}) or {}
        diffs = {k: (expected[k], data.get(k)) for k in expected if data.get(k) != expected[k]}
        return ("PASS", f"USB {a.get('connector')} endpoint matches") if not diffs else ("FAIL", f"USB endpoint mismatch: {diffs}")
    if atype == "voltage_domain":
        net = a.get("net")
        pull_rails = (elec.get("net_pullup_rails", {}) or {}).get(net)
        if not pull_rails:
            return "FAIL", f"voltage domain source missing for {net}"
        if isinstance(pull_rails, str):
            pull_rails = [pull_rails]
        rails = elec.get("rails", {}) or {}
        bad = [(r, rails.get(r)) for r in pull_rails if rails.get(r) is None or rails.get(r) > float(a["max_v"])]
        return ("PASS", f"{net} pull-up domain within {a['max_v']} V") if not bad else ("FAIL", f"{net} voltage domain violation: {bad} > {a['max_v']} V")
    if atype == "logic_threshold":
        key = a.get("id") or f"{a.get('driver')}->{a.get('receiver')}"
        entries = elec.get("logic", []) or []
        entry = next((e for e in entries if e.get("id") == key or (e.get("driver") == a.get("driver") and e.get("receiver") == a.get("receiver"))), None)
        if entry is None:
            return "FAIL", f"logic entry missing for {a.get('driver')}->{a.get('receiver')}"
        ok = entry.get("voh_min", 0) >= entry.get("vih_min", 1) and entry.get("vol_max", 1) <= entry.get("vil_max", 0)
        return ("PASS", "logic thresholds compatible") if ok else ("FAIL", f"logic threshold violation: {entry}")
    if atype == "backfeed_forbidden":
        for path in (elec.get("backfeed", []) or []):
            if set(_pair(path)) >= {a.get("from"), a.get("to")} or {a.get("from"), a.get("to")} <= set(path):
                return "FAIL", f"forbidden backfeed path present: {path}"
        return "PASS", "no forbidden backfeed path"
    if atype == "interface_keying":
        conns = snapshot.get("connectors", {}) or {}
        vals = [(c, conns.get(c, {})) for c in a.get("connectors", [])]
        if len(vals) < 2:
            return "PASS", "no interchangeable connector risk"
        distinct = len({(v.get("keying") or v.get("type")) for _, v in vals}) == len(vals)
        risk = all(v.get("reverse_insertion_risk_control") for _, v in vals)
        return ("PASS", "connectors keyed or risk-controlled") if distinct or risk else ("FAIL", "identical connectors without keying/reverse-insertion risk control")
    return "FAIL", f"unsupported assertion type: {atype}"


def verify(contract: dict, snapshot: dict, require_frozen: bool = True) -> dict:
    if require_frozen:
        ok, errors = verify_frozen(contract)
        if not ok:
            return {"status": "FAIL", "mechanism": "contract", "errors": errors, "checks": []}
    if not isinstance(snapshot, dict) or not snapshot:
        return {"status": "BLOCKED", "mechanism": "snapshot", "errors": ["snapshot missing"], "checks": []}
    assertions = contract.get("assertions", []) or []
    if not assertions:
        return {"status": "BLOCKED", "mechanism": "coverage", "errors": ["no assertions"], "checks": []}
    checks = []
    for a in assertions:
        st, detail = _check_assertion(a, snapshot)
        checks.append({"check_id": a.get("id"), "type": a.get("type"), "mechanism": a.get("mechanism"), "status": st, "detail": detail})
    # Optional ERC/single-pin coverage fails closed if present in the snapshot.
    for item in (snapshot.get("erc_errors", []) or []):
        checks.append({"check_id": f"erc:{item}", "type": "erc", "mechanism": "erc", "status": "FAIL", "detail": str(item)})
    status = "FAIL" if any(c["status"] == "FAIL" for c in checks) else ("BLOCKED" if any(c["status"] == "BLOCKED" for c in checks) else "PASS")
    return {"status": status, "errors": [], "checks": checks, "coverage": {"expected": len(assertions), "measured": len(checks)}}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--contract", required=True)
    ap.add_argument("--snapshot", required=True)
    args = ap.parse_args(argv)
    contract = json.loads(Path(args.contract).read_text(encoding="utf-8"))
    snapshot = json.loads(Path(args.snapshot).read_text(encoding="utf-8"))
    result = verify(contract, snapshot)
    print(json.dumps(result, indent=2))
    return 0 if result["status"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
