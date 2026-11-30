# Verification standard

Classify by impact rather than diff size. Lightweight changes are contained
spelling, formatting, link or similar changes without material behaviour or
policy impact. Standard changes include ordinary behaviour, implementation and
substantive documentation. High-risk changes include governance, verification,
security-sensitive, destructive or broad-impact changes.

| Requirement | Lightweight | Standard | High-risk |
| --- | --- | --- | --- |
| Factory configuration and platform validation | Required | Required | Required |
| Acceptance criteria and diff inspection | Proportionate | Required | Required |
| Applicable tests and regression checks | If affected | Required | Required, with targeted checks |
| Independent review | Not normally required | Required | Required |
| AJA memory | If meaningful | If meaningful | If meaningful |
| Human merge decision | Required | Required | Required |

Run `python scripts/validate_factory.py .` and `python scripts/validate_platform.py`
from the repository root. Run the configured `python-unit-tests` check
(`python -B -m unittest discover -s tests`) whenever Python tooling, its tests
or their dependencies are affected; the check is mandatory in that scope even
though it is not required for every change. The configuration validator checks
structure, not readiness. Platform validation checks repository structure, not all behaviour.
Record actual command exit codes, outcomes and meaningful gaps in the PR.
The factory-run skill defines PASS, FAIL, BLOCKED and NOT APPLICABLE. Restore
failures, unavailable results and passing narrower tests do not satisfy a
mandatory check. Readiness requires passing all mandatory checks; any permitted
blocked draft must be explicitly labelled [BLOCKED]. Rerun
checks affected by later changes and reassess review of those changes.
Independent review must be by someone distinct from the implementer; unresolved
blocking findings prevent readiness. A draft PR may record a blocker.

Use the approved base policy and criteria for the current run. Changes to
factory governance govern future runs only after approval. For governance changes, a separate reviewer must verify the final candidate
against the approved base criteria. Record the reviewer, candidate and findings
in the PR. If a required check changes, establish coverage of its original
criteria; disclose unresolved gaps and block readiness.
The configured rework limit and human merge decision remain in force.
