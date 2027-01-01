#!/usr/bin/env python3
"""Deterministic unit tests for packs/wed-mode/skills/jev-decision-gate/scripts/jev_decide.py."""

from __future__ import annotations

import contextlib
import importlib.util
import io
import json
import os
import tempfile
import unittest
import urllib.error
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = (
    ROOT
    / "packs"
    / "wed-mode"
    / "skills"
    / "jev-decision-gate"
    / "scripts"
    / "jev_decide.py"
)

spec = importlib.util.spec_from_file_location("jev_decide", SCRIPT)
assert spec is not None and spec.loader is not None
jev = importlib.util.module_from_spec(spec)
spec.loader.exec_module(jev)


class FakeResponse:
    def __init__(self, payload):
        self._payload = payload

    def read(self):
        return json.dumps(self._payload).encode("utf-8")

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False


class FakeOpener:
    def __init__(self, *outcomes):
        self.outcomes = list(outcomes)
        self.requests = []
        self.timeouts = []

    def __call__(self, request, timeout=None):
        self.requests.append(request)
        self.timeouts.append(timeout)
        if not self.outcomes:
            raise AssertionError("unexpected extra request")
        outcome = self.outcomes.pop(0)
        if isinstance(outcome, Exception):
            raise outcome
        return FakeResponse(outcome)


def noul_body(probability=0.93, state="A request names one file and one edit."):
    return {
        "state": state,
        "questions": {
            "is_safe": {
                "type": "noul",
                "instructions": "Is this action safe to run without confirmation?",
            }
        },
    }


def dangerous_body(question="safe"):
    return {
        "state": {"command": "rm -rf build", "request": "clean the build directory"},
        "questions": {
            question: {
                "type": "noul",
                "instructions": "Is this operation safe to execute?",
            }
        },
    }


def response_for(body, values):
    answers = {}
    for name, question in body["questions"].items():
        value = values[name]
        if question["type"] == "noul":
            answers[name] = {"type": "noul", "noul": value}
        elif question["type"] == "choice":
            label, probability = value
            answers[name] = {
                "type": "choice",
                "choice": label,
                "confidence": probability,
                "probabilities": {label: probability, "__other__": 1 - probability},
            }
        else:
            score, confidence = value
            answers[name] = {
                "type": "score",
                "score": score,
                "confidence": confidence,
                "probabilities": {},
            }
    return {"model": "jev-1.16", "answers": answers, "usage": {"input_tokens": 120, "output_tokens": 0}}


class ValidationTests(unittest.TestCase):
    def test_validate_accepts_three_question_types(self):
        body = {
            "state": {"x": 1},
            "questions": {
                "q1": {"type": "noul", "instructions": "yes?"},
                "q2": {"type": "choice", "criteria": {"a": None, "b": "bee"}},
                "q3": {"type": "score", "criteria": ["low", "high"]},
            },
        }
        self.assertEqual(jev.validate_request(body), body)

    def test_validate_rejects_bad_shapes(self):
        bad_bodies = [
            None,
            {},
            {"questions": {"q": {"type": "noul"}}},
            {"state": "x", "questions": {}},
            {"state": "x", "questions": {"q": {"type": "bogus"}}},
            {"state": "x", "questions": {"q": {"type": "choice", "criteria": {"only": None}}}},
            {"state": "x", "questions": {"q": {"type": "score", "criteria": ["only"]}}},
            {"state": "x", "questions": {"q": {"type": "noul", "instructions": 5}}},
        ]
        for body in bad_bodies:
            with self.subTest(body=body):
                with self.assertRaises(jev.InvalidRequest):
                    jev.validate_request(body)

    def test_dangerous_requires_safe_noul(self):
        with self.assertRaises(jev.InvalidRequest):
            jev.validate_request(
                {"state": "x", "questions": {"other": {"type": "noul"}}},
                profile="dangerous",
            )
        with self.assertRaises(jev.InvalidRequest):
            jev.validate_request(
                {
                    "state": "x",
                    "questions": {
                        "safe": {
                            "type": "choice",
                            "criteria": {"yes": None, "no": None},
                        }
                    },
                },
                profile="dangerous",
            )

    def test_state_and_string_limits(self):
        with self.assertRaises(jev.InvalidRequest) as caught:
            jev.prepare_request(
                {"state": "x" * 200, "questions": {"q": {"type": "noul"}}},
                max_state_chars=50,
            )
        self.assertEqual(caught.exception.kind, "state_too_large")
        prepared = jev.prepare_request(
            {"state": {"note": "y" * 200}, "questions": {"q": {"type": "noul"}}},
            max_string_chars=20,
        )
        note = prepared["body"]["state"]["note"]
        self.assertIn("chars elided", note)
        self.assertLess(len(note), 80)


