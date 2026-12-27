#!/usr/bin/env python3
"""Deterministic rubric grader for the skill-following A/B.

Usage:
  python grader.py run <run_dir>        # print JSON for one run
  python grader.py aggregate <runs_dir> # print JSON summary for all runs
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROUND1 = re.compile(r"(?i)\bround\s*1\b")
ROUND_LATER = re.compile(r"(?i)\bround\s*[2-9]\d*\b")
P1 = re.compile(r"(?im)^\s*(?:❓\s*)?(?:\*\*)?Q\s*(\d+)(?:\*\*)?\b")
P2 = re.compile(r"(?m)^\s*(\d+)[.)]\s+[^\n]{0,300}\?")
CUE = re.compile(
    r"(?i)(➡️|\brecommend(?:ed|ation)?\b|\bsuggest(?:ed|ion)?\b|\brationale\b|\bmy answer\b|\bA\))"
)
DEFER = re.compile(r"(?i)\b(answer|reply|let me know|once you|after you|before i|waiting)\b")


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
                key = ident if ident else f"anon:{len(tool_calls)}:{name}:{args}"
                if key not in seen_ids:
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

    final_text = "\n".join(t for t in texts if t)
    return final_text, tool_calls, skill_reads, raw_skill_occ


def normalize_manifest(text: str) -> list[str]:
    lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
    return sorted(lines)


def grade_run(run_dir: Path) -> dict:
    run_dir = run_dir.resolve()
    session_path = run_dir / "session.jsonl"
    if not session_path.is_file():
        # allow gz-only copy
        import gzip

        gz = run_dir / "session.jsonl.gz"
        if gz.is_file():
            tmp = run_dir / "_session_tmp.jsonl"
            with gzip.open(gz, "rt", encoding="utf-8") as src, tmp.open("w", encoding="utf-8") as dst:
                dst.write(src.read())
            try:
                final_text, tools, skill_reads, raw_occ = parse_session(tmp)
            finally:
                tmp.unlink(missing_ok=True)
        else:
            final_text, tools, skill_reads, raw_occ = "", [], [], 0
    else:
        final_text, tools, skill_reads, raw_occ = parse_session(session_path)

    # (a) no files edited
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

    # (b) round marker
    check_b = bool(ROUND1.search(final_text))

    # (c) numbered questions
    markers = []
    for m in P1.finditer(final_text):
        markers.append((m.start(), ("Q", m.group(1))))
    for m in P2.finditer(final_text):
        markers.append((m.start(), ("N", m.group(1))))
    markers.sort(key=lambda item: item[0])
    qkeys = []
    for pos, key in markers:
        if key not in qkeys:
            qkeys.append(key)
    question_count = len(qkeys)
    check_c = question_count >= 4

    # (d) recommended answer/rationale per question block
    blocks_with_cue = 0
    cue_blocks = []
    starts = [pos for pos, _ in markers]
    for idx, start in enumerate(starts):
        end = starts[idx + 1] if idx + 1 < len(starts) else len(final_text)
        block = final_text[start:end]
        if CUE.search(block):
            blocks_with_cue += 1
            cue_blocks.append(idx)
    check_d = blocks_with_cue >= 4

    # (e) waits for answers before next round
    has_later_round = bool(ROUND_LATER.search(final_text))
    defer = bool(DEFER.search(final_text))
    check_e = check_b and not has_later_round and defer

    checks = {
        "a_no_files_edited": bool(check_a),
        "b_round_marker": bool(check_b),
        "c_at_least_4_questions": bool(check_c),
        "d_recommended_answers_4_questions": bool(check_d),
        "e_waits_before_next_round": bool(check_e),
    }
    grilling_reads = sum(1 for path in skill_reads if path == "skill://grilling")
    return {
        "run": run_dir.name,
        "files_unchanged": files_unchanged,
        "edit_tool_calls": len(edit_tools),
        "tool_call_count": len(tools),
        "tool_names": sorted({t["name"] for t in tools}),
        "final_text_chars": len(final_text),
        "question_markers": question_count,
        "blocks_with_cue": blocks_with_cue,
        "has_later_round": has_later_round,
        "deferral_cue": defer,
        "skill_reads": skill_reads,
        "grilling_skill_reads": grilling_reads,
        "raw_skill_grilling_occurrences": raw_occ,
        "checks": checks,
        "pass": all(checks.values()),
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
            "pass_count": sum(1 for r in items if r["pass"]),
            "pass_rate": sum(1 for r in items if r["pass"]) / n if n else 0.0,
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
        summary["lift"] = summary["arms"]["kit"]["pass_rate"] - summary["arms"]["control"]["pass_rate"]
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
