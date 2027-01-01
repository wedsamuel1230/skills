#!/usr/bin/env python3
"""Schema, validator and bootstrap CLI for docs/agents/wed-config.json.

Stdlib only, deterministic, no network and no secret handling. The config
records project-level Wed Mode settings:

    version              schema version (must be 1)
    tracker              tracker name (non-empty string)
    labels               label mapping (non-empty string values)
    docs.adr             ADR directory
    docs.glossary        glossary path
    docs.domain          domain-notes directory
    model_roles          model slug per role: code, judgment, review
    dangerous_boundaries actions that always need exact-item confirmation
    jev_auto             optional Jev auto-mode policy: enabled/scope, and when
                         enabled requires approved_by, approved_at and evidence

Validation fails closed on missing/invalid fields, blank or duplicate
dangerous boundaries, secret-looking values anywhere in the document, and
unconfirmed placeholder model slugs (``<...>``, TBD, todo, placeholder...).

Exit codes: 0 valid/written, 1 missing file, invalid JSON or invalid config.
"""

from __future__ import annotations

import argparse
import copy
import json
import re
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_CONFIG_PATH = ROOT / "docs" / "agents" / "wed-config.json"
TEMPLATE_PATH = ROOT / "templates" / "wed-config.json"

DEFAULT_DANGEROUS_BOUNDARIES = [
    "install",
    "delete",
    "purchase",
    "login",
    "publish",
    "register",
    "order",
    "push",
    "remote_write",
]

ALLOWED_JEV_AUTO_SCOPE = ("playbook_pick", "level_classify")

DEFAULT_CONFIG: Dict[str, Any] = {
    "version": 1,
    "tracker": "local",
    "labels": {
        "discipline": "wed/discipline",
        "stage": "wed/stage",
        "risk": "wed/risk",
    },
    "docs": {
        "adr": "docs/adr",
        "glossary": "docs/glossary.md",
        "domain": "docs/domain",
    },
    "model_roles": {
        "code": "sonnet",
        "judgment": "opus",
        "review": "sonnet",
    },
    "dangerous_boundaries": list(DEFAULT_DANGEROUS_BOUNDARIES),
    "jev_auto": {
        "enabled": False,
        "scope": list(ALLOWED_JEV_AUTO_SCOPE),
    },
}

DOC_KEYS = ("adr", "glossary", "domain")
MODEL_ROLE_KEYS = ("code", "judgment", "review")

MODEL_SLUG_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._:/-]*$")
PLACEHOLDER_RE = re.compile(
    r"(?i)\b(tbd|tba|todo|fixme|placeholder|changeme|change_me|your[-_]model|model[-_]name)\b"
)
BLANK_MARKERS = {"", "tbd", "todo", "tba", "fixme", "placeholder", "changeme", "n/a", "none", "null"}

SECRET_PATTERNS = (
    ("private key block", re.compile(r"-----BEGIN [A-Z0-9 ]*PRIVATE KEY-----")),
    ("AWS access key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("GitHub token", re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,})\b")),
    ("OpenAI-style key", re.compile(r"\bsk-[A-Za-z0-9_-]{16,}\b")),
    ("Slack token", re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{10,}\b")),
    ("Stripe key", re.compile(r"\b(?:sk|pk|rk)_(?:live|test)_[A-Za-z0-9]{16,}\b")),
    ("Google API key", re.compile(r"\bAIza[0-9A-Za-z_-]{30,}\b")),
    ("GitLab token", re.compile(r"\bglpat-[A-Za-z0-9_-]{16,}\b")),
    ("npm token", re.compile(r"\bnpm_[A-Za-z0-9]{30,}\b")),
    ("authorization header", re.compile(r"\b(?:Bearer|Basic)\s+[A-Za-z0-9._~+/-]{16,}=*")),
    (
        "JWT",
        re.compile(r"\beyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\b"),
    ),
    (
        "assigned credential",
        re.compile(
            r"(?i)\b(?:api[_-]?key|secret|token|password|passwd|pwd|credential)\s*[:=]\s*['\"]?[A-Za-z0-9._~+/-]{8,}"
        ),
    ),
)


def default_config() -> Dict[str, Any]:
    """Return a fresh copy of the default config."""
    return copy.deepcopy(DEFAULT_CONFIG)


def load_config(path: Any) -> Any:
    """Load JSON config from *path*; raises ValueError with a clear message."""
    config_path = Path(path)
    try:
        text = config_path.read_text(encoding="utf-8")
    except OSError as error:
        raise ValueError(f"cannot read config {config_path}: {error}") from error
    try:
        return json.loads(text)
    except json.JSONDecodeError as error:
        raise ValueError(f"invalid JSON in {config_path}: {error}") from error


