---
name: factory-run
description: Explicitly deliver a bounded requirement in a commissioned Software Factory repository, with mandatory verification gates and human PR review.
disable-model-invocation: true
---

# Software Factory run

Read this entire skill before implementation or PR delivery; if incomplete,
stop until loaded. Invoke explicitly. A blocked outcome is valid; delivery
pressure never overrides the approved contract.

## 1. Commissioning gate

Identify the repository, requirement, acceptance criteria and intended base.
Preserve unrelated work. Read repository instructions and confirm the approved
base revision already contains the owner-approved configuration with
`status: commissioned`. Run the deterministic configuration validator against
that committed baseline. A draft, uncommitted setup or retrospectively attached
configuration cannot qualify. If missing or invalid, stop before implementation
or PR delivery; complete commissioning separately.

## 2. Requirement gate

Read and apply the approved domain specification, relevant architecture (if
specified), and applicable policies, standards, processes, templates and patterns.
Classify by impact: lightweight (no material behaviour/policy impact), standard
(ordinary substantive changes), high-risk (governance, verification, security,
destructive or broad-impact changes). Apply stricter approved policy.
Record the governing base revision; retain its contract, workflow and checks
throughout the run. Candidate governance applies only after approval and merge.
Identify affected components, every configured required check and applicable
policy-mandated functional checks before implementation. Resolve material
ambiguity, authority or verification gaps; stop if unresolved.

## 3. Implement

Implement within scope using existing host capabilities; use AIA if useful,
AJA for meaningful project memory, and other A*A specialists only when needed.
Inspect the diff and acceptance criteria. Reassess applicable checks if scope
changes. Preserve the original verification criteria for governance changes;
do not weaken or replace them to obtain a passing result.

## 4. Verification gate

Execute **every** `required: true` check from the governing configuration and
every applicable policy-mandated check, using its approved argv and working
directory. Run each directly through the host, subject to execution permissions.
Capture the actual command's exit code immediately; use the host's exit status
(or PowerShell `$LASTEXITCODE` / POSIX shell `$?` immediately after execution).
Do not mask it with a pipeline, later successful command or summary.

| Outcome | Meaning |
| --- | --- |
| PASS | The required command completed with exit 0 and satisfied its approved success criteria. |
| FAIL | The check executed but returned non-zero or its success criteria failed. |
| BLOCKED | The check could not complete, e.g. restore, build prerequisites, permissions, timeout or missing exit evidence. Record any non-zero exit code. |
| NOT APPLICABLE | An optional check is outside scope under approved policy; never applies to a configured required check. |

Record command, cwd, exit code (or unavailable), outcome and material evidence.
Restore/build errors, skipped or missing tests, absent results and narrower
passing tests do not turn mandatory failures into passes. A structural check
does not replace functional verification. Future CI is not evidence of a pass.
A CI result can satisfy a check only if the governing contract explicitly
defines it as that check's approved execution and evidence source, and the
result covers the final candidate. Any approved waiver remains a waiver, not a
pass; do not claim full verification. A non-passing mandatory check blocks
readiness. Remediate within the approved limit or report the blocker.

## 5. Independent review gate

Independent review requires someone distinct from the implementer: true means
every change; risk-based means standard and high-risk; false exempts only work
not requiring review under risk, profile or policy. High-risk always requires
independent review. Use AVA or an independent equivalent. Governance review
must assess the final candidate against the approved base. Missing required
review or unresolved blocking findings prevent readiness. Address findings
within the configured rework limit; rerun affected checks and reassess review
after changes. All required evidence must cover the final candidate.

## 6. Delivery gate

Immediately before PR preparation or readiness, reconcile all required checks
and review against the final candidate. If every mandatory gate passes,
prepare the authorised PR for human review and label verification READY.
Otherwise report BLOCKED. Only where draft PR delivery is authorised may a
blocked implementation be submitted as a draft, with `[BLOCKED]` in the title
and blocker, missing evidence and remediation in the body; never describe it
as ready or rely on future CI to clear the blocker. A failed commissioning or
requirement gate does not authorise implementation or PR creation.

Record requirement, classification, governing base and candidate, check
outcomes and evidence, optional omissions with reasons, reviewer identity
and findings where required, and remaining gaps. Respect delivery flags and
host permissions. Do not merge, release or deploy.
