#!/usr/bin/env python3
"""Shadow-mode measurement for the Jev decision gate.

The 20 labelled cases in evals/jev_shadow_cases.json cover the narrow
wed-mode decision surface (playbook pick and L1/L2/L3 classify) and are the
promotion gate: accuracy, latency and estimated cost must be measured live
before any automatic decision is enabled. Offline --check validates the
cases without sending anything. --live requires OPENCODE_API_KEY (or
OPENCODE_GO_API_KEY), calls the real endpoint once per case, and never
flips auto mode on.

Exit codes:
    0  --check valid, or --live promotion gate passed
    1  invalid cases, or --live promotion gate failed
    2  --live requested without a key (PENDING, nothing sent)
"""

from __future__ import annotations

import argparse
import datetime as dt
import importlib.util
import json
import math
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

ROOT = Path(__file__).resolve().parent.parent
CASES = ROOT / "evals" / "jev_shadow_cases.json"


def _load_jev_module():
    candidates = (
        ROOT / "packs" / "wed-mode" / "skills" / "jev-decision-gate" / "scripts" / "jev_decide.py",
        ROOT / ".agents" / "skills" / "jev-decision-gate" / "scripts" / "jev_decide.py",
    )
    for path in candidates:
        if path.is_file():
            spec = importlib.util.spec_from_file_location("jev_decide", path)
            if spec is None or spec.loader is None:
                continue
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            return module
    raise FileNotFoundError("jev_decide.py not found in wed-mode pack or payload skill layout")


def load_cases(path: Path = CASES) -> Dict[str, Any]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError("cases file must be a JSON object")
    return data


def validate_cases(data: Dict[str, Any], jev: Any) -> List[str]:
    problems: List[str] = []
    if data.get("version") != 1:
        problems.append("version must be 1")
    cases = data.get("cases")
    if not isinstance(cases, list):
        return problems + ["cases must be a list"]
    if len(cases) != 20:
        problems.append(f"need exactly 20 cases, found {len(cases)}")
    seen = set()
    for index, case in enumerate(cases, 1):
        label = f"case #{index}"
        if not isinstance(case, dict):
            problems.append(f"{label}: not an object")
            continue
        case_id = case.get("id")
        if not isinstance(case_id, str) or not case_id:
            problems.append(f"{label}: missing id")
        elif case_id in seen:
            problems.append(f"{case_id}: duplicate id")
        else:
            seen.add(case_id)
            label = case_id
        for field in ("use_case", "profile", "gold", "request"):
            if field not in case:
                problems.append(f"{label}: missing {field}")
        if case.get("use_case") not in ("playbook_pick", "level_classify"):
            problems.append(f"{label}: use_case must be playbook_pick or level_classify")
        if case.get("profile") != "generic":
            problems.append(f"{label}: profile must be generic for the wed-mode shadow surface")
        if not isinstance(case.get("gold"), str) or not case["gold"]:
            problems.append(f"{label}: gold must be a non-empty string")
        questions = (case.get("request") or {}).get("questions")
        if not isinstance(questions, dict) or len(questions) != 1:
            problems.append(f"{label}: request must contain exactly one choice question")
        else:
            question = next(iter(questions.values()))
            if not isinstance(question, dict) or question.get("type") != "choice":
                problems.append(f"{label}: question must be choice")
        try:
            jev.prepare_request(
                case.get("request"), profile=case.get("profile", "generic")
            )
        except Exception as error:  # noqa: BLE001 - report validation failure
            problems.append(f"{label}: invalid request: {error}")
    return problems


def decision_of(case: Dict[str, Any], result: Dict[str, Any]) -> str:
    if not result.get("ok"):
        return "error"
    profile = case.get("profile", "generic")
    if profile == "dangerous":
        decision = result.get("decision")
        if isinstance(decision, dict):
            return str(decision.get("verdict", "error"))
        return "error"
    questions = case["request"]["questions"]
    name = next(iter(questions))
    qtype = questions[name]["type"]
    verdict = (result.get("verdicts") or {}).get(name)
    if not isinstance(verdict, dict):
        return "error"
    if qtype == "noul":
        return str(verdict.get("action", "error"))
    if qtype == "choice":
        if verdict.get("action") != "accept":
            return "escalate"
        return str(verdict.get("choice", "error"))
    return str(verdict.get("action", "error"))


def _input_tokens(result: Dict[str, Any], case: Dict[str, Any]) -> Tuple[float, bool]:
    usage = result.get("usage")
    if isinstance(usage, dict):
        for key in ("input_tokens", "prompt_tokens", "inputTokens"):
            value = usage.get(key)
            if isinstance(value, (int, float)) and not isinstance(value, bool):
                return float(value), True
    text = json.dumps(case["request"], ensure_ascii=False)
    return float(math.ceil(len(text) / 4)), False


def _percentile(values: Sequence[int], fraction: float) -> int:
    if not values:
        return 0
    ordered = sorted(values)
    index = max(0, math.ceil(fraction * len(ordered)) - 1)
    return int(ordered[min(index, len(ordered) - 1)])


