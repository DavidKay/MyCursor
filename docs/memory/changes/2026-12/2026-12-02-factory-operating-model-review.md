# 2026-12-02 — Factory operating model and static review

Reviewed merged `main` at `d1e6c2d43d9f75309d6d29e94899ad5b5f8c63d8` after PRs 21–24.
Scope: setup, configuration schema and validators, run lifecycle, independent
review, CI, evidence, smoke test, product example contract, and user-facing
documentation. This is an implementer-led static review, not independent
verification, operational proof or a new specification. README/guide changes
only; no workflow or schema change.

## Assessment

The current separation of shared workflow, product-owned contract, native
validation and independent judgement is preferable to the retired enforcement
framework. Keep the two skills and progressive disclosure. Do not add a
replacement runner, general orchestrator or mandatory new artefacts. The
remaining risk is whether the host consistently follows the approved contract.

## Prioritised findings

| ID | Priority | Observation and consequence | Proposed smallest correction / proof |
| --- | --- | --- | --- |
| SF-R01 | High | Run classifies paths using the highest matching rule, falling back to default only when no rule matches. With default standard and a lightweight docs glob, a mixed docs + unclassified source change can become lightweight and avoid review. | Apply default to unmatched changed paths and take the maximum across the whole candidate; cover mixed paths, deletions/renames and sensitive paths. |
| SF-R02 | High | Contract says high-risk work requires independent review, but runtime `independent_review: false` exempts all classes unless a stricter policy intervenes. Validator rejects false only for the high-risk profile. A high-risk class in a production contract can therefore lack a review gate. | Clarify high-risk class vs profile; make class-level mandatory review and viable floor/count consistent in setup, validator and run. |
| SF-R03 | High | Verifier is told to judge only the packet; policy-architecture lens assesses module boundaries/patterns, yet the packet contains contract, policies, standards, processes and diff, not the domain/architecture or selected pattern contents. Unchanged context can be missing. | Include relevant approved base documents and bounded read-only candidate context; do not send the whole repository. Test with a dependency/boundary violation outside the immediate diff. |
| SF-R04 | High | CI source is a generic GitHub check-run name and candidate SHA; no provider/app identity is configured. A matching name is not sufficient to demonstrate approved workflow provenance. PR workflows may run on synthetic merge commits or omit draft triggers. | Verify exact producer/workflow and candidate semantics during commissioning; block ambiguous or wrong-SHA results. Do not add more CI providers before proving this path. |
| SF-R05 | Medium | Required CI check may explicitly accept neutral/skipped although the run says skipped mandatory checks cannot pass. Success also does not imply full coverage. | Clarify mandatory success semantics; keep intentional applicability exceptions distinct from required-check success. |
| SF-R06 | Medium | Required separate-author tests use absence of a commit trailer as a proxy for independent authorship. Smoke test appends a marker only and may conflict with required separate-author tests or strict readiness. | Treat provenance as limited evidence; exercise the smoke test under actual contract, label partial coverage; use a functional defect for operational proof. |
| SF-R07 | Medium | Evidence JSON is authoritative but local check source/applicability and SHA detail are specified in the human table; verifier evidence is mainly counts. Raw outputs are retained by instructions, without a durable location or platform revision key in the schema. | Retain concise traceable test/check evidence, verifier findings and governing revision; use existing PR/log artefacts, not a separate evidence service. |
| SF-R08 | Medium | Reviewer validator checks response shape, exact criteria and verdict, but cannot establish factual accuracy of a cited test/location. Prompt's missing-rule/concrete-scenario downgrade can suppress a real mandatory finding. | Clarify mandatory failures cannot be downgraded merely because they lack a line or a reproducible scenario; test review on seeded failures. |
| SF-R09 | Medium | Setup requires baseline CI evidence before marking commissioned but does not commit/push. First-time CI wiring or new required checks may need owner publication first. `proven` is documented as smoke proof, not proof of real requirements. | Show draft/owner action/recommission path; distinguish existing baseline checks from newly configured checks. Test commissioning with CI already present and absent. |
| SF-R10 | Medium | Current runtime demands a fresh clean checkout and all applicable mandatory checks for each new SHA. Full packets, multiple reviewers and long CI waits may dominate cost; there is no measured post-simplification usage. | Measure actual three-class runs, including early failures. Only optimise measured bottlenecks; avoid automatic check reuse across candidates. |
| SF-R11 | Low | At the time the dogfood example and legacy compatibility meant two descriptions, validators and runtime branches. The expanded contract was unproven on a real product; compatibility was a separate choice from preserving retired enforcement. | Consider one schema after owner approval and migration of the repository example, not during documentation work. |
| SF-R12 | Low | README and other platform entry points may be loaded repeatedly; documentation growth can undo context savings. Distribution and host execution are still unverified. | Keep README human-facing and runtime doctrine canonical; test actual packaged skills and executable paths per host. |

## Recommended proof, not new features

First fix confirmed safety/correctness gaps in risk classification, review
requirements and reviewer context. Establish trustworthy CI provenance for
a product that uses CI. Then commission one non-production product with
approved native checks, tracker access and available review harnesses.

| Scenario | Expected result |
| --- | --- |
| Lightweight contained docs edit | Applicable mandatory checks; review only if required. |
| Standard functional defect | Regression test, applicable checks, independent review, exact candidate evidence. |
| High-risk change (controlled test) | No review bypass, correct floor/lenses, original criteria retained. |
| Failed local mandatory check | Never READY; no paid review before local check gate. |
| Missing/unavailable verifier or failed CI | BLOCKED, no silent downgrade or result from wrong SHA. |
| Mixed paths and modified validation config | Correct risk escalation and original-baseline coverage. |

Record actual input/output tokens or credits when exposed, elapsed time,
tool calls, checks, reviewer calls, rework, PR result and any manual
intervention. Compare against a normal agent run on equivalent requirements.
The smoke marker proves only the exercised route, not product-wide correctness.

## Limits

Static inspection of the merged repository and its contract, no external
product configuration reviewed. GitHub DNS resolution failed in the local
execution environment; full validators, unit tests, independent review and
live run remain outstanding. Findings are source-grounded risks, not
reproduced runtime incidents. The README illustrates intended behaviour and
does not claim it has been operationally validated. No runtime changes
included in this documentation PR.

Related: [Software Factory](../../../a-star-a-platform/software-factory.md),
[README](../../../../README.md).