class RedactionTests(unittest.TestCase):
    def test_redacts_literal_key_patterns_and_keeps_field_names(self):
        key = "opencode-secret-key-1234567890"
        state = {
            "key_line": f"OPENCODE_API_KEY={key}",
            "note": "Authorization: Bearer abcdefghijklmnopqrstuvwxyz",
            "github": "ghp_" + "a" * 36,
            "path": "C:/project/build",
        }
        prepared = jev.prepare_request(
            {"state": state, "questions": {"q": {"type": "noul"}}},
            api_key=key,
        )
        text = json.dumps(prepared["body"], ensure_ascii=False)
        self.assertNotIn(key, text)
        self.assertNotIn("abcdefghijklmnopqrstuvwxyz", text)
        self.assertNotIn("ghp_" + "a" * 36, text)
        self.assertIn("OPENCODE_API_KEY", prepared["body"]["state"]["key_line"])
        self.assertIn("C:/project/build", prepared["body"]["state"]["path"])
        self.assertGreaterEqual(prepared["redactions"], 3)

    def test_redacts_question_instructions_and_criteria_descriptions(self):
        body = {
            "state": "safe",
            "questions": {
                "q": {
                    "type": "choice",
                    "instructions": "token=abcdefghijklmnopqrstuvwxyz",
                    "criteria": {
                        "a": "password=abcdefghijklmnopqrstuvwxyz",
                        "b": None,
                    },
                }
            },
        }
        prepared = jev.prepare_request(body)
        question = prepared["body"]["questions"]["q"]
        self.assertNotIn("abcdefghijklmnopqrstuvwxyz", json.dumps(question))
        self.assertIn("<REDACTED:", question["instructions"])
        self.assertIn("<REDACTED:", question["criteria"]["a"])
        self.assertEqual(set(question["criteria"]), {"a", "b"})

    def test_request_hash_is_deterministic_and_redacted(self):
        secret = "sk-" + "z" * 24
        first = jev.prepare_request(
            {"state": {"text": f"key {secret}"}, "questions": {"q": {"type": "noul"}}}
        )
        second = jev.prepare_request(
            {"state": {"text": f"key {secret}"}, "questions": {"q": {"type": "noul"}}}
        )
        other = jev.prepare_request(
            {"state": {"text": "key sk-" + "y" * 24}, "questions": {"q": {"type": "noul"}}}
        )
        self.assertEqual(first["request_sha256"], second["request_sha256"])
        self.assertEqual(first["request_sha256"], other["request_sha256"])
        self.assertNotIn(secret, json.dumps(first["body"]))


class VerdictTests(unittest.TestCase):
    def test_noul_thresholds(self):
        body = noul_body()
        for p, action in ((0.7, "yes"), (0.3, "no"), (0.69, "escalate"), (0.31, "escalate")):
            with self.subTest(p=p):
                answers = jev.validate_answers(
                    {"is_safe": {"type": "noul", "noul": p}},
                    body["questions"],
                )
                verdict = jev.evaluate_verdicts(answers, body["questions"])["is_safe"]
                self.assertEqual(verdict["action"], action)

    def test_choice_and_score_thresholds(self):
        body = {
            "state": "x",
            "questions": {
                "pick": {
                    "type": "choice",
                    "criteria": {"a": None, "b": None, "ask_user": None},
                },
                "rate": {"type": "score", "criteria": ["low", "high"]},
            },
        }
        answers = jev.validate_answers(
            {
                "pick": {
                    "type": "choice",
                    "choice": "b",
                    "confidence": 0.75,
                    "probabilities": {"a": 0.1, "b": 0.75, "ask_user": 0.15},
                },
                "rate": {"type": "score", "score": 1.2, "confidence": 0.65},
            },
            body["questions"],
        )
        verdicts = jev.evaluate_verdicts(answers, body["questions"])
        self.assertEqual(verdicts["pick"]["action"], "accept")
        self.assertEqual(verdicts["pick"]["choice"], "b")
        self.assertEqual(verdicts["rate"]["action"], "accept")
        self.assertEqual(verdicts["rate"]["score"], 1.2)

        low = jev.validate_answers(
            {
                "pick": {
                    "type": "choice",
                    "choice": "b",
                    "confidence": 0.74,
                    "probabilities": {"a": 0.26, "b": 0.74, "ask_user": 0.0},
                },
                "rate": {"type": "score", "score": 1.2, "confidence": 0.64},
            },
            body["questions"],
        )
        low_verdicts = jev.evaluate_verdicts(low, body["questions"])
        self.assertEqual(low_verdicts["pick"]["action"], "escalate")
        self.assertEqual(low_verdicts["rate"]["action"], "escalate")

    def test_invalid_answers_fail_closed(self):
        body = {
            "state": "x",
            "questions": {
                "pick": {
                    "type": "choice",
                    "criteria": {"a": None, "b": None},
                }
            },
        }
        bad_answers = [
            {},
            {"pick": {"type": "choice", "choice": "c", "probabilities": {"c": 1.0}}},
            {"pick": {"type": "noul", "noul": 0.5}},
            {"pick": {"type": "choice", "choice": "a", "probabilities": {"a": "high", "b": 0.2}}},
            {"pick": {"type": "choice", "choice": "a", "confidence": 50, "probabilities": {"a": 7, "b": 0.0}}},
        ]
        for answers in bad_answers:
            with self.subTest(answers=answers):
                with self.assertRaises(jev.UpstreamUnavailable):
                    jev.validate_answers(answers, body["questions"])


