"""Validate one independent Factory verifier response without calling an AI."""
import argparse
import json
import sys
from pathlib import Path

LENSES = ("general", "security", "policy-architecture")
CLASSES = ("lightweight", "standard", "high-risk")
SEVERITIES = ("blocker", "major", "minor", "nit")
CONFIDENCES = ("high", "medium", "low")


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON key: {key}")
        result[key] = value
    return result


def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"), object_pairs_hook=unique_object)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def nonblank(value):
    return isinstance(value, str) and bool(value.strip())


def validate(criteria, response, lens):
    require(isinstance(criteria, list) and bool(criteria) and all(nonblank(c) for c in criteria),
            "expected a non-empty list of acceptance criteria")
    require(len(set(criteria)) == len(criteria), "duplicate expected acceptance criterion")
    require(isinstance(response, dict), "response must be one JSON object")
    require(response.keys() == {"lens", "risk_class", "risk_rationale", "acceptance_criteria", "findings"},
            "invalid response fields")
    require(lens in LENSES and response["lens"] == lens, "wrong lens")
    require(response["risk_class"] in CLASSES and nonblank(response["risk_rationale"]), "invalid risk classification")
    covered = response["acceptance_criteria"]
    require(isinstance(covered, list), "acceptance_criteria must be a list")
    seen = set()
    failed_criteria = []
    for entry in covered:
        require(isinstance(entry, dict) and entry.keys() == {"criterion", "covered", "evidence"},
                "invalid acceptance criterion fields")
        criterion = entry["criterion"]
        require(nonblank(criterion) and criterion in criteria and criterion not in seen,
                "unknown or duplicate acceptance criterion")
        seen.add(criterion)
        require(entry["covered"] in ("yes", "partial", "no") and nonblank(entry["evidence"]),
                "invalid criterion coverage or evidence")
        require(entry["covered"] != "yes" or entry["evidence"].strip().lower() != "none",
                "covered criterion has no evidence")
        if entry["covered"] != "yes":
            failed_criteria.append(criterion)
    require(seen == set(criteria), "missing acceptance criterion")
    findings = response["findings"]
    require(isinstance(findings, list) and len(findings) <= 20, "invalid findings list")
    ids = set()
    failures = []
    counts = dict.fromkeys(SEVERITIES, 0)
    for item in findings:
        require(isinstance(item, dict) and item.keys() == {
            "id", "severity", "confidence", "rule_ref", "path", "line", "description", "suggested_fix"
        }, "invalid finding fields")
        require(nonblank(item["id"]) and item["id"] not in ids, "invalid or duplicate finding id")
        ids.add(item["id"])
        require(item["severity"] in SEVERITIES and item["confidence"] in CONFIDENCES,
                "invalid finding severity or confidence")
        require(isinstance(item["path"], str) and type(item["line"]) is int and item["line"] >= 0,
                "invalid finding location")
        require(all(nonblank(item[key]) for key in ("rule_ref", "description", "suggested_fix")),
                "missing finding detail")
        counts[item["severity"]] += 1
        if item["severity"] == "blocker" or (item["severity"] == "major" and item["confidence"] == "high"):
            failures.append(item["id"])
    return {"verdict": "FAIL" if failures or failed_criteria else "PASS", "lens": lens,
            "risk_class": response["risk_class"], "finding_counts": counts,
            "failed_findings": failures, "failed_criteria": failed_criteria}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--criteria", required=True, help="JSON list of frozen acceptance criterion strings")
    parser.add_argument("--response", required=True, help="raw verifier JSON response")
    parser.add_argument("--lens", required=True, choices=LENSES)
    args = parser.parse_args()
    try:
        result = validate(read_json(args.criteria), read_json(args.response), args.lens)
    except (OSError, ValueError) as exc:
        print(json.dumps({"verdict": "INVALID", "reason": str(exc)}))
        return 2
    print(json.dumps(result))
    return 0 if result["verdict"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
