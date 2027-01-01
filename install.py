#!/usr/bin/env python3
"""Cross-platform, copy-only installer for the skills kit.

Standard library only, Python >= 3.9. Works on Windows, macOS and Linux.
Skills and commands are copied as files; no skill-provided script is executed
and no external package manager is invoked.

Usage:
  python install.py [--target omp|claude|codex|antigravity|project|all]
                    [--dest PATH] [--commands DIR] [--payload DIR]
                    [--dry-run] [--force] [--home PATH]
"""
from __future__ import annotations

import argparse
import datetime
import os
import shutil
import sys
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Tuple

ROOT = Path(__file__).resolve().parent

ROOT_SKILLS: Tuple[str, ...] = (
    "grilling",
    "grill-with-docs",
    "domain-modeling",
    "to-spec",
    "to-tickets",
    "implement",
    "implement-spec",
    "tdd",
    "code-review",
    "retro",
    "handoff",
    "memory-bank-management",
    "setup-matt-pocock-skills",
    "research",
    "triage",
    "codebase-design",
    "writing-for-agents",
    "easyeda-api",
    "easyeda-format",
    "easyeda-agent",
    "pcb-layout-design",
)

PACK_SKILLS: Tuple[str, ...] = (
    "wed-mode",
    "setup-wed-skills",
    "reflect-wed-skills",
    "meditate-wed-skills",
    "diagnosing-wed-skills",
    "explain-wed-skills",
    "jev-decision-gate",
)

SKILLS: Tuple[str, ...] = ROOT_SKILLS + PACK_SKILLS
PACK_DIR = ROOT / "packs" / "wed-mode"
COMMAND_COUNT = 12
TOTAL_SKILL_COUNT = len(SKILLS)

TARGETS: Tuple[str, ...] = ("omp", "claude", "codex", "antigravity", "project")
TARGET_CHOICES: Tuple[str, ...] = TARGETS + ("all",)

PAYLOAD_SCRIPTS: Tuple[str, ...] = (
    "verify_feature.py",
    "verify-feature.sh",
    "find_python.sh",
    "validate_memory_bank.py",
    "eval_skills.py",
    "eval-skills.sh",
    "new_verification_skill.py",
    "eval_jev_shadow.py",
    "eval_regressions.py",
    "wed_config.py",
    "wed_bootstrap.py",
)


def skill_source(name: str) -> Path:
    if name in PACK_SKILLS:
        return PACK_DIR / "skills" / name
    return ROOT / name

# Recorded eval result/report documents stay in the kit repo; the payload ships
# only the runnable cases, outcome data and eval helpers.
PAYLOAD_EVAL_EXCLUDED_PREFIXES: Tuple[str, ...] = ("results-",)


def is_payload_eval_entry(path: Path) -> bool:
    return not path.name.startswith(PAYLOAD_EVAL_EXCLUDED_PREFIXES)


class InstallError(Exception):
    """A fail-closed installer error."""


def home_base(home: Optional[str]) -> Path:
    if home:
        return Path(home).expanduser()
    return Path.home()


def home_dirs(home: Optional[str]) -> List[Path]:
    """Return resolved configured and OS home directories to guard."""
    candidates: List[Path] = []
    try:
        candidates.append(home_base(home))
    except RuntimeError:
        pass
    try:
        candidates.append(Path.home())
    except RuntimeError:
        pass
    for env_name in ("HOME", "USERPROFILE"):
        value = os.environ.get(env_name)
        if value:
            candidates.append(Path(value))

    resolved_homes: List[Path] = []
    for candidate in candidates:
        try:
            resolved = candidate.expanduser().resolve()
        except (OSError, RuntimeError):
            continue
        if resolved not in resolved_homes:
            resolved_homes.append(resolved)
    return resolved_homes


def validate_home_base(home: Optional[str]) -> None:
    """Refuse an explicit --home basis that resolves to a filesystem root."""
    if home is None:
        return
    try:
        expanded = Path(home).expanduser()
        resolved = expanded.resolve()
    except (OSError, RuntimeError) as exc:
        raise InstallError(f"refusing home: cannot resolve --home {home}: {exc}") from exc

    if resolved == Path(resolved.anchor) or len(resolved.parts) <= 1:
        raise InstallError(
            f"refusing home: filesystem root cannot be used as --home: {expanded}; "
            "pass a real home directory or a temporary home subdirectory"
        )