def _secret_in_text(text: str) -> Optional[str]:
    for label, pattern in SECRET_PATTERNS:
        if pattern.search(text):
            return label
    return None


def _is_placeholder_slug(value: str) -> bool:
    stripped = value.strip()
    if not stripped:
        return True
    lowered = stripped.lower()
    if lowered in BLANK_MARKERS:
        return True
    if any(char in stripped for char in ("<", ">", "{", "}", "%")):
        return True
    if "..." in stripped:
        return True
    if PLACEHOLDER_RE.search(stripped):
        return True
    return False


def _scan_secrets(node: Any, location: str, problems: List[str]) -> None:
    if isinstance(node, dict):
        for key, value in node.items():
            key_text = str(key)
            key_secret = _secret_in_text(key_text)
            if key_secret:
                problems.append(f"{location or 'config'}: secret-looking key ({key_secret})")
            if isinstance(value, str):
                value_secret = _secret_in_text(value)
                if value_secret:
                    problems.append(
                        f"{location}.{key_text}" if location else key_text
                    )
                    problems[-1] += f": secret-looking value ({value_secret})"
            else:
                _scan_secrets(value, f"{location}.{key_text}" if location else key_text, problems)
    elif isinstance(node, list):
        for index, item in enumerate(node):
            if isinstance(item, str):
                value_secret = _secret_in_text(item)
                if value_secret:
                    problems.append(
                        f"{location}[{index}]: secret-looking value ({value_secret})"
                    )
            else:
                _scan_secrets(item, f"{location}[{index}]", problems)


def _require_nonempty_string(
    data: Dict[str, Any], key: str, label: str, problems: List[str]
) -> Optional[str]:
    if key not in data:
        problems.append(f"{label}: missing field")
        return None
    value = data[key]
    if not isinstance(value, str) or not value.strip():
        problems.append(f"{label}: must be a non-empty string")
        return None
    return value.strip()


def validate_config(data: Any) -> List[str]:
    """Return a list of validation errors; empty means valid."""
    problems: List[str] = []
    if not isinstance(data, dict):
        return ["config must be a JSON object"]

    _scan_secrets(data, "", problems)

    version = data.get("version")
    if "version" not in data:
        problems.append("version: missing field")
    elif isinstance(version, bool) or version != 1:
        problems.append("version: must be 1")

    _require_nonempty_string(data, "tracker", "tracker", problems)

    labels = data.get("labels")
    if "labels" not in data:
        problems.append("labels: missing field")
    elif not isinstance(labels, dict) or not labels:
        problems.append("labels: must be a non-empty object of label names to values")
    else:
        for key, value in labels.items():
            if not isinstance(key, str) or not key.strip():
                problems.append("labels: keys must be non-empty strings")
            if not isinstance(value, str) or not value.strip():
                problems.append(f"labels.{key}: must be a non-empty string")

    docs = data.get("docs")
    if "docs" not in data:
        problems.append("docs: missing field")
    elif not isinstance(docs, dict):
        problems.append("docs: must be an object")
    else:
        for key in DOC_KEYS:
            if key not in docs:
                problems.append(f"docs.{key}: missing field")
            elif not isinstance(docs[key], str) or not docs[key].strip():
                problems.append(f"docs.{key}: must be a non-empty string")

    model_roles = data.get("model_roles")
    if "model_roles" not in data:
        problems.append("model_roles: missing field")
    elif not isinstance(model_roles, dict):
        problems.append("model_roles: must be an object")
    else:
        for key in MODEL_ROLE_KEYS:
            if key not in model_roles:
                problems.append(f"model_roles.{key}: missing field")
                continue
            value = model_roles[key]
            if not isinstance(value, str):
                problems.append(f"model_roles.{key}: must be a non-empty model slug string")
                continue
            slug = value.strip()
            if _is_placeholder_slug(slug):
                problems.append(
                    f"model_roles.{key}: unconfirmed placeholder model slug {value!r}"
                )
            elif not MODEL_SLUG_RE.match(slug):
                problems.append(
                    f"model_roles.{key}: invalid model slug {value!r}"
                )

    boundaries = data.get("dangerous_boundaries")
    if "dangerous_boundaries" not in data:
        problems.append("dangerous_boundaries: missing field")
    elif not isinstance(boundaries, list):
        problems.append("dangerous_boundaries: must be a list")
    elif not boundaries:
        problems.append("dangerous_boundaries: must list at least one action")
    else:
        seen: Dict[str, int] = {}
        for index, item in enumerate(boundaries):
            if not isinstance(item, str) or not item.strip():
                problems.append(
                    f"dangerous_boundaries[{index}]: must be a non-empty string"
                )
                continue
            normalized = item.strip()
            folded = normalized.casefold()
            if folded in seen:
                problems.append(
                    f"dangerous_boundaries[{index}]: duplicate boundary {normalized!r} "
                    f"(first at index {seen[folded]})"
                )
            else:
                seen[folded] = index

    if "jev_auto" in data:
        jev_auto = data["jev_auto"]
        if not isinstance(jev_auto, dict):
            problems.append("jev_auto: must be an object")
        else:
            enabled = jev_auto.get("enabled")
            if not isinstance(enabled, bool):
                problems.append("jev_auto.enabled: must be a boolean")
            scope = jev_auto.get("scope")
            if not isinstance(scope, list) or not scope:
                problems.append(
                    "jev_auto.scope: must be a non-empty list of allowed decisions"
                )
            else:
                seen_scope: Dict[str, int] = {}
                for index, item in enumerate(scope):
                    if not isinstance(item, str) or not item.strip():
                        problems.append(
                            f"jev_auto.scope[{index}]: must be a non-empty string"
                        )
                        continue
                    normalized = item.strip()
                    folded = normalized.casefold()
                    if folded in seen_scope:
                        problems.append(
                            f"jev_auto.scope[{index}]: duplicate scope {normalized!r}"
                        )
                    elif normalized not in ALLOWED_JEV_AUTO_SCOPE:
                        problems.append(
                            f"jev_auto.scope[{index}]: unsupported scope {normalized!r}"
                        )
                    else:
                        seen_scope[folded] = index
            if enabled is True:
                for key in ("approved_by", "approved_at", "evidence"):
                    if not isinstance(jev_auto.get(key), str) or not jev_auto[key].strip():
                        problems.append(
                            f"jev_auto.{key}: required non-empty string when enabled"
                        )
                approved_at = jev_auto.get("approved_at")
                if (
                    isinstance(approved_at, str)
                    and approved_at.strip()
                    and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", approved_at.strip())
                ):
                    problems.append("jev_auto.approved_at: must be YYYY-MM-DD")

    return problems


