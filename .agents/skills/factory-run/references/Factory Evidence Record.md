# Factory Evidence Record

Load at draft preparation or conclusion. Populate from the existing run record,
not a second review. Place this block in the PR description; JSON is authoritative
if it disagrees with the human-readable table. Pending drafts are BLOCKED until
all READY conditions are satisfied. If no PR is authorised/possible, report
available evidence in conversation without claiming readiness. Fill the applicable repository PR template
from `templates` if present, and render a check table from the JSON. If no
PR template applies, use a concise PR summary. Do not render unrelated
templates or duplicate check/evidence content; mandatory evidence is retained.

````text
<!-- factory-evidence:begin -->
```json
{ ...single JSON object... }
```
<!-- factory-evidence:end -->
````

All keys MUST be present; use `null` where not applicable or unavailable, never
invent evidence. Update the same evidence block as results change.

| Key | Type | Content |
|---|---|---|
| `schema` | integer | `1` |
| `run_id` | string | the run ID |
| `repository` | string | `owner/repo` |
| `ticket` | object | `id`, `source` (`tracker` or `supplied`), `verified` (bool) |
| `base_sha`, `candidate_sha` | string | 40 hex |
| `contract` | object | `schema_version`, `status`, `proven_state`, `v1_defaults_applied` (list or `[]`) |
| `risk` | object | `path_class`, `matched_rules`, `ticket_class` (or `"absent"`), `verifier_classes`, `effective_class`, `override` (object or null) |
| `checks` | list | `id`, `argv`, `cwd`, `exit_code` (int or null), `outcome` (`PASS`, `FAIL`, `BLOCKED`); include every resolved mandatory check, its source/applicability and candidate SHA in the check table; CI-only checks reference the matching CI result |
| `ci_checks` | list | `name`, `required`, `outcome` (`PASSED`, `FAILED`, `PENDING`), `conclusion` |
| `verification` | object | `required`; `harness_used`; `level_used`; `floor_level`; `reduced_independence`; `command_lines`; `verifiers` (`lens`, `risk_class`, `verdict`, `finding_counts` by severity; validated responses only); `non_blocking_observations`; `ci_attestation` (null unless CI verifier; workflow, check_name, candidate_sha, lenses, conclusion; no fabricated individual verifier entries) |
| `acceptance_tests` | object | `mode`, `present` (bool or null), `warning` (string or null) |
| `rework` | object | `attempts_used`, `max` |
| `superseded` | list | earlier results invalidated by a new candidate |
| `outcome` | string | `READY` or `BLOCKED` |
| `blocked_codes` | list | closed list below; `[]` when READY |
| `unmet_conditions` | list | READY formula numbers; `[]` when READY |
| `limitations` | list | honest limits (material validation gaps, local-only checks, `INTAKE UNVERIFIED`, `factory unproven`) |

BLOCKED sub-codes (do not invent): `intake-access`, `intake-not-ready`,
`acceptance-tests-missing`, `verifier-unavailable`, `verifier-invalid-output`,
`verifier-ci-missing`, `ci-cannot-run`, `ci-timeout`, `ci-unreadable`,
`check-failed`, `review-failed`, `rework-exhausted`,
`commissioning`.

Inline intake → show `INTAKE UNVERIFIED`. Report what the actual check proves;
a configured check is not evidence of execution or complete policy coverage.
Distinguish local verification, candidate CI results and repository-required
merge controls; do not claim a CI check is a merge gate unless verified.
If an approved alternative replaces executable checks, record its criteria,
actual candidate evidence and outcome; never infer a pass from an empty list.
