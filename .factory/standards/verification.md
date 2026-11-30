# Verification standard

## Classification

Trivial: spelling, formatting or link repair without changes to behaviour,
authority, policy, acceptance criteria or verification. When uncertain,
classify as substantive. Substantive: behaviour, capability contracts,
implementation, integrations or significant documentation. Governance-critical:
authority, policy, orchestration, verification mechanisms or schemas that
govern future runs. A small diff can be governance-critical.

| Requirement | Trivial | Substantive | Governance-critical |
| --- | --- | --- | --- |
| Platform validation | Required | Required | Required |
| Acceptance criteria | Lightweight | Required | Required |
| Applicable regression checks | If affected | Required | Required |
| Diff inspection | Required | Required | Required |
| Independent review | Exempt for focused workflows | Required | Required |
| AJA memory | If meaningful | Required | Required |
| Existing governance baseline | Required | Required | Required |
| Human merge approval | Required | Required | Required |

The v1 configuration uses independent_review: true for every factory run.
Trivial changes may use the existing focused workflows outside factory-run;
do not represent self-review as independent verification. Conditional
verification within factory-run is a future schema enhancement.

## Mandatory executable check

From the repository root, run:

```text
python scripts/validate_platform.py
```

Requires Python and PyYAML. Record the command, environment, exit code,
candidate revision and relevant output. Exit code zero is necessary for this
check; an unavailable or failed check is not a pass. The existing script
checks structural integrity (JSON, YAML, selected frontmatter, manifest paths
and navigation links), not skill behaviour or full host compatibility.

## Acceptance and regression evidence

Establish observable acceptance criteria before implementation. For each
criterion, record pass, fail or not verified with evidence. Select affected
regression checks and review the diff. Behaviour changes need evidence
appropriate to the affected workflow; document missing automated or host
tests. Independent AVA or equivalent reviewer must be distinct from the
implementer and examine the original requirement, governing baseline, diff
and evidence. If required independence is unavailable, PR readiness is blocked.

## Rework and delivery

Allow at most two remediation attempts after initial implementation; rerun
affected checks and independent review after changes. Stop sooner for genuine
blockers. Evidence must relate to the candidate revision; changed candidates
invalidate affected evidence. Record AJA memory for meaningful changes and
include all final changes in review and verification. A failed or unverified
mandatory gate prevents PR readiness; a draft PR may record the blocker,
never imply a pass. Human merge approval remains mandatory.

The commissioning PR is an owner-approved bootstrap, not a completed
factory-run. Configuration remains draft until required verification and
review are demonstrated. No policy or technical enforcement is implied by
this document alone.
