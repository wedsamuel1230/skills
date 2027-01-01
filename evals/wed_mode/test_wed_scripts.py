#!/usr/bin/env python3
"""Deterministic stdlib-only tests for the Wed Mode scripts.

Covers scripts/wed_config.py, scripts/wed_bootstrap.py and
scripts/eval_regressions.py. Uses tempfile fixtures only; no network and no
writes into the repository.
"""

from __future__ import annotations

import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path
from typing import Any, Dict, List, Tuple
from unittest import mock

ROOT = Path(__file__).resolve().parents[2]
SCRIPTS = ROOT / "scripts"
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

import eval_regressions  # noqa: E402
import wed_bootstrap  # noqa: E402
import wed_config  # noqa: E402

LIGHT_BLOCK = """# wed-mode bootstrap (light)
Read `references/principles/index.md` first.
Pick one playbook: generic.
Classify level: L1 build+verify; L2 grill->plan->build->verify; L3 full pipeline + plan gate.
Dangerous operations need exact-item confirmation.
"""
OUTSIDE_MARKER = "FULL WORKFLOW DETAIL: never injected at session start."


def run_cli(module: Any, argv: List[str]) -> Tuple[int, str, str]:
    stdout = io.StringIO()
    stderr = io.StringIO()
    with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
        code = module.main(argv)
    return code, stdout.getvalue(), stderr.getvalue()


