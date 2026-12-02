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
        self.repo = self.workspace / "product"
        self.config_path = self.repo / ".factory" / "factory.yaml"
        files = {
            "README.md": "# Product\n",
            ".factory/policies/engineering.md": "ENG-004 no nullable\n",
            ".factory/standards/verification.md": "VER-001\n",
            ".github/workflows/build.yml": "name: build\n",
            "docs/dor.md": "ready\n",
            "checks/.keep": "",
        }
        for name, text in files.items():
            path = self.repo / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
        self.config = {
            "status": "commissioned",
            "profile": "production",
            "domain": {"specification": "README.md", "architecture": None},
            "policies": [".factory/policies/engineering.md"],
            "standards": [".factory/standards/verification.md"],
            "processes": [],
            "templates": [],
            "patterns": [],
            "verification": {
                "checks": [{"id": "verify", "argv": ["unavailable-program"], "cwd": "checks", "required": True}],
                "ci_checks": [
                    {"name": "build", "required": True, "source": "github-check-run", "app_id": 123, "workflow": ".github/workflows/build.yml"},
                    {"name": "lint", "required": True, "source": "github-check-run", "app_id": 456, "workflow": None},
                ],
                "ci_checks_reason": None,
                "independent_review": "risk-based",
            },
            "risk": {
                "default_class": "standard",
                "path_rules": [{"id": "docs", "class": "lightweight", "globs": ["docs/**"]}],
                "override_by": ["some-login"],
            },
            "intake": {
                "tracker": "linear", "reason": None, "scope": "TEAM", "id_template": "TEAM-{n}",
                "risk_labels": {"lightweight": "r-low", "standard": "r-mid", "high-risk": "r-high"},
                "definition_of_ready": None, "link_back": ["pr_link_comment"], "status_names": None,
                "notify": {"kind": "none", "target": None},
            },
            "harnesses": {
                "verifier_preference": ["cli-process", "subagent"], "cli": ["codex"], "ci_job": None,
                "independence_floor": {"lightweight": "none", "standard": "subagent", "high-risk": "cli-process"},
                "verifier_count": {"lightweight": 0, "standard": 1, "high-risk": 3},
            },
            "acceptance_tests": {"separate_author": "requested", "paths": ["tests/**"], "reason": None},
            "execution": {
                "max_rework_attempts": 2,
                "ci_wait": {"mode": "event", "poll_interval_seconds": 300, "max_wait_seconds": 5400},
            },
            "delivery": {
                "allow_branch": True, "allow_commit": True, "allow_push": True,
                "allow_draft_pr": True, "auto_merge": False,
            },
            "proven": {
                "state": "unproven", "last_run_date": None, "run_ref": None, "base_sha": None,
                "max_age_days": 90,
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

    def test_patterns_accept_valid_references_and_reject_invalid_values(self):
        del self.config["patterns"]
        self.assert_invalid(self.validate(), "patterns", "required field is missing")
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
        self.config["verification"].update(ci_checks=[], ci_checks_reason="no CI")
        result = self.validate()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("draft", result.stdout)
        self.assertIn("readiness", result.stdout)
        self.assertIn("verification.checks", result.stderr)

    def test_commissioned_config_surfaces_policy_gap_without_claiming_readiness(self):
        self.config["verification"]["checks"] = []
        self.config["verification"].update(ci_checks=[], ci_checks_reason="no CI")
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
        self.assert_invalid(self.validate("status: ["), "YAML")
        good = yaml.safe_dump(self.config, sort_keys=False)
        for source, field in (
            (good + "status: draft\n", "status"),
            (good.replace("  independent_review: risk-based", "  independent_review: risk-based\n  independent_review: false"), "independent_review"),
            (good + "future_setting: true\n", "future_setting"),
            ("[]\n", "mapping"),
        ):
            with self.subTest(field=field):
                self.assert_invalid(self.validate(source), field)

    def test_invalid_explicit_scalars_report_their_yaml_location(self):
        for scalar in ("!!int ''", "!!float ''", "!!bool maybe", "!!timestamp nope"):
            with self.subTest(scalar=scalar):
                result = self.validate(f"status: {scalar}\n")
                self.assert_invalid(result, "invalid YAML", "line 1", scalar.split()[0][2:])

    def test_explicit_null_rejects_junk_and_accepts_null(self):
        source = yaml.safe_dump(self.config, sort_keys=False)
        invalid = source.replace("architecture: null", "architecture: !!null bogus")
        self.assert_invalid(self.validate(invalid), "invalid YAML", "null")

        valid = source.replace("architecture: null", "architecture: !!null ''")
        result = self.validate(valid)
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_wrong_types_values_and_missing_fields(self):
        self.config["status"] = "approved"
        self.config["profile"] = "unknown"
        del self.config["domain"]["specification"]
        self.config["policies"] = "policy.md"
        self.config["execution"]["max_rework_attempts"] = False
        self.config["verification"]["checks"][0]["required"] = "true"
        self.assert_invalid(
            self.validate(), "status", "profile", "domain.specification",
            "policies", "max_rework_attempts", "verification.checks[0].required",
        )

    def test_rejects_invalid_budgets(self):
        for value in (-1, 1.5, "2"):
            with self.subTest(value=value):
                self.config["execution"]["max_rework_attempts"] = value
                self.assert_invalid(self.validate(), "max_rework_attempts")

    def test_risk_based_review_policy_and_invalid_values(self):
        for profile in ("production", "high-risk"):
            self.config["profile"] = profile
            self.config["harnesses"]["independence_floor"]["lightweight"] = "subagent"
            self.config["harnesses"]["verifier_count"]["lightweight"] = 1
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
        # The fixture includes policy documents under .factory; relocate the tree.
        import shutil
        shutil.rmtree(self.config_path.parent)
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


    def mutated(self, mutate):
        mutate(self.config)
        return self.validate()

    def test_config_without_runner_does_not_execute_checks(self):
        marker = self.repo / "check-ran"
        self.config["verification"]["checks"][0]["argv"] = [
            sys.executable, "-c", f"open({str(marker)!r}, 'w').close()",
        ]
        result = self.validate()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("structurally valid", result.stdout)
        self.assertFalse(marker.exists())
        self.assertFalse((self.repo / ".factory/enforce").exists())

    def test_validation_commands_are_tool_agnostic(self):
        self.config["verification"]["checks"] = [
            {"id": "native", "argv": ["dotnet", "test"], "cwd": ".", "required": True},
            {"id": "custom", "argv": ["python", "checks/verify.py"], "cwd": ".", "required": False},
            {"id": "shell", "argv": ["pwsh", "-File", "checks/verify.ps1"], "cwd": ".", "required": True},
        ]
        result = self.validate()
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_retired_enforcement_section_is_not_silently_ignored(self):
        self.config["enforcement"] = {"rules": []}
        self.assert_invalid(self.validate(), "unknown field 'enforcement'")

    def test_ci_only_validation_contract_is_structurally_valid(self):
        self.config["verification"]["checks"] = []
        result = self.validate()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("structurally valid", result.stdout)
        self.assertNotIn("empty commissioned configuration", result.stderr)

    def test_no_required_local_or_ci_checks_warns(self):
        self.config["verification"]["checks"] = []
        for check in self.config["verification"]["ci_checks"]:
            check["required"] = False
        result = self.validate()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("empty commissioned configuration", result.stderr)

    def test_cli_preferences_validate_in_owner_order_without_probing(self):
        for order in (["claude", "codex", "cursor-agent"], ["cursor-agent", "claude"]):
            with self.subTest(order=order):
                self.config["harnesses"]["cli"] = order
                result = self.validate()
                self.assertEqual(result.returncode, 0, result.stderr)

    def test_version_field_is_not_supported(self):
        self.config["schema_version"] = 1
        self.assert_invalid(self.validate(), "unknown field 'schema_version'")

    def test_high_risk_review_even_when_optional_review_disabled(self):
        self.config["verification"]["independent_review"] = False
        self.assertEqual(self.validate().returncode, 0)
        self.config["harnesses"]["verifier_count"]["high-risk"] = 0
        self.assert_invalid(self.validate(), "verifier_count.high-risk")
        self.config["harnesses"]["verifier_count"]["high-risk"] = 1
        self.config["harnesses"]["independence_floor"]["high-risk"] = "none"
        self.assert_invalid(self.validate(), "independence_floor.high-risk")

    def test_ci_only_verifier_requires_matching_workflow_and_all_lenses(self):
        self.config["harnesses"].update(
            verifier_preference=["ci-job"], cli=[],
            ci_job={"workflow": ".github/workflows/build.yml", "check_name": "build",
                    "lenses": ["general", "security", "policy-architecture"]},
        )
        self.assertEqual(self.validate().returncode, 0)
        self.config["harnesses"]["ci_job"]["lenses"] = ["general"]
        self.assert_invalid(self.validate(), "harnesses.ci_job.lenses", "insufficient lenses for high-risk")
        self.config["harnesses"]["ci_job"]["lenses"] = ["general", "security", "policy-architecture"]
        self.config["verification"]["ci_checks"][0]["workflow"] = None
        self.assert_invalid(self.validate(), "must match the approved CI check workflow")

    def test_high_risk_profile_requires_all_classes_review(self):
        self.config["profile"] = "high-risk"
        self.assert_invalid(self.validate(), "independence_floor.lightweight", "verifier_count.lightweight")
        self.config["harnesses"]["independence_floor"]["lightweight"] = "subagent"
        self.config["harnesses"]["verifier_count"]["lightweight"] = 1
        self.assertEqual(self.validate().returncode, 0)

    def test_error_rules(self):
        def set_(path, value):
            def apply(config):
                node = config
                for key in path[:-1]:
                    node = node[key]
                node[path[-1]] = value
            return apply

        cases = {
            "V-GLOB": (set_(["risk", "path_rules", 0, "globs"], ["/abs"]), "risk.path_rules[0].globs[0]", "invalid glob: '/abs'"),
            "V-GLOB-dotdot": (set_(["acceptance_tests", "paths"], ["a/../b"]), "acceptance_tests.paths[0]", "invalid glob"),
            "V-GLOB-backslash": (set_(["acceptance_tests", "paths"], ["a\\b"]), "acceptance_tests.paths[0]", "invalid glob"),
            "V-CI-01": (lambda c: c["verification"]["ci_checks"].append(dict(c["verification"]["ci_checks"][0])), "verification.ci_checks[2].name", "duplicate CI check name 'build'"),
            "V-CI-02": (set_(["verification", "ci_checks", 0, "accept_conclusions"], ["skipped"]), "unknown field 'accept_conclusions'", "accept_conclusions"),
            "V-CI-02b": (set_(["verification", "ci_checks", 0, "app_id"], 0), "app_id", "expected a positive GitHub App ID"),
            "V-CI-02c": (set_(["verification", "ci_checks", 0, "workflow"], "missing.yml"), "workflow", "path does not exist"),
            "V-CI-03a": (set_(["verification", "ci_checks_reason"], "because"), "verification.ci_checks_reason", "must be null when ci_checks is not empty"),
            "V-CI-03b": (set_(["verification", "ci_checks_reason"], "-"), "verification.ci_checks_reason", "must be null when ci_checks is not empty"),
            "V-RISK-01": (set_(["risk", "path_rules", 0, "id"], " "), "risk.path_rules[0].id", "expected a unique non-blank id"),
            "V-RISK-02": (set_(["risk", "override_by"], ["has space"]), "risk.override_by[0]", "expected GitHub logins without whitespace"),
            "V-INT-01a": (set_(["intake", "tracker"], "none"), "intake.reason", "required when tracker is none"),
            "V-INT-01b": (lambda c: c["intake"].update(tracker="none", reason="no tracker"), "intake.scope", "must be null when tracker is none"),
            "V-INT-02a": (set_(["intake", "scope"], " "), "intake.scope", "required"),
            "V-INT-02b": (set_(["intake", "id_template"], "TEAM-{n}-{n}"), "intake.id_template", "must contain {n} exactly once"),
            "V-INT-03": (set_(["intake", "risk_labels"], {"lightweight": "x", "standard": "x", "high-risk": "y"}), "intake.risk_labels", "expected three distinct non-blank labels"),
            "V-INT-04a": (set_(["intake", "link_back"], ["status_transition"]), "intake.status_names", "required when status_transition is in link_back"),
            "V-INT-04b": (set_(["intake", "status_names"], {"in_progress": "a", "in_review": "b"}), "intake.status_names", "must be null unless status_transition is in link_back"),
            "V-INT-05a": (set_(["intake", "notify"], {"kind": "slack", "target": None}), "intake.notify.target", "required for slack"),
            "V-INT-05b": (set_(["intake", "notify"], {"kind": "none", "target": "#x"}), "intake.notify.target", "must be null when kind is none"),
            "V-HAR-01": (set_(["harnesses", "verifier_preference"], ["subagent", "subagent"]), "harnesses.verifier_preference", "expected a non-empty unique list of ci-job, cloud-agent, cli-process, subagent"),
            "V-HAR-02": (set_(["harnesses", "cli"], []), "harnesses.cli", "cli list must match cli-process preference"),
            "V-HAR-02b": (set_(["harnesses", "cli"], ["codex", "codex"]), "harnesses.cli", "cli identifiers must be unique"),
            "V-HAR-02c": (set_(["harnesses", "cli"], ["unknown-agent"]), "harnesses.cli", "supported identifiers"),
            "V-HAR-02d": (set_(["harnesses", "cli"], ["/opt/bin/codex"]), "harnesses.cli", "supported identifiers"),
            "V-HAR-02e": (set_(["harnesses", "cli"], [{"id": "codex"}]), "harnesses.cli", "supported identifiers"),
            "V-HAR-03": (set_(["harnesses", "ci_job"], {"workflow": ".github/workflows/build.yml", "check_name": "build", "lenses": ["general"]}), "harnesses.ci_job", "must be set only when ci-job is preferred"),
            "V-HAR-03b": (lambda c: c["harnesses"].update(verifier_preference=["ci-job", "subagent"], cli=[], ci_job={"workflow": ".github/workflows/build.yml", "check_name": "missing", "lenses": ["x"]}), "harnesses.ci_job.check_name", "must name a required entry in verification.ci_checks"),
            "V-HAR-04a": (set_(["harnesses", "independence_floor", "standard"], "none"), "harnesses.independence_floor.standard", "floor none not allowed because review is required for this class"),
            "V-HAR-04b": (lambda c: c.update(profile="high-risk"), "harnesses.independence_floor.lightweight", "floor none not allowed because review is required for this class"),
            "V-HAR-05": (set_(["harnesses", "independence_floor", "standard"], "ci-job"), "harnesses.independence_floor.standard", "no preferred harness meets the floor"),
            "V-HAR-06a": (set_(["harnesses", "verifier_count", "standard"], 0), "harnesses.verifier_count.standard", "must be at least 1 when review is required"),
            "V-HAR-06b": (set_(["harnesses", "verifier_count", "standard"], 4), "harnesses.verifier_count.standard", "expected 0 to 3"),
            "V-ACC-01a": (set_(["acceptance_tests"], {"separate_author": "not-applicable", "paths": ["x/**"], "reason": "r"}), "acceptance_tests", "paths must be empty and reason set when not-applicable"),
            "V-ACC-01b": (set_(["acceptance_tests", "paths"], []), "acceptance_tests", "paths required and reason must be null"),
            "V-EXE-01a": (set_(["execution", "ci_wait", "poll_interval_seconds"], 30), "execution.ci_wait.poll_interval_seconds", "out of range"),
            "V-EXE-01b": (set_(["execution", "ci_wait", "max_wait_seconds"], 100), "execution.ci_wait.max_wait_seconds", "out of range"),
            "V-PRV-01a": (set_(["proven", "state"], "proven"), "proven", "required when proven"),
            "V-PRV-01b": (set_(["proven", "run_ref"], "x"), "proven", "must be null when unproven"),
            "V-PRV-01c": (lambda c: c["proven"].update(state="proven", last_run_date="12/01/2026", run_ref="x", base_sha="a" * 40), "proven.last_run_date", "expected YYYY-MM-DD"),
            "V-PRV-01d": (lambda c: c["proven"].update(state="proven", last_run_date="2026-12-01", run_ref="x", base_sha="A" * 40), "proven.base_sha", "expected 40 lowercase hex"),
            "V-PRV-01e": (lambda c: (c.update(status="draft"), c["proven"].update(state="proven", last_run_date="2026-12-01", run_ref="x", base_sha="a" * 40)), "proven.state", "a draft cannot be proven"),
            "V-DEL-01": (set_(["delivery", "auto_merge"], True), "delivery.auto_merge", "must be false"),
        }
        for name, (mutate, field, message) in cases.items():
            with self.subTest(case=name):
                self.setUp()
                self.assert_invalid(self.mutated(mutate), field, message)

    def test_ci_checks_empty_requires_reason(self):
        self.config["verification"]["ci_checks"] = []
        self.assert_invalid(self.validate(), "required when ci_checks is empty")
        self.config["verification"]["ci_checks_reason"] = "no CI"
        result = self.validate()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("warning: verification.ci_checks: empty; CI results will not be evaluated", result.stderr)

    def test_warnings(self):
        result = self.validate()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("warning: proven: factory is unproven; run the smoke test", result.stderr)

        self.config["intake"].update(
            tracker="none", reason="no tracker", scope=None, id_template=None, risk_labels=None,
            link_back=[],
        )
        self.config["harnesses"].update(verifier_preference=["subagent"], cli=[])
        self.config["harnesses"]["independence_floor"]["high-risk"] = "subagent"
        result = self.validate()
        self.assertEqual(result.returncode, 0, result.stderr)
        for text in (
            "intake: tracker is none; requirement text must be supplied inline",
            "harnesses: only subagent is preferred; verification independence is the lowest level",
        ):
            self.assertIn(text, result.stderr)

    def test_stale_proof_warns(self):
        self.config["proven"].update(
            state="proven", last_run_date="2020-01-01", run_ref="pr", base_sha="a" * 40
        )
        result = self.validate()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("proven: last proof is older than max_age_days", result.stderr)


if __name__ == "__main__":
    unittest.main()
