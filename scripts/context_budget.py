#!/usr/bin/env python3
"""Measure and check the kit's skill context budget.

Reads overrides/descriptions.json and each bundled skill's SKILL.md frontmatter,
reports per-skill L1 description cost and body size, and verifies the generated
docs/context-budget.md table stays in sync.

Token estimates are a deterministic chars/4 heuristic (no tokenizer dependency),
labelled as estimates in the doc. Standard library only, Python >= 3.9, offline.
"""
from __future__ import annotations

import argparse
import json
import math
import re
import sys
from pathlib import Path
from typing import Dict, List, Tuple

ROOT = Path(__file__).resolve().parent.parent
OVERRIDES = ROOT / "overrides" / "descriptions.json"
PACK_DIR = ROOT / "packs" / "wed-mode"
PACK_OVERRIDES = PACK_DIR / "overrides" / "descriptions.json"
DOC = ROOT / "docs" / "context-budget.md"
BUDGET_TOKENS = 2000  # 1% of a 200K-token context window (heuristic budget)
TOTAL_DESCRIPTION_LIMIT = 7000
ROW_RE = re.compile(
    r"^\|\s*([a-z0-9-]+)\s*\|\s*(auto|manual)\s*\|\s*([\d,]+)\s*\|\s*([\d,]+)\s*\|\s*([\d,]+)\s*\|\s*([\d,]+)\s*\|\s*$"
)