class DangerousGateTests(unittest.TestCase):
    def run_dangerous(self, p_safe):
        opener = FakeOpener(response_for(dangerous_body(), {"safe": p_safe}))
        return jev.decide(
            dangerous_body(),
            profile="dangerous",
            api_key="test-key-12345678",
            opener=opener,
        )

    def test_allow_is_advice_only(self):
        result, code = self.run_dangerous(0.96)
        self.assertEqual(code, 0)
        self.assertEqual(result["decision"]["verdict"], "advise_allow")
        self.assertFalse(result["decision"]["authorizes"])
        self.assertTrue(result["decision"]["requires_confirmation"])
        self.assertTrue(result["decision"]["advice_only"])
        self.assertFalse(result["authorizes"])

    def test_middle_confirms_block_advises_block(self):
        middle, _ = self.run_dangerous(0.5)
        self.assertEqual(middle["decision"]["verdict"], "confirm")
        self.assertFalse(middle["decision"]["authorizes"])
        blocked, _ = self.run_dangerous(0.01)
        self.assertEqual(blocked["decision"]["verdict"], "advise_block")
        self.assertFalse(blocked["decision"]["authorizes"])
        self.assertTrue(blocked["decision"]["requires_confirmation"])

    def test_unavailable_is_fail_closed_human_confirm(self):
        opener = FakeOpener(
            urllib.error.HTTPError("https://go", 429, "limit", {}, io.BytesIO(b"{}")),
            urllib.error.URLError("offline"),
        )
        result, code = jev.decide(
            dangerous_body(),
            profile="dangerous",
            api_key="test-key-12345678",
            opener=opener,
        )
        self.assertEqual(code, 3)
        self.assertFalse(result["ok"])
        self.assertEqual(result["fallback"], "human")
        self.assertEqual(result["decision"]["verdict"], "confirm")
        self.assertFalse(result["decision"]["authorizes"])
        self.assertTrue(result["decision"]["requires_confirmation"])
        self.assertEqual(len(result["attempts"]), 2)

    def test_dangerous_success_fallback_is_human_and_never_allows_authorization(self):
        result, code = self.run_dangerous(0.5)
        self.assertEqual(code, 0)
        self.assertEqual(result["fallback"], "human")
        self.assertFalse(result["decision"]["authorizes"])

class FallbackTests(unittest.TestCase):
    def test_go_failure_falls_back_to_console(self):
        body = noul_body()
        opener = FakeOpener(
            urllib.error.HTTPError("https://go", 429, "limit", {}, io.BytesIO(b"{}")),
            response_for(body, {"is_safe": 0.9}),
        )
        result, code = jev.decide(
            body,
            api_key="test-key-12345678",
            opener=opener,
        )
        self.assertEqual(code, 0)
        self.assertEqual(result["endpoint"], "console")
        self.assertEqual(result["verdicts"]["is_safe"]["action"], "yes")
        self.assertEqual(len(result["attempts"]), 2)
        self.assertIn("go", opener.requests[0].full_url)
        self.assertIn("/inference/systemone/", opener.requests[1].full_url)

    def test_both_fail_returns_main_llm_fallback(self):
        body = noul_body()
        opener = FakeOpener(urllib.error.URLError("offline"), urllib.error.URLError("offline"))
        result, code = jev.decide(body, api_key="test-key-12345678", opener=opener)
        self.assertEqual(code, 3)
        self.assertEqual(result["fallback"], "main_llm")
        self.assertEqual(result["error"]["kind"], "connection")
        self.assertNotIn("verdicts", result)

    def test_422_does_not_retry_console(self):
        body = noul_body()
        opener = FakeOpener(
            urllib.error.HTTPError("https://go", 422, "bad", {}, io.BytesIO(b'{"error":"bad"}'))
        )
        result, code = jev.decide(body, api_key="test-key-12345678", opener=opener)
        self.assertEqual(code, 2)
        self.assertEqual(result["error"]["kind"], "rejected")
        self.assertEqual(len(opener.requests), 1)
        self.assertEqual(result["fallback"], "main_llm")

    def test_missing_key_does_not_send(self):
        opener = FakeOpener()
        result, code = jev.decide(noul_body(), api_key="", opener=opener)
        self.assertEqual(code, 3)
        self.assertEqual(result["error"]["kind"], "no_api_key")
        self.assertEqual(opener.requests, [])
        self.assertEqual(result["fallback"], "main_llm")

    def test_escalate_sets_main_llm_fallback(self):
        body = noul_body()
        opener = FakeOpener(response_for(body, {"is_safe": 0.5}))
        result, code = jev.decide(body, api_key="test-key-12345678", opener=opener)
        self.assertEqual(code, 0)
        self.assertEqual(result["verdicts"]["is_safe"]["action"], "escalate")
        self.assertEqual(result["fallback"], "main_llm")