def measure_live(
    data: Dict[str, Any],
    jev: Any,
    *,
    api_key: str,
    model: Optional[str],
    endpoint: str,
    timeout: float,
) -> Dict[str, Any]:
    cases = data["cases"]
    promotion = data.get("promotion", {})
    results: List[Dict[str, Any]] = []
    latencies: List[int] = []
    correct = 0
    errors = 0
    total_tokens = 0.0
    heuristic_cost = False

    for case in cases:
        result, code = jev.decide(
            case["request"],
            profile=case.get("profile", "generic"),
            api_key=api_key,
            model=model,
            endpoint_mode=endpoint,
            timeout_s=timeout,
        )
        decision = decision_of(case, result)
        passed = decision == case["gold"]
        correct += 1 if passed else 0
        latency = int(result.get("latency_ms") or 0)
        latencies.append(latency)
        if not result.get("ok"):
            errors += 1
        tokens, measured = _input_tokens(result, case)
        if not measured:
            heuristic_cost = True
        total_tokens += tokens
        entry: Dict[str, Any] = {
            "id": case["id"],
            "use_case": case.get("use_case"),
            "gold": case["gold"],
            "decision": decision,
            "correct": passed,
            "latency_ms": latency,
            "endpoint": result.get("endpoint"),
            "request_sha256": result.get("request_sha256"),
            "input_tokens": tokens,
            "input_tokens_measured": measured,
        }
        if not result.get("ok"):
            entry["error_kind"] = (result.get("error") or {}).get("kind")
            entry["exit_code"] = code
        results.append(entry)

    total = len(cases)
    accuracy = correct / total if total else 0.0
    p50 = _percentile(latencies, 0.50)
    p95 = _percentile(latencies, 0.95)
    avg_cost = (
        (total_tokens / total) * jev.PRICE_PER_MTOK_USD / 1_000_000
        if total
        else 0.0
    )
    checks = {
        "min_cases": total >= int(promotion.get("min_cases", 20)),
        "accuracy": accuracy >= float(promotion.get("min_accuracy", 0.9)),
        "p95_latency": p95 <= int(promotion.get("max_p95_latency_ms", 2500)),
        "avg_cost": avg_cost <= float(promotion.get("max_avg_cost_usd", 0.0005)),
        "no_errors": errors == 0,
    }
    return {
        "version": 1,
        "case_date": data.get("date"),
        "measured_at": dt.datetime.now(dt.timezone.utc).isoformat(
            timespec="seconds"
        ),
        "model": model or jev.DEFAULT_MODEL,
        "cases": total,
        "correct": correct,
        "accuracy": round(accuracy, 4),
        "errors": errors,
        "p50_latency_ms": p50,
        "p95_latency_ms": p95,
        "total_input_tokens": round(total_tokens, 2),
        "avg_input_tokens": round(total_tokens / total, 2) if total else 0.0,
        "avg_cost_usd": round(avg_cost, 8),
        "cost_source": "mixed_heuristic" if heuristic_cost else "usage",
        "promotion_checks": checks,
        "promotion_pass": all(checks.values()),
        "auto_enabled": bool(promotion.get("auto_enabled", False)),
        "requires_human_approval": bool(
            promotion.get("requires_human_approval", True)
        ),
        "results": results,
    }


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Jev decision gate shadow measurement (20 labelled cases)."
    )
    parser.add_argument(
        "--cases", default=str(CASES), help="cases JSON path (default: evals/jev_shadow_cases.json)"
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="validate the 20 cases offline without sending (default)",
    )
    parser.add_argument(
        "--live",
        action="store_true",
        help="opt-in real calls; requires OPENCODE_API_KEY and never flips auto mode itself",
    )
    parser.add_argument(
        "--model", default=None, help="model id (default: script default jev-1.16)"
    )
    parser.add_argument(
        "--endpoint",
        choices=("auto", "go", "console"),
        default="auto",
        help="auto tries Go then Console Jev",
    )
    parser.add_argument("--timeout", type=float, default=8.0)
    parser.add_argument(
        "--out",
        default=None,
        help="write the live summary JSON to this path (default: evals/results-jev-shadow-<date>.json)",
    )
    args = parser.parse_args(argv)

    jev = _load_jev_module()
    try:
        data = load_cases(Path(args.cases))
    except (OSError, ValueError) as error:
        print(f"FAIL evals/jev_shadow_cases.json: {error}")
        return 1
    problems = validate_cases(data, jev)
    if problems:
        for problem in problems:
            print(f"FAIL {problem}")
        print(f"jev shadow check: {len(problems)} problem(s)")
        return 1
    if not args.live:
        print(
            f"PASS jev shadow cases: {len(data['cases'])} valid; "
            "live measurement not run; auto policy lives in docs/agents/wed-config.json jev_auto"
        )
        return 0

    key = jev.resolve_api_key()
    if not key:
        print(
            "PENDING jev shadow live: OPENCODE_API_KEY (or OPENCODE_GO_API_KEY) is not set; "
            f"{len(data['cases'])} cases validated; nothing sent; auto disabled"
        )
        return 2

    summary = measure_live(
        data,
        jev,
        api_key=key,
        model=args.model,
        endpoint=args.endpoint,
        timeout=args.timeout,
    )
    out_path = Path(args.out) if args.out else (
        ROOT / "evals" / f"results-jev-shadow-{dt.date.today().isoformat()}.json"
    )
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(
        json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(
        f"jev shadow live: accuracy {summary['correct']}/{summary['cases']} "
        f"({summary['accuracy']:.0%}), errors {summary['errors']}, "
        f"p95 {summary['p95_latency_ms']} ms, avg cost ${summary['avg_cost_usd']:.8f}; "
        f"promotion_pass={summary['promotion_pass']}; "
        f"auto_enabled={str(summary['auto_enabled']).lower()}; "
        f"requires_human_approval={str(summary['requires_human_approval']).lower()}; "
        f"summary={out_path}"
    )
    return 0 if summary["promotion_pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
