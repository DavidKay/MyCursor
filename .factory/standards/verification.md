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
| Independent review | Not normally required | When complexity or risk warrants | Required |
| AJA memory | If meaningful | If meaningful | If meaningful |
| Human merge decision | Required | Required | Required |

Run `python scripts/validate_factory.py .` and `python scripts/validate_platform.py`
from the repository root. The configuration validator checks structure, not
readiness. Platform validation checks repository structure, not all behaviour.
Record commands, outcomes and meaningful gaps in the PR. Failed, unavailable or
skipped mandatory checks are not passes and prevent a readiness claim. Rerun
checks affected by later changes and reassess review of those changes.
Independent review must be by someone distinct from the implementer; unresolved
blocking findings prevent readiness. A draft PR may record a blocker.

Use the approved base policy and criteria for the current run. Changes to
factory governance govern future runs only after approval. If a required check
changes, assess coverage of its original criteria and disclose unresolved gaps.
The configured rework limit and human merge decision remain in force.
