"""Record and validate the user's PCB draft-layout mode decision (v5 asking state)."""
from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

STATES = {"READY", "IN_PROGRESS", "AWAITING_USER", "VERIFYING", "BLOCKED", "DONE"}
DECISION_ID = "pcb_draft_layout_mode"
OPTIONS = {
    "manual_draft_user": "user drafts layout in EasyEDA; AI verifies the saved revision",
    "ai_automatic": "AI drafts/routes via CLI under the same verification gates",
}
REQUIRED = ["decision_id", "option", "board_revision", "source", "timestamp", "artifact_digest"]


def decision_status(record: dict | None, expected_revision: str | None = None) -> dict:
    """Return active asking/gate status; never cheerfully default a mode."""
    if not isinstance(record, dict) or not record:
        return {"status": "AWAITING_USER", "decision_id": DECISION_ID,
                "reason": "decision file missing; ask user before T1"}
    missing = [k for k in REQUIRED if record.get(k) in (None, "")]
    if missing:
        return {"status": "AWAITING_USER", "decision_id": DECISION_ID,
                "reason": "missing required fields: " + ", ".join(missing)}
    if record.get("decision_id") != DECISION_ID:
        return {"status": "AWAITING_USER", "decision_id": DECISION_ID,
                "reason": "wrong decision_id: ask for pcb_draft_layout_mode"}
    option = record.get("option")
    if option not in OPTIONS:
        return {"status": "AWAITING_USER", "decision_id": DECISION_ID,
                "reason": f"invalid option {option!r}; ask user again"}
    if expected_revision and record.get("board_revision") != expected_revision:
        return {"status": "AWAITING_USER", "decision_id": DECISION_ID,
                "reason": "board_revision changed; re-ask user before T1"}
    return {"status": "PASS", "decision_id": DECISION_ID, "option": option,
            "board_revision": record.get("board_revision"), "reason": "user decision recorded"}


def record_decision(path: str | Path, option: str, board_revision: str,
                    artifact_digest: str = "", source: str = "user") -> dict:
    if option not in OPTIONS:
        raise ValueError("option must be one of: " + ", ".join(OPTIONS))
    if not board_revision:
        raise ValueError("board_revision is required")
    rec = {
        "decision_id": DECISION_ID,
        "option": option,
        "board_revision": board_revision,
        "source": source,
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "artifact_digest": artifact_digest or "unrecorded",
    }
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(rec, indent=2) + "\n", encoding="utf-8")
    return rec


def check_file(path: str | Path, expected_revision: str | None = None) -> dict:
    p = Path(path)
    if not p.is_file():
        return decision_status(None, expected_revision)
    try:
        rec = json.loads(p.read_text(encoding="utf-8"))
    except Exception as exc:
        return {"status": "FAIL", "decision_id": DECISION_ID, "reason": f"malformed decision json: {exc}"}
    return decision_status(rec, expected_revision)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)
    rec = sub.add_parser("record")
    rec.add_argument("--file", required=True)
    rec.add_argument("--option", required=True, choices=sorted(OPTIONS))
    rec.add_argument("--board-revision", required=True)
    rec.add_argument("--artifact-digest", default="")
    rec.add_argument("--source", default="user")
    chk = sub.add_parser("check")
    chk.add_argument("--file", required=True)
    chk.add_argument("--board-revision")
    args = ap.parse_args(argv)
    if args.cmd == "record":
        out = record_decision(args.file, args.option, args.board_revision, args.artifact_digest, args.source)
        print(json.dumps(out, indent=2))
        return 0
    res = check_file(args.file, args.board_revision)
    print(json.dumps(res, indent=2))
    return {"PASS": 0, "AWAITING_USER": 3}.get(res["status"], 1)


if __name__ == "__main__":
    sys.exit(main())
