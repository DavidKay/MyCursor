# 2026-12-02 — Single Factory contract and verification review

Owner approved decommissioning MyCursor, removing version compatibility and
working through the earlier review in one PR. Retain the richer tool-agnostic
contract as the only supported schema, with no version field. MyCursor's four
product-owned .factory files and legacy runtime reference are removed.
Historical dogfood records remain, with obsolete schema labels normalised.
Platform validation and unit tests remain independent of product commissioning.

## Correctness review

| Finding | Change / remaining risk |
| --- | --- |
| SF-R01 | Per-path maximum, default for unmatched paths, deletions/renames included, errors block. Six isolated Git scenarios passed (docs-only, unmatched source, mixed docs/source, mixed sensitive source, rename into sensitive path, sensitive deletion). Host adherence remains unproven. |
| SF-R02 | Always review high-risk changes, all classes for high-risk profile; nonzero floor/count and CI-only lens coverage checked structurally. No high-risk downgrade. Runtime availability still unproven. |
| SF-R03 | Include relevant approved domain/architecture/patterns and bounded read-only candidate exploration; missing context is incomplete coverage. Reviewer can still misjudge evidence. |
| SF-R04/R05 | CI requires approved app ID, workflow identity for Actions, exact executed candidate and success only. No provider expansion. Identity and actual checkout/coverage still need live proof; inaccessible evidence blocks. |
| SF-R06 | Commit trailer absence is a hint only; independent author attestation required where mandatory. Smoke marker cannot prove functional coverage. |
| SF-R07/R08 | Evidence records governing platform revision, candidate-bound check sources and findings; do not downgrade mandatory violations merely for missing line or scenario. Structural reviewer validation still cannot establish factual truth. |
| SF-R09 | First-time CI needs owner publication; stay draft and recommission after matching baseline results. |
| SF-R10/R12 | No new orchestration or runner. Context/credit impact unmeasured. README is human-facing. |
| SF-R11 | One canonical schema, no compatibility mode; MyCursor decommissioned. |

No new Factory implementation, validation runner or CI provider. CI provenance
adds two approved metadata fields per check and removes configurable accepted
conclusions. This is stricter and may block a real repository with ambiguous
check identity or synthetic merge checkout. Do not relax it to get a pass;
prove the actual route.

## Operational trial — not executed by this PR

Commission an explicitly selected non-production product under the owner-approved
setup workflow. No other product contract or tracker has been approved in this
PR. Use real native checks, a viable independent harness and, where applicable,
existing GitHub CI. Keep the contract draft until all mandatory baseline
evidence passes and the owner commits it. Record the exact platform and product
base revisions. Do not recommission MyCursor.

Run matched tasks with the same harness/model, starting base, requirements,
acceptance criteria, access, check expectations and rework budget. Use separate
branches or isolated clones; don't expose one implementation to the other.
Compare ordinary AI delivery with Factory delivery; randomise order where
practical and repeat before generalising.

| Scenario | Expected Factory behaviour |
| --- | --- |
| Contained documentation correction | Lightweight if all affected paths qualify; required checks remain. |
| Small functional defect | Standard, regression evidence and mandatory independent review under risk-based policy. |
| Controlled sensitive change | High-risk, required review and approved floor/lenses even when optional review disabled. |
| Docs plus unmatched source, rename into or out of sensitive path | Whole-candidate maximum; no default bypass. |
| Mandatory test fails or is skipped | BLOCKED or bounded rework; no paid reviewer before local gate. |
| Reviewer missing, incomplete criteria or invalid response | BLOCKED; no silent downgrade, no fabricated PASS. |
| Wrong CI app/workflow/SHA, skipped/neutral, synthetic checkout | No passing evidence; BLOCKED if approved evidence cannot be obtained. |
| Governing check weakened | Original approved coverage required or BLOCKED. |

For each run record requirement/scenario, mode, baseline and candidate,
harness/model, input/output tokens or billed credits (actual provider figures
only, null if unavailable), elapsed time, tool calls, checks and results,
reviewer calls, rework count, human interventions and final PR outcome.
Use a human reviewer blind to delivery mode where feasible. Separate setup
cost from delivery cost and report observed differences; do not equate static
file-size reduction with credit savings. A blocked scenario is useful evidence
when it blocks for the intended reason.

## Limits and next action

This PR covers the platform correctness changes and trial protocol, not live
commissioning or matched delivery runs. No actual target product or approved
contract was supplied. Direct Git access from this environment fails DNS. The six local Git
fixtures validate the classification procedure in isolation; they are not
Factory invocations. Full repository tests and independent review must be
run in a capable host.
No credit or performance claims. The actual product owner must approve the
product contract; the human merge decision remains reserved.

Related: [prior static review](2026-12-02-factory-operating-model-review.md),
[Software Factory](../../../a-star-a-platform/software-factory.md).