def validate_destination(path: Path, option: str, home: Optional[str]) -> None:
    """Refuse filesystem roots and any configured or OS home directory."""
    try:
        expanded = Path(path).expanduser()
        resolved = expanded.resolve()
    except (OSError, RuntimeError) as exc:
        raise InstallError(
            f"refusing {option}: cannot resolve destination {path}: {exc}"
        ) from exc

    if resolved == Path(resolved.anchor) or len(resolved.parts) <= 1:
        raise InstallError(
            f"refusing {option}: destination is a filesystem root: {expanded}; "
            "choose a subdirectory such as .agents or .agents/skills"
        )
    if resolved in home_dirs(home):
        raise InstallError(
            f"refusing {option}: destination is the home directory itself: {expanded}; "
            "choose a subdirectory such as .agents/skills, or pass --home to isolate "
            "user targets"
        )


def skills_root(
    target: str, dest: Optional[str], cwd: Path, home: Optional[str]
) -> Path:
    base = home_base(home)
    if target == "omp":
        return base / ".omp" / "agent" / "skills"
    if target == "claude":
        return base / ".claude" / "skills"
    if target == "codex":
        return base / ".agents" / "skills"
    if target == "antigravity":
        return base / ".gemini" / "config" / "skills"
    if target == "project":
        if dest:
            validate_destination(Path(dest).expanduser(), "--dest", home)
            return Path(dest).expanduser()
        return cwd / ".agents" / "skills"
    raise InstallError(f"unknown target: {target}")


def commands_root(
    target: str, dest: Optional[str], cwd: Path, home: Optional[str]
) -> Path:
    if target == "omp":
        return home_base(home) / ".omp" / "agent" / "commands"
    if target == "claude":
        return home_base(home) / ".claude" / "commands"
    if target in ("codex", "antigravity"):
        return skills_root(target, dest, cwd, home)
    if target == "project":
        return skills_root(target, dest, cwd, home)
    raise InstallError(f"unknown target: {target}")


def safe_remove(path: Path, root: Path, home: Path) -> None:
    """Remove a direct child of *root* after checking it is safe.

    Refuses to delete anything outside *root*, the root itself, *home* itself,
    the filesystem root, or a symlink that resolves outside *root*.
    """
    path = Path(path)
    root = Path(root)
    home = Path(home)
    if not root.exists():
        raise InstallError(f"refusing removal: expected root does not exist: {root}")
    try:
        root_res = root.resolve()
        home_res = home.expanduser().resolve()
        path_res = path.resolve()
    except OSError as exc:
        raise InstallError(f"refusing removal: cannot resolve {path}: {exc}") from exc

    if root_res == Path(root_res.anchor):
        raise InstallError(f"refusing removal: unsafe expected root {root}")
    if path_res == root_res:
        raise InstallError(f"refusing removal: destination is the skills root itself: {path}")
    if path_res == home_res:
        raise InstallError(f"refusing removal: destination is the home directory itself: {path}")
    if len(path_res.parts) <= 1:
        raise InstallError(f"refusing removal: destination is a filesystem root: {path}")
    try:
        path_res.relative_to(root_res)
    except ValueError as exc:
        raise InstallError(
            f"refusing removal: destination is outside expected root {root}: {path}"
        ) from exc
    if path_res.parent != root_res:
        raise InstallError(
            f"refusing removal: destination is not a direct child of {root}: {path}"
        )

    if path.is_symlink() or path.is_file():
        path.unlink()
    elif path.is_dir():
        shutil.rmtree(path)
    else:
        raise InstallError(f"refusing removal: unsupported destination type: {path}")


