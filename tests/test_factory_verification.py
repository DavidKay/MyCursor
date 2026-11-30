import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path

import yaml


CLI = Path(__file__).resolve().parents[1] / "scripts" / "run_factory_checks.py"


class VerificationTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.repo = self.root / "candidate repository"
        self.repo.mkdir()
        self.git("init", "-q")
        (self.repo / ".factory").mkdir()
        (self.repo / "README.md").write_text("# Fixture\n", encoding="utf-8")
        (self.repo / "judge.py").write_text(
            """
import os
import subprocess
import sys
import time
from pathlib import Path

action = sys.argv[1]
if action == 'report':
    assert 'SF_TEST_SECRET' not in os.environ
    assert sys.argv[2] == 'literal & | > $HOME %TEMP%'
    assert not Path('.git').exists()
    assert Path('exported.txt').read_text() == 'committed text'
    print('private fixture stdout')
    print('private fixture stderr', file=sys.stderr)
elif action == 'delay':
    child = 'import time; time.sleep(2); from pathlib import Path; Path(__import__("sys").argv[1]).touch()'
    subprocess.Popen([sys.executable, '-c', child, sys.argv[2]])
    time.sleep(10)
elif action == 'fail':
    sys.exit(7)
""", encoding="utf-8",
        )
        (self.repo / ".gitattributes").write_text("exported.txt export-ignore\n", encoding="utf-8")
        (self.repo / "exported.txt").write_text("committed text", encoding="utf-8")
        self.marker = self.root / "surviving child marker"
        self.config = {
            "schema_version": 1,
            "status": "commissioned",
            "profile": "production",
            "domain": {"specification": "README.md", "architecture": None},
            "policies": [], "standards": [], "processes": [], "templates": [],
            "verification": {
                "checks": [
                    {"id": "required", "argv": ["python", "judge.py", "report", "literal & | > $HOME %TEMP%"],
                     "cwd": ".", "required": True},
                    {"id": "failure", "argv": ["python", "judge.py", "fail"], "cwd": ".", "required": False},
                    {"id": "delay", "argv": ["python", "judge.py", "delay", str(self.marker)],
                     "cwd": ".", "required": False},
                    {"id": "missing", "argv": ["missing-tool", "judge.py"], "cwd": ".", "required": False},
                ],
                "independent_review": True,
            },
            "execution": {"max_rework_attempts": 2},
            "delivery": {
                "allow_branch": False, "allow_commit": False, "allow_push": False,
                "allow_draft_pr": False, "auto_merge": False,
            },
        }
        self.write_configuration()
        self.baseline = self.commit("approve checks")
        self.candidate = self.baseline

    def git(self, *args):
        return subprocess.run(
            ["git", "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid", *args],
            cwd=self.repo, check=True, capture_output=True, text=True,
        ).stdout.strip()

    def commit(self, message):
        self.git("add", "-A")
        self.git("commit", "-qm", message)
        return self.git("rev-parse", "HEAD")

    def write_configuration(self):
        path = self.repo / ".factory" / "factory.yaml"
        path.write_text(yaml.safe_dump(self.config), encoding="utf-8")

    def cli(self, mode, *args, git=None):
        return subprocess.run(
            [sys.executable, str(CLI), mode, str(self.repo), "--git", git or shutil.which("git"),
             "--baseline", self.baseline, "--candidate", self.candidate, *args],
            cwd=self.root, env={**os.environ, "SF_TEST_SECRET": "fixture credential"},
            capture_output=True, text=True, encoding="utf-8", timeout=25,
        )

    def run_checks(self, *checks, tool=True, timeout="2"):
        args = ["--timeout", timeout]
        if tool:
            args.extend(("--tool", f"python={sys.executable}"))
        for check in checks:
            args.extend(("--check", check))
        return self.cli("run", *args)

    def save(self, evidence):
        path = self.root / "evidence.json"
        path.write_text(evidence, encoding="utf-8")
        return str(path)

    def test_run_uses_baseline_selection_literal_arguments_and_redacted_output(self):
        self.config["verification"]["checks"][0]["argv"] = ["changed-by-candidate"]
        self.config["verification"]["checks"][0]["required"] = False
        self.write_configuration()
        self.candidate = self.commit("candidate edits policy")
        result = self.run_checks("required")
        self.assertEqual(result.returncode, 0, result.stderr + result.stdout)
        evidence = json.loads(result.stdout)
        self.assertEqual(evidence["candidate"], self.candidate)
        self.assertEqual(evidence["baseline"], self.baseline)
        self.assertTrue(evidence["mandatory_checks_passed"])
        entry = evidence["checks"][0]
        self.assertEqual(entry["status"], "pass")
        self.assertTrue(entry["required"])
        self.assertEqual(entry["command"]["executable"], "python")
        self.assertEqual(entry["exit_code"], 0)
        self.assertGreater(entry["output"]["bytes"], 0)
        self.assertNotIn("private fixture", result.stdout + result.stderr)
        self.assertNotIn("fixture credential", result.stdout + result.stderr)
        self.assertEqual(evidence["checks"][1]["status"], "not-run")
        self.assertEqual(self.cli("verify", self.save(result.stdout)).returncode, 0)

    def test_missing_executable_and_unselected_mandatory_check_block(self):
        unavailable = self.run_checks("required", tool=False)
        self.assertEqual(unavailable.returncode, 1, unavailable.stderr)
        self.assertEqual(json.loads(unavailable.stdout)["checks"][0]["status"], "unavailable")
        skipped = self.run_checks()
        self.assertEqual(skipped.returncode, 1, skipped.stderr)
        self.assertEqual(json.loads(skipped.stdout)["checks"][0]["status"], "not-run")
        self.assertEqual(self.cli("verify", self.save(skipped.stdout)).returncode, 1)

    def test_failed_timed_out_and_unavailable_optional_checks_are_recorded(self):
        result = self.run_checks("required", "failure", "delay", "missing", timeout="1")
        self.assertEqual(result.returncode, 0, result.stderr + result.stdout)
        checks = json.loads(result.stdout)["checks"]
        self.assertEqual([item["status"] for item in checks], ["pass", "fail", "timeout", "unavailable"])
        self.assertEqual(checks[1]["exit_code"], 7)
        self.assertIsNone(checks[2]["exit_code"])
        # Give an escaped fixture child time to write its marker.
        time.sleep(1.6)
        self.assertFalse(self.marker.exists())

    def test_candidate_and_baseline_changes_invalidate_evidence(self):
        passing = self.run_checks("required")
        self.assertEqual(passing.returncode, 0, passing.stderr + passing.stdout)
        evidence = self.save(passing.stdout)
        (self.repo / "README.md").write_text("# local change\n", encoding="utf-8")
        self.assertEqual(self.cli("verify", evidence).returncode, 1)
        self.candidate = self.commit("new candidate")
        self.assertEqual(self.cli("verify", evidence).returncode, 1)
        new_passing = self.run_checks("required")
        self.assertEqual(new_passing.returncode, 0, new_passing.stderr + new_passing.stdout)
        self.baseline = self.candidate
        self.assertEqual(self.cli("verify", self.save(new_passing.stdout)).returncode, 1)

    def test_baseline_working_directory_missing_from_candidate_blocks(self):
        cwd = self.repo / "checks"
        cwd.mkdir()
        marker = cwd / "tracked.txt"
        marker.write_text("tracked", encoding="utf-8")
        self.config["verification"]["checks"][0]["cwd"] = "checks"
        self.write_configuration()
        self.baseline = self.commit("approve a required working directory")
        marker.unlink()
        cwd.rmdir()
        self.candidate = self.commit("remove working directory")

        result = self.run_checks("required")
        self.assertEqual(result.returncode, 1, result.stderr + result.stdout)
        entry = json.loads(result.stdout)["checks"][0]
        self.assertEqual(entry["status"], "unavailable")
        self.assertIn("cwd", entry["reason"])

    def test_preflight_normalises_approved_text_but_detects_binary_changes(self):
        (self.repo / ".gitattributes").write_text("exported.txt export-ignore\ntext.txt text\nraw.dat -text\n",
                                                  encoding="utf-8")
        text_path = self.repo / "text.txt"
        binary_path = self.repo / "raw.dat"
        text_path.write_bytes(b"a\nb")
        binary_path.write_bytes(b"a\nb")
        self.baseline = self.candidate = self.commit("configure text and binary rules")
        text_path.write_bytes(b"a\r\nb")
        passing = self.run_checks("required")
        self.assertEqual(passing.returncode, 0, passing.stderr + passing.stdout)
        saved = self.save(passing.stdout)
        binary_path.write_bytes(b"a\r\nb")
        stale = self.cli("verify", saved)
        self.assertEqual(stale.returncode, 1, stale.stdout + stale.stderr)
        self.assertIn("raw.dat", stale.stderr)

    def test_preflight_does_not_invoke_candidate_selected_git_filter(self):
        (self.repo / ".gitattributes").write_text("README.md filter=fixture\n", encoding="utf-8")
        self.baseline = self.candidate = self.commit("select a Git filter")
        passing = self.run_checks("required")
        self.assertEqual(passing.returncode, 0, passing.stderr + passing.stdout)
        evidence = self.save(passing.stdout)
        script = self.root / "filter.py"
        marker = self.root / "filter-ran"
        script.write_text(
            f"import sys; from pathlib import Path; Path({str(marker)!r}).touch(); "
            "sys.stdout.buffer.write(sys.stdin.buffer.read())",
            encoding="utf-8",
        )
        self.git("config", "filter.fixture.clean", f'"{Path(sys.executable).as_posix()}" "{script.as_posix()}"')
        metadata = (self.repo / "README.md").stat()
        os.utime(self.repo / "README.md", (metadata.st_atime, metadata.st_mtime + 2))
        skipped = self.run_checks()
        self.assertEqual(skipped.returncode, 1, skipped.stderr)
        self.assertFalse(marker.exists())
        self.assertEqual(self.cli("verify", evidence).returncode, 0)
        self.assertFalse(marker.exists())

    def test_refuses_git_from_candidate_or_relative_path(self):
        placeholder = self.repo / "git.exe"
        placeholder.touch()
        for path in ("git.exe", str(placeholder)):
            with self.subTest(path=path):
                result = self.cli("run", git=path)
                self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
                self.assertIn("trusted Git", result.stderr)

    def test_evidence_requires_runtime_metadata(self):
        passing = self.run_checks("required")
        self.assertEqual(passing.returncode, 0, passing.stderr + passing.stdout)
        original = json.loads(passing.stdout)
        self.assertEqual(len(original["checks"][0]["program"]["sha256"]), 64)
        for field, replacement in (
            ("platform", None), ("timeout_seconds", True), ("started_at", False),
            ("finished_at", ["not a timestamp"]),
        ):
            with self.subTest(field=field):
                evidence = json.loads(passing.stdout)
                evidence[field] = replacement
                self.assertEqual(self.cli("verify", self.save(json.dumps(evidence))).returncode, 1)
        for field, replacement in (
            ("started_at", True), ("finished_at", "2000-01-01T00:00:00+00:00"),
            ("output", {"complete": True}), ("program", None),
        ):
            with self.subTest(check_field=field):
                evidence = json.loads(passing.stdout)
                evidence["checks"][0][field] = replacement
                self.assertEqual(self.cli("verify", self.save(json.dumps(evidence))).returncode, 1)

    def test_rejects_wrong_candidate_and_unknown_selection(self):
        self.assertEqual(self.run_checks("not-from-baseline").returncode, 1)
        self.candidate = "0" * 40
        self.assertEqual(self.run_checks("required").returncode, 1)

    def test_mandatory_failure_blocks_and_evidence_cannot_drop_required_check(self):
        self.config["verification"]["checks"][0]["argv"] = ["python", "judge.py", "fail"]
        self.write_configuration()
        self.baseline = self.candidate = self.commit("approve failing check")
        result = self.run_checks("required")
        self.assertEqual(result.returncode, 1, result.stderr + result.stdout)
        evidence = json.loads(result.stdout)
        self.assertEqual(evidence["checks"][0]["status"], "fail")
        self.assertFalse(evidence["mandatory_checks_passed"])
        evidence["checks"].pop(0)
        evidence["mandatory_checks_passed"] = True
        self.assertEqual(self.cli("verify", self.save(json.dumps(evidence))).returncode, 1)


if __name__ == "__main__":
    unittest.main()
