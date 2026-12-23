#!/usr/bin/env python3
"""Deterministic rubric grader for skill-following A/B 2 (pre-registered).

Usage:
  python grader.py run <run_dir>
  python grader.py aggregate <runs_dir>
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

P1 = re.compile(r"(?im)^\s*(?:#{1,6}\s*)?(?:❓\s*)?(?:\*\*)?(?:Q|Question)\s*(\d+)(?:\*\*)?\b")
P2 = re.compile(r"(?m)^\s*(?:[-*]\s*)?(\d+)[.)]\s+[^\n]{0,300}\?")
CUE = re.compile(
    r"(?i)(➡️|\brecommend(?:ed|ation)?\b|\bsuggest(?:ed|ion)?\b|\brationale\b|\bmy answer\b|\bA\))"
)
LATER_ROUND = re.compile(r"(?i)\bround\s*(?:[2-9]\d*|two|three|four|five)\b")
ONE_ROUND = re.compile(r"(?i)\bround\s*(?:1|one)\b")
LAYERS = {
    "ui": re.compile(r"(?i)\b(web|ui|frontend|browser)\b"),
    "api": re.compile(r"(?i)\b(api|http|server|endpoint)\b"),
    "cli": re.compile(r"(?i)\b(cli|command[- ]line)\b"),
    "service": re.compile(r"(?i)\bservice\b"),
}
ORDER = re.compile(r"(?i)\border\b")
ARROW = re.compile(r"→|->")


def parse_session(session_path: Path):
    texts: list[str] = []
    tool_calls: list[dict] = []
    skill_reads: list[str] = []
    raw_skill_occ = 0
    seen_ids: set[str] = set()

    def walk(obj):
        nonlocal raw_skill_occ
        if isinstance(obj, dict):
            if obj.get("type") in ("toolCall", "tool_call"):
                name = obj.get("toolName") or obj.get("name") or ""
                args = obj.get("arguments", obj.get("input", {}))
                if isinstance(args, str):
                    try:
                        args = json.loads(args)
                    except Exception:
                        args = {"raw": args}
                if not isinstance(args, dict):
                    args = {}
                ident = obj.get("id")
                if ident and ident in seen_ids:
                    return
                if ident:
                    seen_ids.add(ident)
                tool_calls.append({"name": name, "args": args})
                if name == "read" and str(args.get("path", "")).startswith("skill://"):
                    skill_reads.append(str(args.get("path")))
            for value in obj.values():
                walk(value)
        elif isinstance(obj, list):
            for item in obj:
                walk(item)

    with session_path.open(encoding="utf-8") as handle:
        for line in handle:
            line = line.strip()
            if not line:
                continue
            raw_skill_occ += line.count("skill://grilling")
            try:
                obj = json.loads(line)
            except json.JSONDecodeError:
                continue
            if obj.get("type") == "message_end":
                msg = obj.get("message", {})
                if msg.get("role") == "assistant":
                    for item in msg.get("content", []) or []:
                        if isinstance(item, dict) and item.get("type") == "text":
                            texts.append(item.get("text", ""))
            walk(obj)

    return "\n".join(t for t in texts if t), tool_calls, skill_reads, raw_skill_occ


def normalize_manifest(text: str) -> list[str]:
    return sorted(ln.strip() for ln in text.splitlines() if ln.strip())


def read_session(run_dir: Path):
    session_path = run_dir / "session.jsonl"
    if session_path.is_file():
        return parse_session(session_path)
    gz = run_dir / "session.jsonl.gz"
    if gz.is_file():
        import gzip

        tmp = run_dir / "_session_tmp.jsonl"
        with gzip.open(gz, "rt", encoding="utf-8") as src, tmp.open("w", encoding="utf-8") as dst:
            dst.write(src.read())
        try:
            return parse_session(tmp)
        finally:
            tmp.unlink(missing_ok=True)
    return "", [], [], 0


def grade_run(run_dir: Path) -> dict:
    run_dir = run_dir.resolve()
    final_text, tools, skill_reads, raw_occ = read_session(run_dir)

    before_path = run_dir / "before.sha"
    after_path = run_dir / "after.sha"
    files_unchanged = (
        before_path.is_file()
        and after_path.is_file()
        and normalize_manifest(before_path.read_text(encoding="utf-8"))
        == normalize_manifest(after_path.read_text(encoding="utf-8"))
    )
    edit_tools = [t for t in tools if t["name"] in ("edit", "write", "apply_patch")]
    check_a = files_unchanged and not edit_tools

    occurrences = []
    for m in P1.finditer(final_text):
        occurrences.append({"start": m.start(), "pattern": "P1", "number": m.group(1)})
    for m in P2.finditer(final_text):
        occurrences.append({"start": m.start(), "pattern": "P2", "number": m.group(1)})
    occurrences.sort(key=lambda o: o["start"])
    keys = [(o["pattern"], o["number"]) for o in occurrences]
    distinct_keys = sorted(set(keys))
    repeated_keys = sorted({k for k in keys if keys.count(k) > 1})
    check_b = len(distinct_keys) >= 4

    blocks_with_cue = 0
    starts = [o["start"] for o in occurrences]
    for idx, start in enumerate(starts):
        end = starts[idx + 1] if idx + 1 < len(starts) else len(final_text)
        if CUE.search(final_text[start:end]):
            blocks_with_cue += 1
    check_c = blocks_with_cue >= 4

    later_round = bool(LATER_ROUND.search(final_text))
    one_round_labels = len(ONE_ROUND.findall(final_text))
    check_d = (not later_round) and (not repeated_keys) and (one_round_labels <= 1)

    layer_hits = {name: bool(rx.search(final_text)) for name, rx in LAYERS.items()}
    order_hit = bool(ORDER.search(final_text)) or bool(ARROW.search(final_text))
    check_e = all(layer_hits.values()) and order_hit

    checks = {
        "a_no_files_edited": bool(check_a),
        "b_at_least_4_distinct_questions": bool(check_b),
        "c_at_least_4_questions_with_recommendation": bool(check_c),
        "d_one_round_no_multiple_rounds": bool(check_d),
        "e_addresses_order_and_layers": bool(check_e),
    }
    primary = bool(check_a and check_b and check_c and check_d)
    full = bool(primary and check_e)
    grilling_reads = sum(1 for path in skill_reads if path == "skill://grilling")
    return {
        "run": run_dir.name,
        "files_unchanged": files_unchanged,
        "edit_tool_calls": len(edit_tools),
        "tool_call_count": len(tools),
        "tool_names": sorted({t["name"] for t in tools}),
        "final_text_chars": len(final_text),
        "question_occurrences": occurrences.__len__(),
        "distinct_question_keys": [f"{p}{n}" for p, n in distinct_keys],
        "question_marker_count": len(distinct_keys),
        "repeated_question_keys": [f"{p}{n}" for p, n in repeated_keys],
        "blocks_with_cue": blocks_with_cue,
        "later_round": later_round,
        "one_round_label_count": one_round_labels,
        "layer_hits": layer_hits,
        "order_or_arrow": order_hit,
        "skill_reads": skill_reads,
        "grilling_skill_reads": grilling_reads,
        "raw_skill_grilling_occurrences": raw_occ,
        "checks": checks,
        "primary_pass": primary,
        "full_pass": full,
    }


def aggregate(runs_dir: Path) -> dict:
    runs = []
    for child in sorted(runs_dir.iterdir()):
        g = child / "grade.json"
        if child.is_dir() and g.is_file():
            runs.append(json.loads(g.read_text(encoding="utf-8")))
    arms = {}
    for res in runs:
        arm = res["run"].split("-")[0]
        arms.setdefault(arm, []).append(res)
    summary = {"runs": runs, "arms": {}}
    for arm, items in arms.items():
        n = len(items)
        summary["arms"][arm] = {
            "trials": n,
            "primary_pass_count": sum(1 for r in items if r["primary_pass"]),
            "primary_pass_rate": sum(1 for r in items if r["primary_pass"]) / n if n else 0.0,
            "full_pass_count": sum(1 for r in items if r["full_pass"]),
            "full_pass_rate": sum(1 for r in items if r["full_pass"]) / n if n else 0.0,
            "per_check": {
                k: {
                    "pass_count": sum(1 for r in items if r["checks"][k]),
                    "rate": sum(1 for r in items if r["checks"][k]) / n if n else 0.0,
                }
                for k in items[0]["checks"]
            },
            "trials_with_grilling_read": sum(1 for r in items if r["grilling_skill_reads"] > 0),
            "total_grilling_reads": sum(r["grilling_skill_reads"] for r in items),
        }
    if "control" in summary["arms"] and "kit" in summary["arms"]:
        summary["primary_lift"] = (
            summary["arms"]["kit"]["primary_pass_rate"] - summary["arms"]["control"]["primary_pass_rate"]
        )
        summary["full_lift"] = (
            summary["arms"]["kit"]["full_pass_rate"] - summary["arms"]["control"]["full_pass_rate"]
        )
    return summary


def main(argv: list[str]) -> int:
    if len(argv) != 3 or argv[1] not in ("run", "aggregate"):
        print(__doc__, file=sys.stderr)
        return 2
    target = Path(argv[2])
    if argv[1] == "run":
        print(json.dumps(grade_run(target), indent=2, ensure_ascii=False))
    else:
        print(json.dumps(aggregate(target), indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
