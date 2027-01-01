#!/usr/bin/env python3
"""Print the light Wed Mode bootstrap block.

The block is extracted verbatim from ``references/bootstrap.md`` inside the
wed-mode skill (kit or payload layout). When the ``wed-bootstrap`` markers
are present, only the text between them is used so host hook notes outside
the markers are never printed; a markerless ``bootstrap.md`` is treated as
the light block itself and trimmed. Validation requires both files, the
tokens ``wed-mode``, ``principles``, ``L1``, ``L2`` and ``L3``, and the
1600-character light budget.

Layouts searched (first match wins):
    packs/wed-mode/skills/wed-mode    (kit package)
    .agents/skills/wed-mode           (installed payload)
    skills/wed-mode                   (alternate checkout)
    wed-mode                          (installed skill root)

``bootstrap.md`` may live at ``references/bootstrap.md`` or
``references/principles/bootstrap.md``. The referenced index lives at
``references/principles/index.md``.

Default action prints the block to stdout. ``--check`` validates the files,
the tokens, the index reference and the 1600-character light budget. No file
is written unless ``--write PATH`` is passed explicitly.

Exit codes: 0 ok, 1 missing files, missing index/tokens or block over budget.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from typing import List, Optional, Sequence, Tuple

ROOT = Path(__file__).resolve().parent.parent
# Kept as a module attribute so tests can point it at a temporary tree.
REPO_ROOT = ROOT

LIGHT_BUDGET_CHARS = 1600
START_MARKER = "<!-- wed-bootstrap:start -->"
END_MARKER = "<!-- wed-bootstrap:end -->"

SKILL_ROOT_CANDIDATES: Tuple[Tuple[str, ...], ...] = (
    ("packs", "wed-mode", "skills", "wed-mode"),
    (".agents", "skills", "wed-mode"),
    ("skills", "wed-mode"),
    ("wed-mode",),
)

BOOTSTRAP_RELATIVE_CANDIDATES: Tuple[Tuple[str, ...], ...] = (
    ("references", "bootstrap.md"),
    ("references", "principles", "bootstrap.md"),
)
INDEX_RELATIVE = ("references", "principles", "index.md")
INDEX_REF_RE = re.compile(r"`?([A-Za-z0-9_./-]*index\.md)`?")
REQUIRED_TOKENS = (
    ("wed-mode", True),
    ("principles", True),
    ("L1", False),
    ("L2", False),
    ("L3", False),
)


class BootstrapError(Exception):
    """Raised when bootstrap files or the block are invalid."""


def find_skill_root(repo_root: Optional[Path] = None) -> Path:
    root = Path(repo_root) if repo_root is not None else REPO_ROOT
    for parts in SKILL_ROOT_CANDIDATES:
        candidate = root.joinpath(*parts)
        if candidate.is_dir():
            return candidate
    expected = " or ".join("/".join(parts) for parts in SKILL_ROOT_CANDIDATES[:2])
    raise BootstrapError(f"wed-mode skill root not found under {root} (tried {expected})")


def _read_text(path: Path, label: str) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except OSError as error:
        raise BootstrapError(f"cannot read {label} at {path}: {error}") from error


def find_bootstrap_file(skill_root: Path) -> Path:
    for parts in BOOTSTRAP_RELATIVE_CANDIDATES:
        candidate = skill_root.joinpath(*parts)
        if candidate.is_file():
            return candidate
    expected = " or ".join("/".join(parts) for parts in BOOTSTRAP_RELATIVE_CANDIDATES)
    raise BootstrapError(f"bootstrap.md not found in {skill_root} (tried {expected})")


def find_index_file(skill_root: Path) -> Path:
    candidate = skill_root.joinpath(*INDEX_RELATIVE)
    if not candidate.is_file():
        raise BootstrapError(f"principles index not found: {candidate}")
    return candidate


def extract_block(bootstrap_text: str, source: str = "bootstrap.md") -> str:
    start = bootstrap_text.find(START_MARKER)
    end = bootstrap_text.find(END_MARKER)
    if (start == -1) != (end == -1):
        raise BootstrapError(
            f"{source}: incomplete bootstrap markers (need both {START_MARKER} and {END_MARKER})"
        )
    if start == -1:
        block = bootstrap_text.strip()
    else:
        if end <= start:
            raise BootstrapError(
                f"{source}: bootstrap end marker appears before start marker"
            )
        block = bootstrap_text[start + len(START_MARKER) : end].strip()
    if not block:
        raise BootstrapError(f"{source}: bootstrap block is empty")
    return block


def _check_required_tokens(block: str, source: str = "bootstrap.md") -> None:
    for token, case_insensitive in REQUIRED_TOKENS:
        if case_insensitive:
            present = token.lower() in block.lower()
        else:
            present = re.search(r"(?<![A-Za-z0-9])" + re.escape(token) + r"(?![A-Za-z0-9])", block) is not None
        if not present:
            raise BootstrapError(f"{source}: bootstrap block is missing required token {token!r}")


def _check_index_reference(block: str, skill_root: Path, index_path: Path) -> None:
    references = INDEX_REF_RE.findall(block)
    if not references:
        if not index_path.is_file():
            raise BootstrapError(f"principles index not found: {index_path}")
        return
    for reference in references:
        normalized = reference.replace("\\", "/").lstrip("./")
        candidates: List[Path] = []
        if normalized.startswith("references/") or normalized.startswith("packs/"):
            candidates.append(skill_root / normalized)
        candidates.append(skill_root / "references" / "principles" / normalized)
        candidates.append(skill_root / "references" / normalized)
        candidates.append(skill_root / normalized)
        candidates.append(index_path.parent / normalized)
        if not any(candidate.is_file() for candidate in candidates):
            raise BootstrapError(
                f"bootstrap block references missing index {reference!r} "
                f"(skill root {skill_root})"
            )


def build_bootstrap(
    skill_root: Optional[Path] = None, repo_root: Optional[Path] = None
) -> Tuple[str, Path, Path]:
    """Return (block, bootstrap_path, index_path) or raise BootstrapError."""
    root = skill_root if skill_root is not None else find_skill_root(repo_root)
    root = Path(root)
    if not root.is_dir():
        raise BootstrapError(f"wed-mode skill root not found: {root}")
    index_path = find_index_file(root)
    bootstrap_path = find_bootstrap_file(root)
    bootstrap_text = _read_text(bootstrap_path, "bootstrap.md")
    block = extract_block(bootstrap_text, str(bootstrap_path))
    _check_required_tokens(block, str(bootstrap_path))
    _check_index_reference(block, root, index_path)
    length = len(block)
    if length > LIGHT_BUDGET_CHARS:
        raise BootstrapError(
            f"bootstrap block is {length} chars, over the {LIGHT_BUDGET_CHARS}-char light budget"
        )
    return block, bootstrap_path, index_path


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Print or check the light Wed Mode bootstrap block."
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="validate bootstrap files, index reference and <=1600 char budget",
    )
    parser.add_argument(
        "--write",
        nargs="?",
        const="",
        default=None,
        metavar="PATH",
        help="write the block to PATH instead of stdout (no writes by default)",
    )
    parser.add_argument(
        "--root",
        default=None,
        metavar="DIR",
        help="wed-mode skill root override (auto-detects kit/payload layout)",
    )
    parser.add_argument(
        "--repo-root",
        default=None,
        metavar="DIR",
        help="repository root used for kit/payload layout lookup",
    )
    args = parser.parse_args(argv)

    if args.check and args.write is not None:
        parser.error("--check cannot be combined with --write")

    try:
        skill_root = Path(args.root) if args.root is not None else None
        repo_root = Path(args.repo_root) if args.repo_root is not None else None
        block, bootstrap_path, index_path = build_bootstrap(
            skill_root=skill_root, repo_root=repo_root
        )
    except BootstrapError as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 1

    if args.check:
        print(
            f"OK: wed bootstrap block {len(block)} chars (<= {LIGHT_BUDGET_CHARS}), "
            f"index {index_path.name} present, source {bootstrap_path}"
        )
        return 0

    if args.write is not None:
        if not args.write:
            parser.error("--write requires a PATH")
        target = Path(args.write)
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(block + "\n", encoding="utf-8")
        except OSError as error:
            print(f"ERROR: cannot write {target}: {error}", file=sys.stderr)
            return 1
        print(f"Wrote {target} ({len(block)} chars)")
        return 0

    print(block)
    return 0


if __name__ == "__main__":
    sys.exit(main())