class WedConfigTests(unittest.TestCase):
    def test_default_config_and_template_valid(self) -> None:
        self.assertEqual(wed_config.validate_config(wed_config.default_config()), [])
        template = wed_config.load_config(ROOT / "templates" / "wed-config.json")
        self.assertEqual(wed_config.validate_config(template), [])
        self.assertEqual(template, wed_config.default_config())

    def test_load_config_roundtrip_and_invalid_json(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "wed-config.json"
            path.write_text(json.dumps(wed_config.default_config()), encoding="utf-8")
            self.assertEqual(wed_config.load_config(path), wed_config.default_config())
            bad = Path(tmp) / "bad.json"
            bad.write_text("{not json", encoding="utf-8")
            with self.assertRaises(ValueError):
                wed_config.load_config(bad)
            with self.assertRaises(ValueError):
                wed_config.load_config(Path(tmp) / "missing.json")

    def test_rejects_secret_values(self) -> None:
        secret_values = [
            "sk-" + "a" * 24,
            "ghp_" + "b" * 24,
            "AKIA" + "C" * 16,
            "password=supersecret123",
            "-----BEGIN RSA PRIVATE KEY-----",
        ]
        for secret in secret_values:
            config = wed_config.default_config()
            config["tracker"] = secret
            problems = wed_config.validate_config(config)
            self.assertTrue(problems, f"secret accepted: {secret}")
            self.assertTrue(
                any("secret-looking" in problem for problem in problems),
                problems,
            )

    def test_rejects_placeholder_model_slugs(self) -> None:
        for placeholder in ("<model>", "TBD", "todo", "placeholder-model", "your-model", ""):
            config = wed_config.default_config()
            config["model_roles"]["code"] = placeholder
            problems = wed_config.validate_config(config)
            self.assertTrue(
                any("model_roles.code" in problem for problem in problems),
                (placeholder, problems),
            )

    def test_rejects_bad_dangerous_boundaries(self) -> None:
        duplicate = wed_config.default_config()
        duplicate["dangerous_boundaries"] = ["push", "push"]
        self.assertTrue(
            any("duplicate" in problem for problem in wed_config.validate_config(duplicate))
        )
        case_duplicate = wed_config.default_config()
        case_duplicate["dangerous_boundaries"] = ["Push", "push"]
        self.assertTrue(
            any("duplicate" in problem for problem in wed_config.validate_config(case_duplicate))
        )
        blank = wed_config.default_config()
        blank["dangerous_boundaries"] = ["push", "   "]
        self.assertTrue(
            any("dangerous_boundaries[1]" in problem for problem in wed_config.validate_config(blank))
        )
        not_list = wed_config.default_config()
        not_list["dangerous_boundaries"] = "push"
        self.assertTrue(wed_config.validate_config(not_list))

    def test_jev_auto_requires_approval_when_enabled(self) -> None:
        config = wed_config.default_config()
        config["jev_auto"]["enabled"] = True
        problems = wed_config.validate_config(config)
        for field in ("approved_by", "approved_at", "evidence"):
            self.assertTrue(
                any(f"jev_auto.{field}" in problem for problem in problems),
                (field, problems),
            )
        config["jev_auto"].update(
            {
                "approved_by": "Wed",
                "approved_at": "2027-01-01",
                "evidence": "evals/results-jev-shadow-2027-01-01.json",
            }
        )
        self.assertEqual(wed_config.validate_config(config), [])

        bad_scope = wed_config.default_config()
        bad_scope["jev_auto"]["scope"] = ["playbook_pick", "dangerous"]
        self.assertTrue(
            any("unsupported scope" in problem for problem in wed_config.validate_config(bad_scope))
        )
        bad_date = json.loads(json.dumps(config))
        bad_date["jev_auto"]["approved_at"] = "01/01/2027"
        self.assertTrue(
            any("YYYY-MM-DD" in problem for problem in wed_config.validate_config(bad_date))
        )
        repo_config = wed_config.load_config(ROOT / "docs" / "agents" / "wed-config.json")
        self.assertEqual(wed_config.validate_config(repo_config), [])
        self.assertTrue(repo_config["jev_auto"]["enabled"])
        self.assertEqual(
            repo_config["jev_auto"]["evidence"],
            "evals/results-jev-shadow-2027-01-01.json",
        )

    def test_rejects_missing_and_invalid_fields(self) -> None:
        self.assertTrue(wed_config.validate_config([]))
        for field in ("version", "tracker", "labels", "docs", "model_roles", "dangerous_boundaries"):
            config = wed_config.default_config()
            del config[field]
            self.assertTrue(wed_config.validate_config(config), field)
        bad_version = wed_config.default_config()
        bad_version["version"] = 2
        self.assertTrue(wed_config.validate_config(bad_version))
        missing_doc = wed_config.default_config()
        del missing_doc["docs"]["adr"]
        self.assertTrue(wed_config.validate_config(missing_doc))
        missing_role = wed_config.default_config()
        del missing_role["model_roles"]["review"]
        self.assertTrue(wed_config.validate_config(missing_role))

    def test_cli_show_defaults_validate_and_write_template(self) -> None:
        code, stdout, _ = run_cli(wed_config, ["--show-defaults"])
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(stdout), wed_config.default_config())

        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            target = tmp_path / "nested" / "wed-config.json"
            code, _, _ = run_cli(wed_config, ["--write-template", str(target)])
            self.assertEqual(code, 0)
            self.assertTrue(target.is_file())
            self.assertEqual(
                wed_config.validate_config(wed_config.load_config(target)), []
            )
            code, _, stderr = run_cli(wed_config, ["--write-template", str(target)])
            self.assertEqual(code, 1)
            self.assertIn("--force", stderr)
            code, _, _ = run_cli(
                wed_config, ["--write-template", str(target), "--force"]
            )
            self.assertEqual(code, 0)

            code, stdout, _ = run_cli(wed_config, ["--validate", str(target)])
            self.assertEqual(code, 0)
            self.assertIn("OK", stdout)

            bad = tmp_path / "bad-config.json"
            data = wed_config.default_config()
            data["dangerous_boundaries"] = ["push", "push"]
            bad.write_text(json.dumps(data), encoding="utf-8")
            code, _, stderr = run_cli(wed_config, ["--validate", str(bad)])
            self.assertEqual(code, 1)
            self.assertIn("duplicate", stderr)

            code, _, stderr = run_cli(
                wed_config, ["--validate", str(tmp_path / "missing.json")]
            )
            self.assertEqual(code, 1)
            self.assertIn("ERROR", stderr)