def print_usage() -> None:
    print(
        "Usage: install.py [--target omp|claude|codex|antigravity|project|all] "
        "[--dest PATH] [--commands DIR] [--payload DIR] [--dry-run] [--force] "
        "[--home PATH]\n\n"
        "  --target omp          Install skills and commands for OMP (default)\n"
        "  --target claude       Install skills and commands for Claude Code\n"
        "  --target codex        Install skills and command wrappers for Codex\n"
        "  --target antigravity  Install skills and command wrappers for AntiGravity\n"
        "  --target project      Install 28 skills + 12 wrappers to $PWD/.agents/skills and 12 raw commands to $PWD/.agents/commands (or --dest PATH)\n"
        "  --target all          Install to omp, claude, codex, antigravity and project ($PWD/.agents)\n"
        "  --dest PATH           Override the project-local destination\n"
        "  --commands DIR        Copy the slash commands to DIR\n"
        "  --payload DIR         Copy PIPELINE.md, templates, scripts, evals, bank and commands into DIR\n"
        "  --dry-run             Print destinations without writing\n"
        "  --force               Replace an existing skill folder or payload file\n"
        "  --home PATH           Use PATH as the home directory for user targets\n\n"
        "Notes: --target project writes under the current directory; standalone project\n"
        "installs add 12 command-skill wrappers to .agents/skills (--payload omits them).\n"
        "--target all includes project, so it also writes .agents/ under the current\n"
        "directory. A note is printed to stderr for both cases."
    )


def parse_command(text: str) -> Tuple[Dict[str, str], str]:
    """Return (frontmatter, body) for a Markdown command file."""
    if not text.startswith("---"):
        return {}, text
    end = text.find("\n---", 3)
    if end == -1:
        return {}, text

    raw = text[3:end].strip("\n")
    body = text[end + 4 :].lstrip("\n")
    data: Dict[str, str] = {}
    lines = raw.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        if ":" not in line or line.startswith((" ", "\t", "-")):
            i += 1
            continue
        key, value = line.split(":", 1)
        key = key.strip()
        value = value.strip()
        if value in {">", ">-", "|", "|-"}:
            block: List[str] = []
            i += 1
            while i < len(lines) and (
                lines[i].startswith((" ", "\t")) or not lines[i].strip()
            ):
                block.append(lines[i].strip())
                i += 1
            value = " ".join(part for part in block if part)
        else:
            i += 1
        data[key] = value
    return data, body


def command_files() -> List[Path]:
    commands_dir = ROOT / ".opencode" / "commands"
    if not commands_dir.is_dir():
        return []
    return sorted(path for path in commands_dir.glob("*.md") if path.is_file())


def render_command_skill(cmd: Path, out: Path, force: bool, home: Path) -> None:
    text = cmd.read_text(encoding="utf-8")
    frontmatter, body = parse_command(text)
    name = frontmatter.get("name") or cmd.stem
    description = frontmatter.get("description") or f"Run the {name} pipeline stage."
    description = " ".join(description.split())

    wrapper_dir = out / name
    dest = wrapper_dir / "SKILL.md"
    if dest.exists() or dest.is_symlink() or wrapper_dir.exists():
        if not force:
            print(f"  skip existing {dest}")
            return
        if wrapper_dir.exists() or wrapper_dir.is_symlink():
            safe_remove(wrapper_dir, out, home)

    wrapper_dir.mkdir(parents=True, exist_ok=True)
    payload = f"---\nname: {name}\ndescription: {description}\n---\n\n{body.rstrip()}\n"
    dest.write_bytes(payload.encode("utf-8"))
    print(f"  installed command skill {name}")


def copy_command_file(src: Path, dst: Path, force: bool) -> bool:
    """Copy one command file; preserve an existing destination unless force."""
    if dst.exists() or dst.is_symlink():
        if not force:
            print(f"  skip existing {dst}")
            return False
        if dst.is_dir() and not dst.is_symlink():
            raise InstallError(f"refusing to replace directory: {dst}")
        dst.unlink()
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, dst)
    return True


def install_commands(
    target: str,
    dest: Optional[str],
    cwd: Path,
    home: Optional[str],
    force: bool,
    include_wrappers: bool = True,
) -> None:
    out = commands_root(target, dest, cwd, home)
    if not out.exists() and not out.is_symlink():
        out.mkdir(parents=True, exist_ok=True)

    if target in ("omp", "claude"):
        for cmd in command_files():
            if copy_command_file(cmd, out / cmd.name, force):
                print(f"  installed command {cmd.name}")
    elif target in ("codex", "antigravity", "project"):
        if include_wrappers:
            for cmd in command_files():
                render_command_skill(cmd, out, force, home_base(home))
    else:
        raise InstallError(f"unknown target: {target}")

    if target == "project":
        raw = skills_root(target, dest, cwd, home).parent / "commands"
        raw.mkdir(parents=True, exist_ok=True)
        for cmd in command_files():
            if copy_command_file(cmd, raw / cmd.name, force):
                print(f"  installed command {cmd.name}")


