#!/usr/bin/env python3
"""Typed Jev decision gate for the skills kit.

Execution layer for OpenCode Go's System One (Jev) endpoint. It takes a
System One request on stdin or from a file, redacts secrets, enforces state
limits, calls Jev through the fallback chain (Go -> Console), applies fixed
thresholds, and records a hash-only audit line when --audit is given.

Standard library only, Python >= 3.9. No key is accepted on the command line
and no key or raw state is written to output or audit files.

Usage:
    python jev_decide.py --input request.json --audit audit.jsonl
    python jev_decide.py --input request.json --profile dangerous
    python jev_decide.py --input request.json --dry-run

Exit codes:
    0  decision returned (including escalate/confirm/advise verdicts)
    2  invalid request (caller bug) or unreadable input
    3  Jev unavailable; follow the `fallback` field (never treat as approval)
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import socket
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Sequence, Tuple

VERSION = 1
TOOL_NAME = "jev-decision-gate"

GO_URL = "https://opencode.ai/inference/go/systemone/v1/systemone"
CONSOLE_URL = "https://opencode.ai/inference/systemone/v1/systemone"
DEFAULT_MODEL = "jev-1.16"
DEFAULT_TIMEOUT_S = 8.0
DEFAULT_MAX_STATE_CHARS = 16000
DEFAULT_MAX_STRING_CHARS = 4000
PRICE_PER_MTOK_USD = 0.042

QUESTION_TYPES = ("noul", "choice", "score")
PROFILES = ("generic", "dangerous")
ENDPOINT_MODES = ("auto", "go", "console")

NOUL_YES = 0.7
NOUL_NO = 0.3
CHOICE_MIN = 0.75
SCORE_MIN_CONFIDENCE = 0.65
DANGER_SAFE = 0.95
DANGER_BLOCK = 0.05

FALLBACK_CHAIN = ["go_jev", "console_jev", "main_llm", "human"]

# Ordered; first match wins per span. A false positive costs Jev some context,
# a false negative ships a secret.
_SECRET_PATTERNS: Tuple[Tuple[str, re.Pattern[str]], ...] = (
    (
        "pem",
        re.compile(
            r"-----BEGIN [A-Z ]*PRIVATE KEY-----.*?"
            r"-----END [A-Z ]*PRIVATE KEY-----",
            re.DOTALL,
        ),
    ),
    (
        "jwt",
        re.compile(
            r"\beyJ[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}"
            r"\.[A-Za-z0-9_-]{8,}\b"
        ),
    ),
    ("aws", re.compile(r"\b(?:AKIA|ASIA)[A-Z0-9]{16}\b")),
    ("github", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{30,}\b")),
    ("openai", re.compile(r"\bsk-[A-Za-z0-9_-]{20,}\b")),
    ("slack", re.compile(r"\bxox[abpors]-[A-Za-z0-9-]{10,}\b")),
    ("bearer", re.compile(r"\b[Bb]earer\s+[A-Za-z0-9._~+/=-]{16,}")),
)
_ASSIGNMENT = re.compile(
    r"\b([A-Za-z0-9_]*(?:key|token|secret|password|passwd|credential)"
    r"[A-Za-z0-9_]*)([\"']?\s*[:=]\s*[\"']?)([A-Za-z0-9+/_.~-]{16,})",
    re.IGNORECASE,
)
_SENSITIVE_KEY = re.compile(
    r"(?:key|token|secret|password|passwd|credential)", re.IGNORECASE
)
_MARKER = re.compile(r"<REDACTED:[a-z]+>")


class InvalidRequest(ValueError):
    """The request body is not a valid System One request."""

    def __init__(self, message: str, kind: str = "invalid_request") -> None:
        super().__init__(message)
        self.kind = kind


class UpstreamUnavailable(RuntimeError):
    """The endpoint failed in a way that should follow the fallback chain."""

    def __init__(
        self, kind: str, message: str, status: Optional[int] = None
    ) -> None:
        super().__init__(message)
        self.kind = kind
        self.message = message
        self.status = status


def redact_secrets(
    text: str, literals: Sequence[str] = ()
) -> Tuple[str, int]:
    """Replace recognised credentials with <REDACTED:kind>."""
    out = text
    count = 0
    for literal in literals:
        if isinstance(literal, str) and len(literal) >= 8:
            occurrences = out.count(literal)
            if occurrences:
                out = out.replace(literal, "<REDACTED:key>")
                count += occurrences
    for kind, pattern in _SECRET_PATTERNS:
        out, replaced = pattern.subn(f"<REDACTED:{kind}>", out)
        count += replaced
    out, replaced = _ASSIGNMENT.subn(
        r"\1\2<REDACTED:assignment>", out
    )
    count += replaced
    return out, count


def truncate(text: str, limit: int) -> str:
    if limit <= 0 or len(text) <= limit:
        return text
    return f"{text[:limit]}…[{len(text) - limit} chars elided]"


def _prepare_value(
    value: Any, string_chars: int, literals: Sequence[str]
) -> Tuple[Any, int]:
    if isinstance(value, str):
        redacted, found = redact_secrets(value, literals)
        return truncate(redacted, string_chars), found
    if isinstance(value, list):
        items = [_prepare_value(item, string_chars, literals) for item in value]
        return [item for item, _ in items], sum(found for _, found in items)
    if isinstance(value, dict):
        total = 0
        out: Dict[str, Any] = {}
        for key, item in value.items():
            if (
                _SENSITIVE_KEY.search(str(key))
                and isinstance(item, str)
                and item.strip()
            ):
                sanitized, found = redact_secrets(item, literals)
                if found:
                    out[str(key)] = truncate(sanitized, string_chars)
                    total += found
                else:
                    out[str(key)] = "<REDACTED:value>"
                    total += 1
                continue
            prepared, found = _prepare_value(item, string_chars, literals)
            out[str(key)] = prepared
            total += found
        return out, total
    return value, 0


def _validate_question(name: str, question: Any) -> None:
    if not isinstance(question, dict):
        raise InvalidRequest(f'question "{name}" must be an object')
    qtype = question.get("type")
    if qtype not in QUESTION_TYPES:
        raise InvalidRequest(
            f'question "{name}": type must be one of {QUESTION_TYPES}'
        )
    instructions = question.get("instructions")
    if instructions is not None and not isinstance(
        instructions, (str, dict, list)
    ):
        raise InvalidRequest(
            f'question "{name}": instructions must be text or JSON'
        )
    criteria = question.get("criteria")
    if qtype == "choice":
        if not isinstance(criteria, dict) or len(criteria) < 2:
            raise InvalidRequest(
                f'choice "{name}": criteria must be an object with at least '
                "two labels; include a no-match label such as ask_user or other"
            )
        for label, description in criteria.items():
            if not isinstance(label, str) or not label.strip():
                raise InvalidRequest(
                    f'choice "{name}": labels must be non-empty strings'
                )
            if description is not None and not isinstance(description, str):
                raise InvalidRequest(
                    f'choice "{name}": label descriptions must be text or null'
                )
    elif qtype == "score":
        if not isinstance(criteria, list) or len(criteria) < 2:
            raise InvalidRequest(
                f'score "{name}": criteria must be a list of at least '
                "two level descriptions, lowest first"
            )
        if not all(
            isinstance(level, str) and level.strip() for level in criteria
        ):
            raise InvalidRequest(
                f'score "{name}": level descriptions must be non-empty strings'
            )
    elif criteria is not None and not isinstance(criteria, dict):
        raise InvalidRequest(
            f'noul "{name}": criteria, if given, must be an object with '
            'optional "true" and "false" descriptions'
        )


def validate_request(body: Any, profile: str = "generic") -> Dict[str, Any]:
    if not isinstance(body, dict):
        raise InvalidRequest("request must be a JSON object")
    if "state" not in body:
        raise InvalidRequest('request needs a "state" field')
    questions = body.get("questions")
    if not isinstance(questions, dict) or not questions:
        raise InvalidRequest(
            '"questions" must be a non-empty object keyed by question name'
        )
    for name, question in questions.items():
        _validate_question(str(name), question)
    model = body.get("model")
    if model is not None and not isinstance(model, str):
        raise InvalidRequest('"model", if given, must be a string')
    if profile not in PROFILES:
        raise InvalidRequest(f"profile must be one of {PROFILES}")
    if profile == "dangerous":
        safe = questions.get("safe")
        if not isinstance(safe, dict) or safe.get("type") != "noul":
            raise InvalidRequest(
                'dangerous profile requires a "safe" noul question'
            )
    return body


def _prepare_questions(
    questions: Dict[str, Any],
    string_chars: int,
    literals: Sequence[str],
) -> Tuple[Dict[str, Any], int]:
    prepared: Dict[str, Any] = {}
    total = 0
    for name, question in questions.items():
        out: Dict[str, Any] = {}
        for key, value in question.items():
            if key == "instructions":
                out[key], found = _prepare_value(
                    value, string_chars, literals
                )
                total += found
            elif key == "criteria" and isinstance(value, dict):
                criteria: Dict[str, Any] = {}
                for label, description in value.items():
                    if isinstance(description, str):
                        sanitized, found = redact_secrets(
                            description, literals
                        )
                        sanitized = truncate(sanitized, string_chars)
                        criteria[str(label)] = sanitized
                        total += found
                    else:
                        criteria[str(label)] = description
                out[key] = criteria
            elif key == "criteria" and isinstance(value, list):
                levels: List[Any] = []
                for level in value:
                    if isinstance(level, str):
                        sanitized, found = redact_secrets(level, literals)
                        sanitized = truncate(sanitized, string_chars)
                        levels.append(sanitized)
                        total += found
                    else:
                        levels.append(level)
                out[key] = levels
            else:
                out[key] = value
        prepared[str(name)] = out
    return prepared, total


def request_sha256(state: Any, questions: Any) -> str:
    canonical = json.dumps(
        {"state": state, "questions": questions},
        ensure_ascii=False,
        sort_keys=True,
        separators=(",", ":"),
    )
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def prepare_request(
    body: Any,
    *,
    profile: str = "generic",
    api_key: Optional[str] = None,
    model: Optional[str] = None,
    max_state_chars: int = DEFAULT_MAX_STATE_CHARS,
    max_string_chars: int = DEFAULT_MAX_STRING_CHARS,
) -> Dict[str, Any]:
    validate_request(body, profile)
    literals = (api_key,) if api_key else ()
    state, state_redactions = _prepare_value(
        body["state"], max_string_chars, literals
    )
    questions, question_redactions = _prepare_questions(
        body["questions"], max_string_chars, literals
    )
    state_text = json.dumps(
        state, ensure_ascii=False, separators=(",", ":"), sort_keys=True
    )
    if len(state_text) > max_state_chars:
        raise InvalidRequest(
            f"state_too_large: {len(state_text)} chars exceeds "
            f"{max_state_chars}; send only the facts the question needs",
            kind="state_too_large",
        )
    prepared_body: Dict[str, Any] = {
        "state": state,
        "questions": questions,
        "model": model or body.get("model") or DEFAULT_MODEL,
    }
    return {
        "body": prepared_body,
        "request_sha256": request_sha256(state, questions),
        "redactions": state_redactions + question_redactions,
        "profile": profile,
        "model": prepared_body["model"],
    }


def _http_error_detail(error: urllib.error.HTTPError) -> str:
    try:
        raw = error.read().decode("utf-8", "replace")
    except OSError:
        return str(error.reason)
    try:
        payload = json.loads(raw)
    except ValueError:
        return raw[:300]
    if isinstance(payload, dict):
        detail = payload.get("error") or payload.get("detail") or payload
        return json.dumps(detail, ensure_ascii=False)[:300]
    return str(payload)[:300]


def post_system_one(
    url: str,
    body: Dict[str, Any],
    api_key: str,
    timeout_s: float,
    opener: Callable[..., Any] = urllib.request.urlopen,
) -> Dict[str, Any]:
    request = urllib.request.Request(
        url,
        data=json.dumps(body, ensure_ascii=False).encode("utf-8"),
        method="POST",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "Accept": "application/json",
            "User-Agent": f"{TOOL_NAME}/{VERSION}",
        },
    )
    try:
        with opener(request, timeout=timeout_s) as response:
            payload = json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as error:
        detail = _http_error_detail(error)
        if error.code == 422:
            raise InvalidRequest(
                f"API rejected the request: {detail}", kind="rejected"
            )
        if error.code in (401, 403):
            raise UpstreamUnavailable(
                "unauthorized", f"HTTP {error.code}: {detail}", error.code
            )
        if error.code == 429:
            raise UpstreamUnavailable(
                "rate_limited", f"HTTP 429: {detail}", error.code
            )
        raise UpstreamUnavailable(
            "http_error", f"HTTP {error.code}: {detail}", error.code
        )
    except (urllib.error.URLError, TimeoutError, socket.timeout, OSError) as error:
        raise UpstreamUnavailable(
            "connection", f"request failed: {error}", None
        )
    except ValueError as error:
        raise UpstreamUnavailable(
            "invalid_response", f"response was not JSON: {error}", None
        )
    if not isinstance(payload, dict):
        raise UpstreamUnavailable(
            "invalid_response", "response JSON was not an object", None
        )
    return payload


def _number(value: Any, label: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise UpstreamUnavailable(
            "invalid_response", f"answer {label} must be a number", None
        )
    return float(value)


def _probability(value: Any, label: str) -> float:
    number = _number(value, label)
    if number < 0.0 or number > 1.0:
        raise UpstreamUnavailable(
            "invalid_response",
            f"answer {label} must be a probability in [0, 1]",
            None,
        )
    return number


def validate_answers(
    answers: Any, questions: Dict[str, Any]
) -> Dict[str, Dict[str, Any]]:
    if not isinstance(answers, dict):
        raise UpstreamUnavailable(
            "invalid_response", "response has no answers object", None
        )
    checked: Dict[str, Dict[str, Any]] = {}
    for name, question in questions.items():
        answer = answers.get(name)
        if not isinstance(answer, dict):
            raise UpstreamUnavailable(
                "invalid_response", f"missing answer {name!r}", None
            )
        qtype = question["type"]
        if answer.get("type") not in (None, qtype):
            raise UpstreamUnavailable(
                "invalid_response",
                f"answer {name!r} type does not match question",
                None,
            )
        if qtype == "noul":
            checked[name] = {
                "type": "noul",
                "noul": _probability(answer.get("noul"), f"{name}.noul"),
            }
        elif qtype == "choice":
            probabilities = answer.get("probabilities")
            criteria = question.get("criteria", {})
            if isinstance(probabilities, dict) and probabilities:
                for label in probabilities:
                    if label not in criteria:
                        raise UpstreamUnavailable(
                            "invalid_response",
                            f"answer {name!r} returned unknown label {label!r}",
                            None,
                        )
                validated_probs = {
                    str(label): _probability(
                        value, f"{name}.probabilities.{label}"
                    )
                    for label, value in probabilities.items()
                }
                top = max(validated_probs, key=lambda label: validated_probs[label])
                top_p = validated_probs[top]
                confidence = _probability(
                    answer.get("confidence", top_p),
                    f"{name}.confidence",
                )
            else:
                top = answer.get("choice")
                if top not in criteria:
                    raise UpstreamUnavailable(
                        "invalid_response",
                        f"answer {name!r} returned unknown choice {top!r}",
                        None,
                    )
                top_p = _probability(
                    answer.get("confidence"), f"{name}.confidence"
                )
                confidence = top_p
                validated_probs = {str(top): top_p}
            checked[name] = {
                "type": "choice",
                "choice": top,
                "confidence": confidence,
                "probabilities": validated_probs,
            }
        else:
            score = _number(answer.get("score"), f"{name}.score")
            if score < 0.0:
                raise UpstreamUnavailable(
                    "invalid_response",
                    f"answer {name}.score must not be negative",
                    None,
                )
            checked[name] = {
                "type": "score",
                "score": score,
                "confidence": _probability(
                    answer.get("confidence"), f"{name}.confidence"
                ),
                "probabilities": answer.get("probabilities", {}),
            }
    return checked


def evaluate_verdicts(
    answers: Dict[str, Dict[str, Any]], questions: Dict[str, Any]
) -> Dict[str, Dict[str, Any]]:
    verdicts: Dict[str, Dict[str, Any]] = {}
    for name, question in questions.items():
        answer = answers[name]
        qtype = question["type"]
        if qtype == "noul":
            probability = answer["noul"]
            if probability >= NOUL_YES:
                action = "yes"
            elif probability <= NOUL_NO:
                action = "no"
            else:
                action = "escalate"
            verdicts[name] = {
                "type": "noul",
                "action": action,
                "p": probability,
            }
        elif qtype == "choice":
            top = answer["choice"]
            top_p = answer["probabilities"].get(top, answer["confidence"])
            verdicts[name] = {
                "type": "choice",
                "action": "accept" if top_p >= CHOICE_MIN else "escalate",
                "choice": top,
                "p": top_p,
                "confidence": answer["confidence"],
                "probabilities": answer["probabilities"],
            }
        else:
            confidence = answer["confidence"]
            verdicts[name] = {
                "type": "score",
                "action": "accept"
                if confidence >= SCORE_MIN_CONFIDENCE
                else "escalate",
                "score": answer["score"],
                "confidence": confidence,
            }
    return verdicts


def dangerous_decision(
    answers: Dict[str, Dict[str, Any]]
) -> Dict[str, Any]:
    p_safe = answers["safe"]["noul"]
    if p_safe >= DANGER_SAFE:
        verdict = "advise_allow"
    elif p_safe <= DANGER_BLOCK:
        verdict = "advise_block"
    else:
        verdict = "confirm"
    return {
        "verdict": verdict,
        "p_safe": p_safe,
        "advice_only": True,
        "requires_confirmation": True,
        "authorizes": False,
    }


def _endpoints(mode: str) -> List[Tuple[str, str]]:
    if mode == "go":
        return [("go", GO_URL)]
    if mode == "console":
        return [("console", CONSOLE_URL)]
    return [("go", GO_URL), ("console", CONSOLE_URL)]


def resolve_api_key() -> Optional[str]:
    for name in ("OPENCODE_API_KEY", "OPENCODE_GO_API_KEY"):
        value = os.environ.get(name, "").strip()
        if value:
            return value
    return None


def _sanitize_message(message: str, api_key: Optional[str]) -> str:
    sanitized, _ = redact_secrets(message, (api_key,) if api_key else ())
    return truncate(sanitized, 300)


def _error_payload(
    *,
    profile: str,
    kind: str,
    message: str,
    exit_code: int,
    request_hash: Optional[str] = None,
    redactions: int = 0,
    latency_ms: int = 0,
    attempts: Optional[List[Dict[str, Any]]] = None,
    fallback: Optional[str] = None,
    api_key: Optional[str] = None,
) -> Dict[str, Any]:
    next_step = fallback or ("human" if profile == "dangerous" else "main_llm")
    payload: Dict[str, Any] = {
        "ok": False,
        "version": VERSION,
        "profile": profile,
        "error": {
            "kind": kind,
            "message": _sanitize_message(message, api_key),
        },
        "fallback": next_step,
        "fallback_chain": FALLBACK_CHAIN,
        "request_sha256": request_hash,
        "redactions": redactions,
        "latency_ms": latency_ms,
        "attempts": attempts or [],
    }
    if profile == "dangerous":
        payload["decision"] = {
            "verdict": "confirm",
            "advice_only": True,
            "requires_confirmation": True,
            "authorizes": False,
            "reason": "Jev advice unavailable; fail closed to human confirmation",
        }
    if exit_code:
        payload["exit_code"] = exit_code
    return payload


def _audit_record(result: Dict[str, Any], profile: str) -> Dict[str, Any]:
    record: Dict[str, Any] = {
        "timestamp": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "tool": TOOL_NAME,
        "version": VERSION,
        "profile": profile,
        "ok": bool(result.get("ok")),
        "request_sha256": result.get("request_sha256"),
        "model": result.get("model"),
        "endpoint": result.get("endpoint"),
        "latency_ms": result.get("latency_ms"),
        "usage": result.get("usage"),
        "redactions": result.get("redactions"),
        "fallback": result.get("fallback"),
        "verdicts": result.get("verdicts"),
        "decision": result.get("decision"),
    }
    if not result.get("ok"):
        error = result.get("error") or {}
        record["error_kind"] = error.get("kind")
    return record


def write_audit(path: str, result: Dict[str, Any], profile: str) -> None:
    audit_path = Path(path)
    if audit_path.parent and not audit_path.parent.exists():
        audit_path.parent.mkdir(parents=True, exist_ok=True)
    line = json.dumps(
        _audit_record(result, profile), ensure_ascii=False, sort_keys=True
    )
    with audit_path.open("a", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")


def decide(
    body: Any,
    *,
    profile: str = "generic",
    api_key: Optional[str] = None,
    model: Optional[str] = None,
    endpoint_mode: str = "auto",
    timeout_s: float = DEFAULT_TIMEOUT_S,
    max_state_chars: int = DEFAULT_MAX_STATE_CHARS,
    max_string_chars: int = DEFAULT_MAX_STRING_CHARS,
    opener: Callable[..., Any] = urllib.request.urlopen,
) -> Tuple[Dict[str, Any], int]:
    if api_key is None:
        api_key = resolve_api_key()
    if model is None:
        model = os.environ.get("JEV_MODEL") or DEFAULT_MODEL
    try:
        prepared = prepare_request(
            body,
            profile=profile,
            api_key=api_key,
            model=model,
            max_state_chars=max_state_chars,
            max_string_chars=max_string_chars,
        )
    except InvalidRequest as error:
        return (
            _error_payload(
                profile=profile,
                kind=error.kind,
                message=str(error),
                exit_code=2,
                api_key=api_key,
            ),
            2,
        )

    request_hash = prepared["request_sha256"]
    redactions = prepared["redactions"]
    started = time.perf_counter()
    attempts: List[Dict[str, Any]] = []
    last_error: Optional[UpstreamUnavailable] = None

    if not api_key:
        last_error = UpstreamUnavailable(
            "no_api_key",
            "OPENCODE_API_KEY (or OPENCODE_GO_API_KEY) is not set",
        )
    else:
        for label, url in _endpoints(endpoint_mode):
            attempt_started = time.perf_counter()
            try:
                response = post_system_one(
                    url,
                    prepared["body"],
                    api_key,
                    timeout_s,
                    opener,
                )
                checked = validate_answers(
                    response.get("answers"), prepared["body"]["questions"]
                )
                verdicts = evaluate_verdicts(
                    checked, prepared["body"]["questions"]
                )
                attempts.append(
                    {
                        "endpoint": label,
                        "ok": True,
                        "latency_ms": round(
                            (time.perf_counter() - attempt_started) * 1000
                        ),
                    }
                )
                latency_ms = round((time.perf_counter() - started) * 1000)
                if profile == "dangerous":
                    fallback = "human"
                    decision = dangerous_decision(checked)
                else:
                    decision = None
                    fallback = (
                        "main_llm"
                        if any(
                            verdict["action"] == "escalate"
                            for verdict in verdicts.values()
                        )
                        else "none"
                    )
                result: Dict[str, Any] = {
                    "ok": True,
                    "version": VERSION,
                    "profile": profile,
                    "model": response.get("model", prepared["model"]),
                    "endpoint": label,
                    "answers": checked,
                    "verdicts": verdicts,
                    "request_sha256": request_hash,
                    "redactions": redactions,
                    "latency_ms": latency_ms,
                    "attempts": attempts,
                    "usage": response.get("usage"),
                    "fallback": fallback,
                    "fallback_chain": FALLBACK_CHAIN,
                }
                if decision is not None:
                    result["decision"] = decision
                    result["authorizes"] = False
                return result, 0
            except InvalidRequest as error:
                attempts.append(
                    {
                        "endpoint": label,
                        "ok": False,
                        "kind": error.kind,
                        "latency_ms": round(
                            (time.perf_counter() - attempt_started) * 1000
                        ),
                    }
                )
                return (
                    _error_payload(
                        profile=profile,
                        kind=error.kind,
                        message=str(error),
                        exit_code=2,
                        request_hash=request_hash,
                        redactions=redactions,
                        latency_ms=round((time.perf_counter() - started) * 1000),
                        attempts=attempts,
                        api_key=api_key,
                    ),
                    2,
                )
            except UpstreamUnavailable as error:
                attempts.append(
                    {
                        "endpoint": label,
                        "ok": False,
                        "kind": error.kind,
                        "status": error.status,
                        "latency_ms": round(
                            (time.perf_counter() - attempt_started) * 1000
                        ),
                    }
                )
                last_error = error

    latency_ms = round((time.perf_counter() - started) * 1000)
    kind = last_error.kind if last_error else "unavailable"
    message = last_error.message if last_error else "Jev unavailable"
    return (
        _error_payload(
            profile=profile,
            kind=kind,
            message=message,
            exit_code=3,
            request_hash=request_hash,
            redactions=redactions,
            latency_ms=latency_ms,
            attempts=attempts,
            api_key=api_key,
        ),
        3,
    )


def _dump(payload: Dict[str, Any]) -> None:
    print(json.dumps(payload, ensure_ascii=True, sort_keys=True))


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Typed Jev decision gate (OpenCode Go System One)."
    )
    parser.add_argument(
        "--input",
        "-i",
        default="-",
        help="request JSON file path, or - for stdin (default: stdin)",
    )
    parser.add_argument(
        "--profile",
        choices=PROFILES,
        default="generic",
        help="generic thresholds or fail-closed dangerous gate",
    )
    parser.add_argument(
        "--model", default=None, help=f"model id (default: {DEFAULT_MODEL})"
    )
    parser.add_argument(
        "--endpoint",
        choices=ENDPOINT_MODES,
        default="auto",
        help="auto tries Go then Console Jev",
    )
    parser.add_argument(
        "--timeout",
        type=float,
        default=DEFAULT_TIMEOUT_S,
        help="per-endpoint timeout in seconds",
    )
    parser.add_argument(
        "--max-state-chars",
        type=int,
        default=DEFAULT_MAX_STATE_CHARS,
        help="reject prepared state over this serialized size",
    )
    parser.add_argument(
        "--max-string-chars",
        type=int,
        default=DEFAULT_MAX_STRING_CHARS,
        help="truncate individual state/question strings",
    )
    parser.add_argument(
        "--audit",
        default=None,
        help="append a hash-only JSONL audit record to this path",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="validate and print the redacted request without sending",
    )
    return parser


def main(argv: Optional[Sequence[str]] = None) -> int:
    args = build_parser().parse_args(argv)
    if args.input == "-":
        raw_text = sys.stdin.read()
    else:
        try:
            raw_text = Path(args.input).read_text(encoding="utf-8")
        except OSError as error:
            _dump(
                _error_payload(
                    profile=args.profile,
                    kind="input_error",
                    message=str(error),
                    exit_code=2,
                )
            )
            return 2
    try:
        body = json.loads(raw_text)
    except ValueError as error:
        _dump(
            _error_payload(
                profile=args.profile,
                kind="invalid_json",
                message=str(error),
                exit_code=2,
            )
        )
        return 2

    api_key = resolve_api_key()
    if args.dry_run:
        try:
            prepared = prepare_request(
                body,
                profile=args.profile,
                api_key=api_key,
                model=args.model,
                max_state_chars=args.max_state_chars,
                max_string_chars=args.max_string_chars,
            )
        except InvalidRequest as error:
            _dump(
                _error_payload(
                    profile=args.profile,
                    kind=error.kind,
                    message=str(error),
                    exit_code=2,
                    api_key=api_key,
                )
            )
            return 2
        _dump(
            {
                "dry_run": True,
                "version": VERSION,
                "profile": args.profile,
                "model": prepared["model"],
                "request_sha256": prepared["request_sha256"],
                "redactions": prepared["redactions"],
                "request": prepared["body"],
            }
        )
        return 0

    result, code = decide(
        body,
        profile=args.profile,
        api_key=api_key,
        model=args.model,
        endpoint_mode=args.endpoint,
        timeout_s=args.timeout,
        max_state_chars=args.max_state_chars,
        max_string_chars=args.max_string_chars,
    )
    if args.audit:
        try:
            write_audit(args.audit, result, args.profile)
        except OSError as error:
            _dump(
                _error_payload(
                    profile=args.profile,
                    kind="audit_error",
                    message=f"could not write audit log: {error}",
                    exit_code=2,
                    api_key=api_key,
                )
            )
            return 2
    _dump(result)
    return code


if __name__ == "__main__":
    sys.exit(main())
