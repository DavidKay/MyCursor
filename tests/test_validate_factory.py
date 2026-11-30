import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import yaml


CLI = Path(__file__).resolve().parents[1] / "scripts" / "validate_factory.py"


class FactoryValidatorTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.workspace = Path(directory.name)
        self.repo = self.workspace / "other product"
        self.config_path = self.repo / ".factory" / "factory.yaml"
        self.config_path.parent.mkdir(parents=True)
        (self.repo / "README.md").write_text("# Other product\n", encoding="utf-8")
        (self.repo / "checks").mkdir()
        self.config = {
            "schema_version": 1,
            "status": "commissioned",
            "profile": "production",
            "domain": {"specification": "README.md", "architecture": None},
            "policies": [],
            "standards": [],
            "processes": [],
            "templates": [],
            "verification": {
                "checks": [{"id": "verify", "argv": ["unavailable-program"], "cwd": "checks", "required": True}],
                "independent_review": True,
            },
            "execution": {"max_rework_attempts": 2},
            "delivery": {
                "allow_branch": True,
                "allow_commit": True,
                "allow_push": True,
                "allow_draft_pr": True,
                "auto_merge": False,
            },
        }

    def run_cli(self, repo=None):
        return subprocess.run(
            [sys.executable, str(CLI), str(self.repo if repo is None else repo)],
            cwd=self.workspace,
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=10,
        )

    def validate(self, source=None):
        text = yaml.safe_dump(self.config, sort_keys=False) if source is None else source
        self.config_path.write_text(text, encoding="utf-8")
        return self.run_cli()

    def assert_invalid(self, result, *fields):
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertNotIn("Traceback", result.stderr)
        for field in fields:
            self.assertIn(field, result.stderr)

    def test_commissioned_config_validates_without_running_checks(self):
        marker = self.repo / "check-ran"
        self.config["verification"]["checks"][0]["argv"] = [
            sys.executable, "-c", f"open({str(marker)!r}, 'w').close()",
        ]
        result = self.validate()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("structurally valid", result.stdout)
        self.assertIn("commissioned", result.stdout)
        self.assertIn("readiness", result.stdout)
        self.assertFalse(marker.exists())

    def test_optional_patterns_accept_valid_references_and_reject_invalid_values(self):
        # Existing configurations without patterns remain valid.
        self.assertEqual(self.validate().returncode, 0)
        for value in ([], ["README.md"]):
            with self.subTest(value=value):
                self.config["patterns"] = value
                self.assertEqual(self.validate().returncode, 0)
        for value, field in (("README.md", "patterns"), (None, "patterns"),
                             (["missing.md"], "patterns[0]"), (["../outside.md"], "patterns[0]"),
                             ([False], "patterns[0]")):
            with self.subTest(value=value):
                self.config["patterns"] = value
                self.assert_invalid(self.validate(), field)

    def test_draft_with_no_checks_is_structurally_valid(self):
        self.config["status"] = "draft"
        self.config["verification"]["checks"] = []
        result = self.validate()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("draft", result.stdout)
        self.assertIn("readiness", result.stdout)
        self.assertIn("verification.checks", result.stderr)

    def test_commissioned_config_surfaces_policy_gap_without_claiming_readiness(self):
        self.config["verification"]["checks"] = []
        result = self.validate()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("owner", result.stderr)
        self.assertIn("verification.checks", result.stderr)
        self.assertIn("readiness", result.stdout)

        self.config["verification"]["checks"] = [
            {"id": "optional", "argv": ["optional-check"], "cwd": ".", "required": False}
        ]
        result = self.validate()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("required executable check", result.stderr)

    def test_malformed_yaml_duplicate_keys_and_unknown_fields(self):
        self.assert_invalid(self.validate("schema_version: ["), "YAML")
        good = yaml.safe_dump(self.config, sort_keys=False)
        for source, field in (
            (good + "schema_version: 1\n", "schema_version"),
            (good.replace("  independent_review: true", "  independent_review: true\n  independent_review: false"), "independent_review"),
            (good + "future_setting: true\n", "future_setting"),
            ("[]\n", "mapping"),
        ):
            with self.subTest(field=field):
                self.assert_invalid(self.validate(source), field)

    def test_invalid_explicit_scalars_report_their_yaml_location(self):
        for scalar in ("!!int ''", "!!float ''", "!!bool maybe", "!!timestamp nope"):
            with self.subTest(scalar=scalar):
                result = self.validate(f"schema_version: {scalar}\n")
                self.assert_invalid(result, "invalid YAML", "line 1", scalar.split()[0][2:])

    def test_explicit_null_rejects_junk_and_accepts_null(self):
        source = yaml.safe_dump(self.config, sort_keys=False)
        invalid = source.replace("architecture: null", "architecture: !!null bogus")
        self.assert_invalid(self.validate(invalid), "invalid YAML", "null")

        valid = source.replace("architecture: null", "architecture: !!null ''")
        result = self.validate(valid)
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_wrong_types_values_and_missing_fields(self):
        self.config["schema_version"] = True
        self.config["status"] = "approved"
        self.config["profile"] = "unknown"
        del self.config["domain"]["specification"]
        self.config["policies"] = "policy.md"
        self.config["execution"]["max_rework_attempts"] = False
        self.config["verification"]["checks"][0]["required"] = "true"
        self.assert_invalid(
            self.validate(), "schema_version", "status", "profile", "domain.specification",
            "policies", "max_rework_attempts", "verification.checks[0].required",
        )

    def test_rejects_unsupported_version_and_invalid_budgets(self):
        self.config["schema_version"] = 2
        for value in (-1, 1.5, "2"):
            with self.subTest(value=value):
                self.config["execution"]["max_rework_attempts"] = value
                self.assert_invalid(self.validate(), "schema_version", "max_rework_attempts")

    def test_risk_based_review_policy_and_invalid_values(self):
        for profile in ("production", "high-risk"):
            self.config["profile"] = profile
            self.config["verification"]["independent_review"] = "risk-based"
            result = self.validate()
            self.assertEqual(result.returncode, 0, result.stderr)
        for value in ("sometimes", 1, None):
            self.config["verification"]["independent_review"] = value
            self.assert_invalid(self.validate(), "independent_review")

    def test_rejects_invalid_authority(self):
        self.config["delivery"].update(allow_push=False, auto_merge=True)
        self.config["profile"] = "high-risk"
        self.config["verification"]["independent_review"] = False
        self.assert_invalid(self.validate(), "allow_draft_pr", "allow_push", "auto_merge", "independent_review")

    def test_rejects_duplicate_ids_and_invalid_argv(self):
        checks = self.config["verification"]["checks"]
        for bad_argv in ("shell command", [], [False], ["  "], ["python", 3], ["python", "has\0nul"]):
            with self.subTest(argv=bad_argv):
                checks[0]["argv"] = bad_argv
                checks[:] = [checks[0], {"id": "verify", "argv": ["check"], "cwd": ".", "required": False}]
                self.assert_invalid(self.validate(), "duplicate", "argv")

    def test_checks_reference_paths_and_working_directory(self):
        for relative in ("missing.md", "checks", "../outside.md", r"checks\..\README.md",
                         "/etc/passwd", r"C:\example\README.md", "C:README.md", r"\\server\share\README.md"):
            with self.subTest(reference=relative):
                self.config["domain"]["specification"] = relative
                self.config["verification"]["checks"][0]["cwd"] = "README.md"
                self.assert_invalid(self.validate(), "domain.specification", "verification.checks[0].cwd")

    def test_resolves_internal_links_and_rejects_escaping_links(self):
        inside = self.repo / "checks"
        outside = self.workspace / "other product outside"
        outside.mkdir()
        (outside / "README.md").write_text("# Outside\n", encoding="utf-8")
        try:
            self.make_directory_link(self.repo / "linked-inside", inside)
            self.make_directory_link(self.repo / "linked-outside", outside)
        except OSError as error:
            self.skipTest(f"Directory links unavailable: {error}")
        self.config["verification"]["checks"][0]["cwd"] = "linked-inside"
        result = self.validate()
        self.assertEqual(result.returncode, 0, result.stderr)

        self.config["verification"]["checks"][0]["cwd"] = "linked-outside"
        self.config["templates"] = ["linked-outside/README.md"]
        self.assert_invalid(self.validate(), "outside", "templates[0]", "verification.checks[0].cwd")

    def test_config_location_itself_cannot_escape_repository(self):
        self.config_path.parent.rmdir()
        outside = self.workspace / "external-config"
        outside.mkdir()
        (outside / "factory.yaml").write_text(yaml.safe_dump(self.config), encoding="utf-8")
        try:
            self.make_directory_link(self.config_path.parent, outside)
        except OSError as error:
            self.skipTest(f"Directory links unavailable: {error}")
        self.assert_invalid(self.run_cli(), ".factory/factory.yaml", "outside")

    def test_invalid_repository_and_missing_config(self):
        self.assert_invalid(self.run_cli(), ".factory/factory.yaml")
        self.assert_invalid(self.run_cli(self.workspace / "missing"), "repository")

    @staticmethod
    def make_directory_link(link, target):
        if sys.platform == "win32":
            import _winapi

            _winapi.CreateJunction(str(target), str(link))
        else:
            link.symlink_to(target, target_is_directory=True)


if __name__ == "__main__":
    unittest.main()