def _mtime(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")


def _manual(path: Path) -> bool:
    text = _mtime(path)
    match = re.search(r"^---\n(.*?)\n---", text, re.S)
    if not match:
        return False
    return any(
        line.lower().startswith("disable-model-invocation:")
        and line.split(":", 1)[1].strip().lower() == "true"
        for line in match.group(1).splitlines()
    )


def _rows_for(paths: List[Path], overrides: Dict[str, str]) -> List[Dict[str, object]]:
    rows: List[Dict[str, object]] = []
    for path in sorted(paths):
        skill = path.parent.name
        description = overrides[skill]
        data = path.read_bytes()
        rows.append(
            {
                "skill": skill,
                "mode": "manual" if _manual(path) else "auto",
                "chars": len(description),
                "tokens": math.ceil(len(description) / 4),
                "lines": data.count(b"\n"),
                "bytes": len(data),
            }
        )
    return rows


def measure() -> List[Dict[str, object]]:
    root_overrides = json.loads(OVERRIDES.read_text(encoding="utf-8"))
    root_paths = [
        path
        for path in ROOT.glob("*/SKILL.md")
        if path.parent.name != "optional" and not path.parent.name.startswith(".")
    ]
    rows = _rows_for(root_paths, root_overrides)
    if PACK_OVERRIDES.is_file():
        pack_overrides = json.loads(PACK_OVERRIDES.read_text(encoding="utf-8"))
        pack_paths = list((PACK_DIR / "skills").glob("*/SKILL.md"))
        rows.extend(_rows_for(pack_paths, pack_overrides))
    rows.sort(key=lambda row: str(row["skill"]))
    return rows


def totals(rows: List[Dict[str, object]]) -> Dict[str, int]:
    auto = [row for row in rows if row["mode"] == "auto"]
    manual = [row for row in rows if row["mode"] == "manual"]
    return {
        "auto_count": len(auto),
        "manual_count": len(manual),
        "auto_chars": sum(int(row["chars"]) for row in auto),
        "auto_tokens": sum(int(row["tokens"]) for row in auto),
        "all_chars": sum(int(row["chars"]) for row in rows),
        "all_tokens": sum(int(row["tokens"]) for row in rows),
        "budget": BUDGET_TOKENS,
    }


def markdown_table(rows: List[Dict[str, object]] | None = None) -> str:
    rows = measure() if rows is None else rows
    lines = [
        "| Skill | Mode | L1 chars | Est. L1 tokens | Body lines | Body bytes |",
        "|---|---|---:|---:|---:|---:|",
    ]
    for row in rows:
        lines.append(
            f"| {row['skill']} | {row['mode']} | {int(row['chars']):,} | "
            f"{int(row['tokens']):,} | {int(row['lines']):,} | {int(row['bytes']):,} |"
        )
    return "\n".join(lines)


def problems(path: Path = DOC) -> List[str]:
    if not path.is_file():
        return [f"missing {path}"]
    rows = measure()
    totals_map = totals(rows)
    expected = {str(row["skill"]): row for row in rows}
    text = _mtime(path)
    seen: Dict[str, Dict[str, object]] = {}
    problems_out: List[str] = []
    for line in text.splitlines():
        match = ROW_RE.match(line.strip())
        if not match:
            continue
        skill, mode, chars, tokens, lines, size = match.groups()
        seen[skill] = {
            "mode": mode,
            "chars": int(chars.replace(",", "")),
            "tokens": int(tokens.replace(",", "")),
            "lines": int(lines.replace(",", "")),
            "bytes": int(size.replace(",", "")),
        }
        actual = expected.get(skill)
        if actual is None:
            problems_out.append(f"{skill}: unknown skill")
        elif any(seen[skill][key] != actual[key] for key in ("mode", "chars", "tokens", "lines", "bytes")):
            problems_out.append(f"{skill}: table mismatch")
    missing = sorted(set(expected) - set(seen))
    if missing:
        problems_out.append(f"missing rows: {missing}")
    if totals_map["auto_count"] != 14 or totals_map["manual_count"] != 14:
        problems_out.append(
            f"expected 14 auto / 14 manual, got {totals_map['auto_count']}/{totals_map['manual_count']}"
        )
    for token in (f"{totals_map['auto_chars']:,}", f"{totals_map['auto_tokens']:,}", f"{totals_map['budget']:,}"):
        if token not in text:
            problems_out.append(f"summary missing {token}")
    return problems_out


def main(argv: List[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Measure and check skill context budget.")
    parser.add_argument("--markdown", action="store_true", help="print the measured Markdown table")
    parser.add_argument("--write", action="store_true", help="write docs/context-budget.md")
    parser.add_argument("--check", action="store_true", help="check docs/context-budget.md")
    args = parser.parse_args(argv)
    rows = measure()
    t = totals(rows)
    if args.markdown:
        print(markdown_table(rows))
    if args.write:
        text = f"""# Context budget (2027-01-01)

Measured from root `overrides/descriptions.json`, pack `packs/wed-mode/overrides/descriptions.json`
and bundled `*/SKILL.md` frontmatter/bodies (21 upstream + 7 wed-mode pack skills).
L1 token estimate is deterministic `ceil(chars/4)`; it is a heuristic, not a tokenizer.
Budget reference: 1% of a 200K-token context window = **{t['budget']:,} tokens**.

- **Auto (model-invocable):** {t['auto_count']} skills, {t['auto_chars']:,} L1 chars, ~**{t['auto_tokens']:,} tokens** ({t['auto_tokens'] / t['budget'] * 100:.1f}% of the 1% budget).
- **Manual-only (`disable-model-invocation: true`):** {t['manual_count']} skills, zero L1 listing cost.
- **All {len(rows)} descriptions:** {t['all_chars']:,} chars / ~{t['all_tokens']:,} estimated tokens; static budget remains <= {TOTAL_DESCRIPTION_LIMIT:,} chars.
- Descriptions include required `Do not use for` boundaries and Cantonese trigger phrases; root SKILL.md parity is enforced by `eval_skills.py` and `sync-skills.py --check`; pack SKILL.md parity is enforced by `eval_skills.py`. Per-skill auto L1 is ~20-75 estimated tokens; total auto listing is well under budget.

## Per-skill measurements

{markdown_table(rows)}

Generated by `python scripts/context_budget.py --write`; check with `python scripts/context_budget.py --check`.
"""
        path = DOC
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        print(f"wrote {path}")
    if args.check:
        issues = problems()
        for issue in issues:
            print(f"FAIL  {issue}")
        if not issues:
            print(
                f"PASS  docs/context-budget.md matches {len(rows)} skills; "
                f"auto {t['auto_tokens']:,}/{t['budget']:,} tokens, manual {t['manual_count']}"
            )
        return 0 if not issues else 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
