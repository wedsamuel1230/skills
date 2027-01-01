"""Dependency-based evidence invalidation engine (V5-04)."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def load_graph(path: str | Path = "docs/pcb-numbers.json") -> dict:
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    return data["workflow_v5"]["invalidation_graph"]


def invalidate_check_ids(changed_class: str, records: list[dict], graph: dict | None = None) -> dict:
    if graph is None:
        graph = load_graph()
    if changed_class not in graph:
        return {"changed": changed_class, "invalidated_categories": [], "invalidated_check_ids": [], "error": "unknown change class"}
    cats = set(graph[changed_class])
    invalidated: list[str] = []
    for rec in records:
        scope = set(rec.get("scope", []) or rec.get("categories", []) or [])
        if not scope:
            # A record without declared scope cannot be shown to be reusable.
            invalidated.append(rec.get("check_id", "<unknown>"))
            continue
        if "every_dependent_verification_result" in cats or scope & cats:
            invalidated.append(rec.get("check_id", "<unknown>"))
    return {
        "changed": changed_class,
        "invalidated_categories": sorted(cats),
        "invalidated_check_ids": sorted(set(invalidated)),
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--changed", required=True, help="change class, optionally class:detail")
    ap.add_argument("--evidence", required=True, help="directory of evidence JSON records")
    ap.add_argument("--rules", default="docs/pcb-numbers.json")
    args = ap.parse_args(argv)
    changed = args.changed.split(":", 1)[0]
    records = []
    for p in sorted(Path(args.evidence).glob("*.json")):
        try:
            obj = json.loads(p.read_text(encoding="utf-8"))
        except Exception:
            continue
        if isinstance(obj, dict) and "check_id" in obj:
            records.append(obj)
    result = invalidate_check_ids(changed, records, load_graph(args.rules))
    print(json.dumps(result, indent=2))
    return 0 if "error" not in result else 1


if __name__ == "__main__":
    sys.exit(main())