class WedBootstrapTests(unittest.TestCase):
    def make_tree(self, base: Path, *, marked: bool = True) -> Path:
        skill_root = base / "packs" / "wed-mode" / "skills" / "wed-mode"
        principles = skill_root / "references" / "principles"
        principles.mkdir(parents=True)
        (principles / "index.md").write_text(
            "# Wed Mode Principles\n\n## Read order\n\n## Levels (L1/L2/L3)\n",
            encoding="utf-8",
        )
        if marked:
            body = (
                "Hook notes outside the block.\n"
                f"{wed_bootstrap.START_MARKER}\n{LIGHT_BLOCK}{wed_bootstrap.END_MARKER}\n"
                f"{OUTSIDE_MARKER}\n"
            )
        else:
            body = LIGHT_BLOCK
        (skill_root / "references" / "bootstrap.md").write_text(body, encoding="utf-8")
        return skill_root

    def test_default_output_is_light_block_only(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            skill_root = self.make_tree(Path(tmp))
            code, stdout, _ = run_cli(
                wed_bootstrap, ["--root", str(skill_root)]
            )
            self.assertEqual(code, 0)
            self.assertEqual(stdout.strip(), LIGHT_BLOCK.strip())
            self.assertLessEqual(len(stdout.strip()), 1600)
            self.assertIn("wed-mode", stdout.lower())
            self.assertIn("principles", stdout)
            for token in ("L1", "L2", "L3"):
                self.assertIn(token, stdout)
            self.assertNotIn(OUTSIDE_MARKER, stdout)
            self.assertFalse((skill_root / "bootstrap.out").exists())

    def test_markerless_bootstrap_is_trimmed_block(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            skill_root = self.make_tree(Path(tmp), marked=False)
            code, stdout, _ = run_cli(wed_bootstrap, ["--root", str(skill_root), "--check"])
            self.assertEqual(code, 0)
            self.assertIn("OK", stdout)

    def test_detects_kit_and_payload_layouts(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            self.make_tree(base)
            with mock.patch.object(wed_bootstrap, "REPO_ROOT", base):
                self.assertEqual(
                    wed_bootstrap.find_skill_root(),
                    base / "packs" / "wed-mode" / "skills" / "wed-mode",
                )
            payload_root = base / "payload"
            payload_skill = payload_root / ".agents" / "skills" / "wed-mode"
            (payload_skill / "references" / "principles").mkdir(parents=True)
            (payload_skill / "references" / "principles" / "index.md").write_text(
                "# index\n", encoding="utf-8"
            )
            (payload_skill / "references" / "bootstrap.md").write_text(
                LIGHT_BLOCK, encoding="utf-8"
            )
            with mock.patch.object(wed_bootstrap, "REPO_ROOT", payload_root):
                block, bootstrap_path, _ = wed_bootstrap.build_bootstrap()
                self.assertEqual(block.strip(), LIGHT_BLOCK.strip())
                self.assertEqual(bootstrap_path, payload_skill / "references" / "bootstrap.md")

    def test_check_fails_when_files_missing(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            skill_root = self.make_tree(Path(tmp))
            (skill_root / "references" / "principles" / "index.md").unlink()
            code, _, stderr = run_cli(wed_bootstrap, ["--root", str(skill_root), "--check"])
            self.assertEqual(code, 1)
            self.assertIn("index", stderr.lower())

        with tempfile.TemporaryDirectory() as tmp:
            skill_root = self.make_tree(Path(tmp))
            (skill_root / "references" / "bootstrap.md").unlink()
            code, _, stderr = run_cli(wed_bootstrap, ["--root", str(skill_root), "--check"])
            self.assertEqual(code, 1)
            self.assertIn("bootstrap.md", stderr)

        with tempfile.TemporaryDirectory() as tmp:
            code, _, stderr = run_cli(
                wed_bootstrap, ["--repo-root", tmp, "--check"]
            )
            self.assertEqual(code, 1)
            self.assertIn("ERROR", stderr)

    def test_check_fails_on_overlong_block(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            skill_root = self.make_tree(Path(tmp))
            huge = LIGHT_BLOCK + ("x" * 1700)
            (skill_root / "references" / "bootstrap.md").write_text(
                f"{wed_bootstrap.START_MARKER}\n{huge}{wed_bootstrap.END_MARKER}\n",
                encoding="utf-8",
            )
            code, _, stderr = run_cli(wed_bootstrap, ["--root", str(skill_root), "--check"])
            self.assertEqual(code, 1)
            self.assertIn("1600", stderr)
            code, stdout, _ = run_cli(wed_bootstrap, ["--root", str(skill_root)])
            self.assertEqual(code, 1)
            self.assertEqual(stdout, "")

    def test_check_fails_on_missing_tokens(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            skill_root = self.make_tree(Path(tmp))
            (skill_root / "references" / "bootstrap.md").write_text(
                "wed-mode principles only\n", encoding="utf-8"
            )
            code, _, stderr = run_cli(wed_bootstrap, ["--root", str(skill_root), "--check"])
            self.assertEqual(code, 1)
            self.assertIn("token", stderr)

    def test_write_writes_block_to_requested_path(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            skill_root = self.make_tree(Path(tmp))
            out = Path(tmp) / "out" / "block.md"
            code, _, _ = run_cli(
                wed_bootstrap, ["--root", str(skill_root), "--write", str(out)]
            )
            self.assertEqual(code, 0)
            self.assertEqual(out.read_text(encoding="utf-8"), LIGHT_BLOCK.strip() + "\n")


class EvalRegressionsTests(unittest.TestCase):
    def valid_case(self, case_id: str = "case-1", check: Any = None) -> Dict[str, Any]:
        return {
            "id": case_id,
            "error": "old error",
            "category": "config",
            "rule": "invariant",
            "catching_test": "evals/wed_mode/test_wed_scripts.py::Test::test",
            "check": check if check is not None else ["{python}", "-c", "print('ok')"],
            "fails_on_old_bug": "old code did not enforce the invariant",
        }

    def valid_doc(self, cases: List[Dict[str, Any]]) -> Dict[str, Any]:
        return {"version": 1, "cases": cases}

    def test_repo_regressions_valid_and_template_valid(self) -> None:
        repo_data = eval_regressions.load_cases(ROOT / "evals" / "regressions.json")
        self.assertEqual(eval_regressions.validate_cases(repo_data), [])
        template = json.loads(
            (ROOT / "templates" / "regression-case.json").read_text(encoding="utf-8")
        )
        self.assertEqual(eval_regressions.validate_cases(template), [])

    def test_validator_rejects_bad_cases(self) -> None:
        self.assertTrue(eval_regressions.validate_cases([]))
        self.assertTrue(eval_regressions.validate_cases({"version": 2, "cases": [self.valid_case()]}))
        self.assertTrue(eval_regressions.validate_cases({"version": 1, "cases": []}))
        self.assertTrue(eval_regressions.validate_cases({"version": 1}))
        self.assertTrue(eval_regressions.validate_cases({"version": 1, "cases": "nope"}))

        duplicate = self.valid_doc([self.valid_case("dup"), self.valid_case("dup")])
        self.assertTrue(
            any("duplicate" in problem for problem in eval_regressions.validate_cases(duplicate))
        )

        for field in ("id", "error", "category", "rule", "catching_test", "fails_on_old_bug"):
            case = self.valid_case()
            case[field] = "   "
            errors = eval_regressions.validate_cases(self.valid_doc([case]))
            self.assertTrue(any(field in problem for problem in errors), (field, errors))

        no_placeholder = self.valid_case(check=["python", "-c", "pass"])
        errors = eval_regressions.validate_cases(self.valid_doc([no_placeholder]))
        self.assertTrue(any("{python}" in problem for problem in errors), errors)

        empty_check = self.valid_case(check=[])
        self.assertTrue(eval_regressions.validate_cases(self.valid_doc([empty_check])))

        non_list_check = self.valid_case(check="{python} -c pass")
        self.assertTrue(eval_regressions.validate_cases(self.valid_doc([non_list_check])))

        blank_token = self.valid_case(check=["{python}", "  "])
        self.assertTrue(eval_regressions.validate_cases(self.valid_doc([blank_token])))

    def test_check_cli_exit_codes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            good = tmp_path / "good.json"
            good.write_text(json.dumps(self.valid_doc([self.valid_case()])), encoding="utf-8")
            code, stdout, _ = run_cli(eval_regressions, ["--check", "--path", str(good)])
            self.assertEqual(code, 0)
            self.assertIn("OK", stdout)

            bad = tmp_path / "bad.json"
            bad.write_text(json.dumps({"version": 1, "cases": []}), encoding="utf-8")
            code, _, stderr = run_cli(eval_regressions, ["--check", "--path", str(bad)])
            self.assertEqual(code, 1)
            self.assertIn("ERROR", stderr)

            code, _, stderr = run_cli(
                eval_regressions, ["--check", "--path", str(tmp_path / "missing.json")]
            )
            self.assertEqual(code, 1)
            self.assertIn("ERROR", stderr)

    def test_run_reports_pass_and_fail_and_exit_code(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            passing = tmp_path / "passing.json"
            passing.write_text(
                json.dumps(
                    self.valid_doc(
                        [
                            self.valid_case(
                                "pass-case",
                                ["{python}", "-c", "print('hello from check')"],
                            )
                        ]
                    )
                ),
                encoding="utf-8",
            )
            code, stdout, _ = run_cli(eval_regressions, ["--run", "--path", str(passing)])
            self.assertEqual(code, 0)
            self.assertIn("PASS pass-case", stdout)
            self.assertIn("1/1", stdout)

            failing = tmp_path / "failing.json"
            failing.write_text(
                json.dumps(
                    self.valid_doc(
                        [
                            self.valid_case(
                                "pass-case",
                                ["{python}", "-c", "print('hello')"],
                            ),
                            self.valid_case(
                                "fail-case",
                                [
                                    "{python}",
                                    "-c",
                                    "import sys; print('boom', file=sys.stderr); sys.exit(3)",
                                ],
                            ),
                        ]
                    )
                ),
                encoding="utf-8",
            )
            code, stdout, _ = run_cli(eval_regressions, ["--run", "--path", str(failing)])
            self.assertEqual(code, 1)
            self.assertIn("PASS pass-case", stdout)
            self.assertIn("FAIL fail-case", stdout)
            self.assertIn("1/2", stdout)
            self.assertIn("boom", stdout)

    def test_run_validates_before_executing(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            marker = tmp_path / "marker.txt"
            code = "import pathlib; pathlib.Path({!r}).write_text('ran', encoding='utf-8')".format(
                str(marker)
            )
            bad = tmp_path / "bad.json"
            bad.write_text(
                json.dumps(
                    {
                        "version": 1,
                        "cases": [
                            self.valid_case("bad", ["{python}", "-c", code, "python"])
                        ],
                    }
                ),
                encoding="utf-8",
            )
            # Add an invalid case so the whole file fails validation.
            data = json.loads(bad.read_text(encoding="utf-8"))
            data["cases"].append(self.valid_case("missing-check", ["{python}", "-c", "pass"]))
            data["cases"][1]["catching_test"] = ""
            bad.write_text(json.dumps(data), encoding="utf-8")
            code_result, _, stderr = run_cli(
                eval_regressions, ["--run", "--path", str(bad)]
            )
            self.assertEqual(code_result, 1)
            self.assertIn("ERROR", stderr)
            self.assertFalse(marker.exists())


if __name__ == "__main__":
    unittest.main()
