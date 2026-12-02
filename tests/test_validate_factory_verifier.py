import copy
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "validate_factory_verifier.py"


class VerifierValidationTests(unittest.TestCase):
    def setUp(self):
        self.criteria = ["Expected behaviour", "Regression covered"]
        self.response = {"lens": "general", "risk_class": "standard", "risk_rationale": "Scoped change",
                         "acceptance_criteria": [{"criterion": c, "covered": "yes", "evidence": "test_x"}
                                                 for c in self.criteria], "findings": []}

    def run_check(self, response=None, raw=None):
        with tempfile.TemporaryDirectory() as directory:
            criteria = Path(directory) / "criteria.json"
            result = Path(directory) / "response.json"
            criteria.write_text(json.dumps(self.criteria), encoding="utf-8")
            result.write_text(raw if raw is not None else json.dumps(self.response if response is None else response),
                              encoding="utf-8")
            run = subprocess.run([sys.executable, str(SCRIPT), "--criteria", str(criteria),
                                  "--response", str(result), "--lens", "general"],
                                 capture_output=True, text=True, timeout=10)
            return run.returncode, json.loads(run.stdout)

    def test_complete_pass(self):
        code, result = self.run_check()
        self.assertEqual((code, result["verdict"]), (0, "PASS"))

    def test_uncovered_or_partial_criterion_fails(self):
        for coverage in ("no", "partial"):
            with self.subTest(coverage=coverage):
                self.response["acceptance_criteria"][0]["covered"] = coverage
                code, result = self.run_check()
                self.assertEqual((code, result["verdict"]), (1, "FAIL"))

    def test_findings_drive_verdict(self):
        item = {"id": "F1", "severity": "major", "confidence": "high", "rule_ref": "none", "path": "a.py",
                "line": 1, "description": "Concrete failure", "suggested_fix": "Correct the failure"}
        self.response["findings"] = [item]
        for severity, confidence, expected in (("blocker", "low", 1), ("major", "high", 1), ("major", "medium", 0), ("minor", "high", 0)):
            with self.subTest(severity=severity, confidence=confidence):
                item.update(severity=severity, confidence=confidence)
                self.assertEqual(self.run_check()[0], expected)

    def test_malformed_or_incomplete_output_is_invalid(self):
        cases = [
            lambda r: r.update(lens="security"),
            lambda r: r.update(risk_class="unknown"),
            lambda r: r.pop("findings"),
            lambda r: r.update(findings=[{}]),
            lambda r: r["acceptance_criteria"].pop(),
            lambda r: r["acceptance_criteria"].append(r["acceptance_criteria"][0]),
            lambda r: r["acceptance_criteria"][0].update(criterion="Invented criterion"),
            lambda r: r["acceptance_criteria"][0].update(evidence="none"),
            lambda r: r["acceptance_criteria"][0].update(covered="maybe"),
        ]
        for mutate in cases:
            response = copy.deepcopy(self.response)
            mutate(response)
            code, result = self.run_check(response)
            self.assertEqual((code, result["verdict"]), (2, "INVALID"))
        for raw in ("not JSON", '{"lens":"general","lens":"security"}', "{} {}"):
            with self.subTest(raw=raw):
                self.assertEqual(self.run_check(raw=raw)[0], 2)


if __name__ == "__main__":
    unittest.main()