def install_target(
    target: str,
    dest: Optional[str],
    cwd: Path,
    home: Optional[str],
    force: bool,
    include_wrappers: bool = True,
) -> None:
    out = skills_root(target, dest, cwd, home)
    print(f"target: {target} -> {out}")
    out.mkdir(parents=True, exist_ok=True)
    for skill in SKILLS:
        src = skill_source(skill)
        if not (src / "SKILL.md").is_file():
            raise InstallError(f"missing skill: {src / 'SKILL.md'}")
        dst = out / skill
        if dst.exists() or dst.is_symlink():
            if force:
                safe_remove(dst, out, home_base(home))
            else:
                print(f"  skip existing {dst} (use --force)")
                continue
        shutil.copytree(src, dst)
        print(f"  installed {skill}")
    install_commands(target, dest, cwd, home, force, include_wrappers)


def copy_payload_file(src: Path, dst: Path, force: bool) -> None:
    if not src.is_file():
        return
    if dst.exists() or dst.is_symlink():
        if not force:
            print(f"  skip existing {dst}")
            return
        if dst.is_dir() and not dst.is_symlink():
            shutil.rmtree(dst)
        else:
            dst.unlink()
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, dst)


def copy_payload_tree(src: Path, dst: Path, force: bool, home: Path, root: Path) -> None:
    if dst.exists() or dst.is_symlink():
        if not force:
            print(f"  skip existing {dst}")
            return
        safe_remove(dst, root, home)
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(src, dst)


def payload_bank_files(day: str) -> Dict[str, str]:
    return {
        "projectbrief.md": (
            "# Project Brief\n\n"
            "## Goal\n"
            "Ship the project outcome described in the active feature plan.\n\n"
            "## Constraints\n"
            "- Platform: record the target harnesses and runtimes here.\n"
            "- Dependencies: Python 3.9 or newer for the kit scripts; no runtime service.\n\n"
            "## Stakeholders\n"
            "- Owner: the person responsible for this repository.\n\n"
            "## Definition of Done\n"
            "- [ ] Every requirement in the active plan has a recorded check and result.\n"
            "- [ ] The memory bank validates and a SESSION entry records the verified command.\n"
        ),
        "activeContext.md": (
            "# Active Context\n\n"
            "## Agent Context\n"
            "This repository uses the skills pipeline. Read RULES.md, AGENTS.md and PIPELINE.md as needed.\n"
            "The memory bank keeps state across sessions.\n\n"
            "## Current Task\n"
            "Create the first feature plan under memory-bank/plans/ and begin at Recover.\n\n"
            "## Pending\n"
            "- [ ] Record the first feature and its discovery notes.\n\n"
            "## Recovery Instructions\n"
            "Read memory-bank/projectbrief.md, activeContext.md, SESSION.md and master-plan.md in that order,\n"
            "then continue from the first pending item.\n"
        ),
        "master-plan.md": (
            "# Master Plan\n\n"
            "## Milestones\n"
            "1. [ ] Phase 1: Deliver the first project outcome and verify it with recorded checks.\n\n"
            "## Upcoming Work\n"
            "- [ ] Write the first feature plan under memory-bank/plans/.\n\n"
            "## Completed\n"
            "- [x] Initialized the memory bank skeleton from the skills kit payload.\n"
        ),
        "SESSION.md": (
            "# Session Log\n\n"
            f"## {day} - Initialized\n"
            "**Objective:** Initialize the memory bank for this repository.\n\n"
            "**Actions:**\n"
            "- Created from the skills kit payload.\n\n"
            "**Verified:** none (initialization only)\n\n"
            "**Status:** Complete\n\n"
            "---\n"
        ),
        f"logs/{day}.md": (
            f"# {day}\n\n"
            "## Session: Initialized\n"
            "**Objective:** Initialize the memory bank for this repository.\n\n"
            "**Actions:**\n"
            "- Created from the skills kit payload.\n\n"
            "**Status:** Complete\n"
        ),
    }