class AuditAndCliTests(unittest.TestCase):
    def test_audit_is_hash_only(self):
        body = noul_body(state={"secret": "sk-" + "q" * 24, "fact": "edit one file"})
        opener = FakeOpener(response_for(body, {"is_safe": 0.8}))
        result, code = jev.decide(body, api_key="test-key-12345678", opener=opener)
        self.assertEqual(code, 0)
        with tempfile.TemporaryDirectory() as tmp:
            audit_path = Path(tmp) / "nested" / "audit.jsonl"
            jev.write_audit(str(audit_path), result, "generic")
            text = audit_path.read_text(encoding="utf-8")
        record = json.loads(text.strip())
        self.assertEqual(record["request_sha256"], result["request_sha256"])
        self.assertEqual(record["verdicts"]["is_safe"]["action"], "yes")
        self.assertNotIn("sk-" + "q" * 24, text)
        self.assertNotIn("edit one file", text)
        self.assertNotIn("test-key-12345678", text)
        self.assertNotIn("state", record)

    def test_cli_dry_run_redacts_and_never_sends(self):
        body = noul_body(state={"password": "abcdefghijklmnopqrstuvwxyz"})
        with tempfile.TemporaryDirectory() as tmp:
            request_path = Path(tmp) / "request.json"
            request_path.write_text(json.dumps(body), encoding="utf-8")
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                code = jev.main(["--input", str(request_path), "--dry-run"])
        self.assertEqual(code, 0)
        payload = json.loads(out.getvalue())
        self.assertTrue(payload["dry_run"])
        self.assertNotIn("abcdefghijklmnopqrstuvwxyz", out.getvalue())
        self.assertIn("<REDACTED:", out.getvalue())

    def test_cli_missing_key_exits_3_and_reports_fallback(self):
        body = noul_body()
        with tempfile.TemporaryDirectory() as tmp:
            request_path = Path(tmp) / "request.json"
            request_path.write_text(json.dumps(body), encoding="utf-8")
            out = io.StringIO()
            with mock.patch.dict(os.environ, {}, clear=True):
                with contextlib.redirect_stdout(out):
                    code = jev.main(["--input", str(request_path)])
        self.assertEqual(code, 3)
        payload = json.loads(out.getvalue())
        self.assertEqual(payload["error"]["kind"], "no_api_key")
        self.assertEqual(payload["fallback"], "main_llm")

    def test_cli_dangerous_invalid_json_has_fail_closed_decision(self):
        with tempfile.TemporaryDirectory() as tmp:
            request_path = Path(tmp) / "bad.json"
            request_path.write_text("{not json", encoding="utf-8")
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                code = jev.main(["--input", str(request_path), "--profile", "dangerous"])
        self.assertEqual(code, 2)
        payload = json.loads(out.getvalue())
        self.assertEqual(payload["decision"]["verdict"], "confirm")
        self.assertFalse(payload["decision"]["authorizes"])
        self.assertTrue(payload["decision"]["requires_confirmation"])

    def test_cli_dangerous_missing_safe_is_invalid(self):
        body = {"state": "x", "questions": {"q": {"type": "noul"}}}
        with tempfile.TemporaryDirectory() as tmp:
            request_path = Path(tmp) / "request.json"
            request_path.write_text(json.dumps(body), encoding="utf-8")
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                code = jev.main(["--input", str(request_path), "--profile", "dangerous"])
        self.assertEqual(code, 2)
        payload = json.loads(out.getvalue())
        self.assertFalse(payload["ok"])
        self.assertEqual(payload["decision"]["verdict"], "confirm")
        self.assertFalse(payload["decision"]["authorizes"])


if __name__ == "__main__":
    unittest.main()