def _resolve_config_path(raw: Optional[str]) -> Path:
    if raw is None:
        return DEFAULT_CONFIG_PATH
    return Path(raw)


def _print_errors(problems: Sequence[str], prefix: str = "ERROR: ") -> None:
    for problem in problems:
        print(prefix + problem, file=sys.stderr)


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Validate or scaffold docs/agents/wed-config.json (stdlib only)."
    )
    parser.add_argument(
        "--validate",
        nargs="?",
        const=str(DEFAULT_CONFIG_PATH),
        default=None,
        metavar="PATH",
        help="validate config at PATH (default: docs/agents/wed-config.json)",
    )
    parser.add_argument(
        "--show-defaults",
        action="store_true",
        help="print the default config JSON",
    )
    parser.add_argument(
        "--write-template",
        nargs="?",
        const=str(DEFAULT_CONFIG_PATH),
        default=None,
        metavar="PATH",
        help="write the starter config to PATH (default: docs/agents/wed-config.json)",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="allow --write-template to overwrite an existing file",
    )
    args = parser.parse_args(argv)

    if args.show_defaults and args.write_template is not None:
        parser.error("--show-defaults cannot be combined with --write-template")
    if args.validate is not None and (args.show_defaults or args.write_template is not None):
        parser.error("--validate cannot be combined with other actions")

    if args.show_defaults:
        print(json.dumps(default_config(), indent=2, ensure_ascii=False))
        return 0

    if args.write_template is not None:
        target = _resolve_config_path(args.write_template)
        if target.exists() and not args.force:
            print(
                f"ERROR: refusing to overwrite existing file {target} (use --force)",
                file=sys.stderr,
            )
            return 1
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(
                json.dumps(default_config(), indent=2, ensure_ascii=False) + "\n",
                encoding="utf-8",
            )
        except OSError as error:
            print(f"ERROR: cannot write {target}: {error}", file=sys.stderr)
            return 1
        print(f"Wrote {target}")
        return 0

    config_path = _resolve_config_path(args.validate)
    try:
        data = load_config(config_path)
    except ValueError as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 1
    problems = validate_config(data)
    if problems:
        _print_errors(problems)
        return 1
    print(f"OK: {config_path} is a valid wed config")
    return 0


if __name__ == "__main__":
    sys.exit(main())