def write_payload_bank(dest: Path, force: bool) -> None:
    bank = dest / "memory-bank"
    for name in ("logs", "archive", "plans"):
        (bank / name).mkdir(parents=True, exist_ok=True)
    day = datetime.date.today().isoformat()

    readme_src = ROOT / "memory-bank" / "README.md"
    if readme_src.is_file():
        copy_payload_file(readme_src, bank / "README.md", force)

    for rel, content in payload_bank_files(day).items():
        target = bank / rel
        if target.exists() and not force:
            print(f"  skip existing {target}")
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(content.encode("utf-8"))

    for name in ("logs", "archive", "plans"):
        keep = bank / name / ".gitkeep"
        if not keep.exists():
            keep.write_bytes(b"")


def install_payload(dest_dir: str, force: bool, home: Optional[str]) -> None:
    dest = Path(dest_dir).expanduser()
    validate_destination(dest, "--payload", home)
    dest.mkdir(parents=True, exist_ok=True)
    home_path = home_base(home)

    templates_out = dest / "templates"
    templates_out.mkdir(parents=True, exist_ok=True)
    templates_src = ROOT / "templates"
    if templates_src.is_dir():
        for entry in sorted(templates_src.iterdir()):
            target = templates_out / entry.name
            if entry.is_dir():
                copy_payload_tree(entry, target, force, home_path, templates_out)
            else:
                copy_payload_file(entry, target, force)

    agents_tpl = templates_src / "AGENTS.md"
    if agents_tpl.is_file():
        copy_payload_file(agents_tpl, dest / "AGENTS.kit.md", force)

    rules_src = ROOT / "RULES.md"
    if rules_src.is_file():
        copy_payload_file(rules_src, dest / "RULES.kit.md", force)

    commands_out = dest / ".opencode" / "commands"
    commands_out.mkdir(parents=True, exist_ok=True)
    for cmd in command_files():
        copy_payload_file(cmd, commands_out / cmd.name, force)

    agents_commands_out = dest / ".agents" / "commands"
    agents_commands_out.mkdir(parents=True, exist_ok=True)
    for cmd in command_files():
        copy_payload_file(cmd, agents_commands_out / cmd.name, force)

    scripts_out = dest / "scripts"
    scripts_out.mkdir(parents=True, exist_ok=True)
    for name in PAYLOAD_SCRIPTS:
        src = ROOT / "scripts" / name
        if src.is_file():
            copy_payload_file(src, scripts_out / name, force)
    behaviour = ROOT / "evals" / "eval-behaviour.sh"
    if behaviour.is_file():
        copy_payload_file(behaviour, scripts_out / "eval-behaviour.sh", force)
    pcb_v5_out = scripts_out / "pcb_v5"
    pcb_v5_src = ROOT / "scripts" / "pcb_v5"
    if pcb_v5_src.is_dir():
        copy_payload_tree(pcb_v5_src, pcb_v5_out, force, home_path, scripts_out)
    docs_out = dest / "docs"
    for name in (
        "pcb-numbers.json",
        "pcb-design-guardrails.md",
        "easyeda-workflow.md",
        "pcb-dfm-jlcpcb.md",
    ):
        src = ROOT / "docs" / name
        if src.is_file():
            copy_payload_file(src, docs_out / name, force)

    evals_out = dest / "evals"
    evals_out.mkdir(parents=True, exist_ok=True)
    evals_src = ROOT / "evals"
    if evals_src.is_dir():
        for entry in sorted(evals_src.iterdir()):
            if not is_payload_eval_entry(entry):
                continue
            target = evals_out / entry.name
            if entry.is_dir():
                copy_payload_tree(entry, target, force, home_path, evals_out)
            else:
                copy_payload_file(entry, target, force)

    for src_name, dst_name in (
        ("README.payload.md", "README.md"),
        ("LICENSE", "LICENSE"),
        ("NOTICE.md", "NOTICE.md"),
        ("MANIFEST.md", "MANIFEST.md"),
        ("single-session.md", "single-session.md"),
        ("multi-session.md", "multi-session.md"),
    ):
        src = ROOT / src_name
        if src.is_file():
            copy_payload_file(src, dest / dst_name, force)

    pack_meta_out = dest / "packs" / "wed-mode"
    for rel in (
        "pack.json",
        "README.md",
        "CHANGELOG.md",
        "LICENSE",
        "VERSION",
        "SCOPE.md",
        ".out-of-scope",
        "sources.lock.json",
        "overrides/descriptions.json",
    ):
        src = PACK_DIR / rel
        if src.is_file():
            copy_payload_file(src, pack_meta_out / rel, force)
    changeset_src = PACK_DIR / "changeset"
    if changeset_src.is_dir():
        copy_payload_tree(
            changeset_src,
            pack_meta_out / "changeset",
            force,
            home_path,
            pack_meta_out,
        )

    skills_out = dest / ".agents" / "skills"
    skills_out.mkdir(parents=True, exist_ok=True)
    for skill in SKILLS:
        src = skill_source(skill)
        if not (src / "SKILL.md").is_file():
            raise InstallError(f"missing skill: {src / 'SKILL.md'}")
        dst = skills_out / skill
        if dst.exists() or dst.is_symlink():
            if force:
                safe_remove(dst, skills_out, home_path)
            else:
                print(f"  skip existing {dst}")
                continue
        shutil.copytree(src, dst)

    write_payload_bank(dest, force)

    pipeline_src = ROOT / "PIPELINE.md"
    if pipeline_src.is_file():
        copy_payload_file(pipeline_src, dest / "PIPELINE.md", force)

    print(f"  installed payload in {dest}")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        add_help=False,
        allow_abbrev=False,
    )
    parser.add_argument("--target", default="omp")
    parser.add_argument("--dest", default=None)
    parser.add_argument("--commands", default=None)
    parser.add_argument("--payload", default=None)
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--force", action="store_true")
    parser.add_argument("--home", default=None)
    parser.add_argument("-h", "--help", action="store_true")
    return parser


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = build_parser()
    try:
        args = parser.parse_args(argv)
    except SystemExit as exc:
        return int(exc.code) if isinstance(exc.code, int) else 2

    if args.help:
        print_usage()
        return 0
    if args.target not in TARGET_CHOICES:
        print(f"invalid --target: {args.target}", file=sys.stderr)
        return 2

    try:
        validate_home_base(args.home)
        for option, raw in (
            ("--dest", args.dest),
            ("--commands", args.commands),
            ("--payload", args.payload),
        ):
            if raw is not None:
                validate_destination(Path(raw).expanduser(), option, args.home)
    except InstallError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    cwd = Path.cwd()
    targets: Sequence[str]
    if args.target == "all":
        targets = TARGETS
        print(
            f"note: --target all includes the project target, which writes under "
            f"{cwd / '.agents'} (current directory); pass individual targets to skip it.",
            file=sys.stderr,
        )
    else:
        targets = (args.target,)
        if args.target == "project" and not args.dest:
            wrappers = (
                " (payload mode keeps .agents/skills/ to the 28 bundled skills)"
                if args.payload
                else " plus 12 command-skill wrappers in .agents/skills/"
            )
            print(
                f"note: --target project writes under {cwd / '.agents'} "
                f"(28 skills{wrappers}, and 12 raw commands in .agents/commands/); "
                "use --dest PATH to target another repo.",
                file=sys.stderr,
            )

    try:
        for target in targets:
            out = skills_root(target, args.dest, cwd, args.home)
            print(f"target: {target} -> {out}")
            if args.dry_run:
                for skill in SKILLS:
                    print(f"  {skill}")
                continue
            install_target(
                target,
                args.dest,
                cwd,
                args.home,
                bool(args.force),
                include_wrappers=not (bool(args.payload) and target == "project"),
            )

        if args.commands:
            cmd_dir = Path(args.commands).expanduser()
            if args.dry_run:
                print(f"commands -> {cmd_dir}")
            else:
                cmd_dir.mkdir(parents=True, exist_ok=True)
                for cmd in command_files():
                    if copy_command_file(cmd, cmd_dir / cmd.name, bool(args.force)):
                        print(f"  installed command {cmd.name}")
                print(f"  installed commands in {cmd_dir}")

        if args.payload:
            payload_dir = Path(args.payload).expanduser()
            if args.dry_run:
                print(f"payload -> {payload_dir}")
            else:
                install_payload(str(payload_dir), bool(args.force), args.home)
    except InstallError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
