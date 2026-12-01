# Factory Evidence Record

Placed in the PR description between exactly these marker lines so a machine can
find it. The JSON is authoritative if it differs from the human-readable text.

````text
<!-- factory-evidence:begin -->
```json
{ ...single JSON object... }
```
<!-- factory-evidence:end -->
````

Below the block the PR body also contains the repository's PR template (from the
contract's `templates`) filled in, plus a table of check results rendered from
the JSON.

## Required keys (all present; `null` where not applicable, never omitted)

| Key | Type | Content |
|---|---|---|
| `schema` | integer | `1` (the evidence schema version) |
| `run_id` | string | the run ID |
| `repository` | string | `owner/repo` |
| `ticket` | object | `id`, `source` (`tracker` or `supplied`), `verified` (bool) |
| `base_sha`, `candidate_sha` | string | 40 hex |
| `contract` | object | `schema_version`, `status`, `proven_state`, `v1_defaults_applied` (list or `[]`) |
| `risk` | object | `path_class`, `matched_rules` (list), `ticket_class` (or `"absent"`), `verifier_classes` (list), `effective_class`, `override` (object or null) |
| `checks` | list | per check: `id`, `argv`, `cwd`, `exit_code` (int or null), `outcome` (`PASS`, `FAIL`, `BLOCKED`) |
| `enforcement` | object | `runner_exit_code`, `rules` (list of `rule_id`, `mode`, `strength`, `status`), `unenforced_count`, `ci_check` (name and outcome, or null) |
| `ci_checks` | list | per entry: `name`, `required`, `outcome` (`PASSED`, `FAILED`, `PENDING`), `conclusion` |
| `verification` | object | `required` (bool), `harness_used`, `level_used`, `floor_level`, `reduced_independence` (bool), `command_lines` (exact command lines or `[]`), `verifiers` (list: `lens`, `risk_class`, `verdict`, `finding_counts` by severity), `non_blocking_observations` (list of finding objects) |
| `acceptance_tests` | object | `mode`, `present` (bool or null), `warning` (string or null) |
| `rework` | object | `attempts_used`, `max` |
| `superseded` | list | earlier results invalidated by a new candidate |
| `outcome` | string | `READY` or `BLOCKED` |
| `blocked_codes` | list | sub-codes from the closed list below, `[]` when READY |
| `unmet_conditions` | list | condition numbers from the READY formula, `[]` when READY |
| `limitations` | list | honest statements, for example `rule X strength local`, `INTAKE UNVERIFIED`, `factory unproven` |

Closed list of BLOCKED sub-codes (do not invent others): `intake-access`,
`intake-not-ready`, `acceptance-tests-missing`, `verifier-unavailable`,
`verifier-invalid-output`, `verifier-ci-missing`, `ci-cannot-run`, `ci-timeout`,
`ci-unreadable`, `check-failed`, `enforcement-failed`, `review-failed`,
`rework-exhausted`, `commissioning`.

When intake was supplied inline, the PR evidence shows `INTAKE UNVERIFIED`. The
words "enforced" or "guaranteed" are never used for `local` or `advisory` rules;
a `ci` rule may be called "enforced by CI" only in a run where its CI check
actually succeeded.

## Worked example (illustrative only; none of these values are real)

```json
{
  "schema": 1,
  "run_id": "fr-20261201131500-a3f9",
  "repository": "example-org/example-repo",
  "ticket": {"id": "EXAMPLE-123", "source": "tracker", "verified": true},
  "base_sha": "0123456789abcdef0123456789abcdef01234567",
  "candidate_sha": "89abcdef0123456789abcdef0123456789abcdef",
  "contract": {"schema_version": 2, "status": "commissioned", "proven_state": "unproven", "v1_defaults_applied": []},
  "risk": {"path_class": "standard", "matched_rules": [], "ticket_class": "absent",
           "verifier_classes": ["standard"], "effective_class": "standard", "override": null},
  "checks": [{"id": "unit-tests", "argv": ["dotnet", "test", "src/App.sln"], "cwd": ".", "exit_code": 0, "outcome": "PASS"}],
  "enforcement": {"runner_exit_code": 0,
                  "rules": [{"rule_id": "no-nullable-enable", "mode": "blocking", "strength": "ci", "status": "pass"}],
                  "unenforced_count": 1,
                  "ci_check": {"name": "factory-enforcement", "outcome": "PASSED"}},
  "ci_checks": [{"name": "build-and-test", "required": true, "outcome": "PASSED", "conclusion": "success"}],
  "verification": {"required": true, "harness_used": "subagent", "level_used": 1, "floor_level": 1,
                   "reduced_independence": true, "command_lines": [],
                   "verifiers": [{"lens": "general", "risk_class": "standard", "verdict": "PASS",
                                  "finding_counts": {"blocker": 0, "major": 0, "minor": 1, "nit": 2}}],
                   "non_blocking_observations": []},
  "acceptance_tests": {"mode": "requested", "present": false,
                       "warning": "ACCEPTANCE TESTS: none separately authored (requested)"},
  "rework": {"attempts_used": 0, "max": 2},
  "superseded": [],
  "outcome": "READY",
  "blocked_codes": [],
  "unmet_conditions": [],
  "limitations": ["factory unproven", "reduced independence: subagent used while cli-process preferred first"]
}
```

Verdict example: one `major` finding with `confidence: medium` and two `nit`
findings, all acceptance criteria `covered: yes` gives `PASS`; the three findings
are listed as non-blocking observations and no rework occurs. The same `major`
with `confidence: high` gives `FAIL` and one rework cycle.
