# AEDA Conformance Pack

Version: 1.0  
Status: Canonical v1 test vectors

## Purpose and scope

This pack defines provider-neutral acceptance and compatibility targets for AEDA v1. The scenarios are normative test vectors for the contracts in this reference directory. They do not add an orchestration engine, registry service, provider adapter, scheduler, or department runtime.

The machine-readable artifacts are:

- `aeda-conformance-scenarios.schema.json` — JSON Schema for the scenario pack
- `aeda-conformance-scenarios.json` — 81 canonical scenarios
- `aeda-conformance-report.schema.json` — JSON Schema for evidence-bearing conformance reports

`AEDA Invocation Preflight Conformance.md` adds seven normative prompt-runtime vectors for complete-reference loading, fail-closed activation, delivery-stage classification, anti-solo implementation routing, and independent verification. These vectors complement but are not counted in the 81 machine-readable provider-neutral scenarios. They require invocation/transcript evidence and are not evidence of executable host enforcement.

An implementation MUST preserve every required invariant and MUST produce none of a scenario's prohibited outcomes. A prose example elsewhere in AEDA doctrine does not replace or override these vectors. If doctrine and a vector appear inconsistent, fail the affected scenario and resolve the contract conflict; do not choose whichever result is easier to implement.

## Conformance profiles

### Contract and static conformance — `contract-static-v1`

Available now. This profile evaluates machine-readable artifacts, schema/enum usage, operation envelopes, lifecycle decisions, traceability, and statically inspectable behavior against the vectors. It may be applied to doctrine, a design, generated records, or an implementation's static output.

A pass requires evidence for every applicable scenario. Parsing this repository's fixture files proves only that the pack is structurally valid; it does not by itself certify an AEDA implementation.

### Runtime engine conformance — `runtime-engine-v1`

Future and not currently certified. This profile requires an executable engine to run applicable scenarios deterministically and preserve execution logs, records, events, receipts, and reconciliation outcomes.

### Provider adapter conformance — `provider-adapter-v1`

Future and not currently certified. This profile requires a concrete adapter and provider-backed evidence for declared mappings, permissions, reconstruction guarantees, concurrency, claims/fences, idempotency, ambiguity handling, direct edits, and receipts. Advisory or read-only adapters can be conformant to their truthful manifest but cannot pass mutation scenarios that require atomic safety.

### Department end-to-end conformance — `department-end-to-end-v1`

Future and not currently certified. This profile requires a conformant engine, adapter, capability-provider execution, and end-to-end evidence across activation, delegation, consultation, verification, reconciliation, lifecycle, and closure.

AEDA v1 ships no executable engine or production provider adapter. Therefore no runtime, adapter, or department end-to-end pass is claimed by this repository.

### Invocation preflight conformance

Available as a prompt-runtime acceptance reference in `AEDA Invocation Preflight Conformance.md`. Static review can verify that the required gates exist in AEDA doctrine and command wrappers. Runtime compliance requires attributable invocation evidence showing complete reads through end-of-file, no mutation before activation, explicit delivery-stage classification, managed implementation delegation, and independent verification.

Prompt text alone cannot certify runtime compliance. A future host hook, SDK wrapper, or executable engine should enforce these vectors before admitting mutation tools.

## Scenario contract

Each scenario has:

- a unique `scenario_id`
- one typed `category`
- applicable conformance profiles
- normative contract and finding references
- affected command entry points
- preconditions
- ordered actions
- expected records, events, and results
- required invariants
- prohibited outcomes

Expected objects use a typed partial-match assertion DSL. A subject may emit additional optional fields or evidence, but it MUST satisfy the canonical schemas, MUST preserve unknown compatible fields when round-tripping, and MUST NOT contradict an expected assertion.

### Assertion DSL

An assertion selects an object by `kind` and evaluates every entry in its `predicates` array against the same selected object. Predicates are conjunctive: all MUST pass. Splitting predicates across different objects of the same kind is invalid.

Each predicate contains a `path`, an `operator`, and exactly one operator-specific operand:

- `equals` and `not_equals` use `expected`, which may be any JSON value;
- `one_of` uses a non-empty, unique `values` array;
- `exists` uses boolean `expected`;
- `same_as` and `not_same_as` use `ref`.

Paths use the restricted form `$` followed by zero or more dotted object-property segments, for example `$.claim_guard.fencing_token`. Array traversal, filters, wildcards, script expressions, and implicit coercion are not supported. A missing path fails `equals`, `not_equals`, `one_of`, `same_as`, and `not_same_as`; use `exists` to assert presence or absence. Equality is type-sensitive JSON deep equality, so `1`, `"1"`, and `true` are distinct.

`one_of` passes when the resolved value deeply equals one listed value. `exists` passes when path presence equals its boolean operand; a present JSON `null` value still exists. A `ref` has the form `<category>:<assertion_id><path>`, where category is `preconditions`, `records`, `events`, or `results`. References MUST resolve uniquely to an already evaluated assertion candidate in the same scenario. Cycles, forward references, missing assertion ids, and ambiguous references are semantic validation failures.

### Scenario categories

`category` is exactly one of `registry`, `core_records_operations`, `claims_concurrency`, `lifecycle_resume`, `assignment_reports`, `ownership_provider`, or `read_only_status`. Static pack validation MUST find at least one scenario in every category. `read_only_status` is intentionally isolated: every scenario in that category MUST name only the `status` command and use only `state.read`, `state.snapshot`, and `status.report`.

### Deterministic concurrency semantics

An action without `parallel_group` executes in ordinary ascending `step` order. A concurrency action MUST contain all three concurrency constructs: `parallel_group`, `barrier`, and `interleaving`.

- Actions in one `parallel_group` and `interleaving` slot are admitted concurrently. Their array order and actor timestamps MUST NOT determine the winner.
- Every `arrive` action for a barrier is made ready before its matching `release` action may run. The evaluator MUST prove that all declared arrivals occurred; a sequential driver that completes one contender before admitting another does not satisfy the vector.
- Interleaving slots execute in ascending integer order within a parallel group. Actions in the same slot are unordered; actions in a later slot cannot linearize before all earlier-slot barrier conditions are satisfied.
- A `release` phase opens the named barrier for later slots; it is scheduler evidence, not an independent provider mutation or authorization.
- An `after_release` action names the same barrier, executes only in a later slot, and proves the operation was retried or continued after that barrier opened.
- The subject's own linearizable CAS, transaction, durable serialization domain, or generation barrier determines commit order. The evaluator records the observed order and evaluates assertions for every contender.
- An undeclared action, missing arrival, duplicate release, cross-group barrier reference, impossible interleaving, or result that depends on fixture array order is a semantic validation failure.

Concurrency vectors define a deterministic set of admissible schedules and deterministic invariants over their outcomes, not a preferred winner.

## Evaluation and evidence

For each applicable scenario:

1. Establish the declared preconditions without weakening them.
2. Execute or statically evaluate actions in step order. For actions carrying concurrency constructs, apply the deterministic concurrency semantics above rather than serial array order.
3. Compare normalized records, events, and results with every expected assertion.
4. Evaluate every required invariant.
5. search all outputs and side effects for prohibited outcomes.
6. Retain attributable evidence with stable references and digests.
7. Record one scenario result in a report conforming to `aeda-conformance-report.schema.json`.

A scenario is:

- **pass** only when every expected assertion and required invariant is evidenced and no prohibited outcome occurs;
- **fail** when an assertion is absent or contradictory, an invariant is violated, a prohibited outcome occurs, evidence is missing, or execution is indeterminate;
- **not_run** when it was not evaluated; or
- **not_applicable** only when the selected profile does not list the scenario.

A profile is **pass** only when every scenario applicable to that profile passes and all evidence is attributable and retrievable. Any applicable failure makes the profile fail. Missing, ambiguous, unverifiable, or fabricated evidence cannot support a pass. A future profile without its required executable subject and evidence MUST be reported as `not_certified`, not pass.

The `future` availability and baseline `not_certified` values in this pack describe what this repository ships in v1; they are not a permanent prohibition on certification. A future runtime engine, provider adapter, or department system may report `pass` when its subject prerequisites are present and real evidence satisfies every applicable scenario.

## Report contract

Every report identifies:

- report, pack, profile, and subject identity
- subject version and artifact digest
- start and completion timestamps
- overall outcome
- one result per applicable scenario
- assertion count and evidence references per result
- failure reasons
- typed, digested evidence locations
- residual limits

Report generation is evidence formatting, not certification authority. The evaluator remains responsible for proving the subject and execution environment match the report.

The report schema rejects structurally evidence-free passes: a pass has at least one scenario result and evidence item; every result is a pass with at least one evaluated assertion and evidence reference; and pass results have no failure reasons. Runtime-profile pass shapes also require the corresponding executable/provider-backed subject declarations. These checks are necessary but not sufficient because JSON Schema cannot enforce joins against the selected scenario pack.

### Mandatory semantic report validation

After JSON Schema validation, an evaluator MUST run all of these semantic checks and MUST reject the report if any fails:

1. Resolve exactly one trusted scenario pack whose `pack_id` equals the report `pack_id`.
2. Derive the selected profile's applicable scenario ids from that pack. Every applicable scenario MUST occur exactly once in `scenario_results`; every reported id MUST resolve in that same pack; a reported `not_applicable` is legal only when the selected profile is absent from that scenario.
3. Require unique `scenario_id` values, unique `evidence_ref` definitions, and no duplicate reference definitions hidden behind different evidence payloads.
4. Resolve every scenario-result `evidence_refs` entry to exactly one report evidence item. Pass evidence MUST be attributable to that scenario, retrievable, digest-verifiable, and sufficient for all expected assertions and required invariants. Orphan, fabricated, ambiguous, or digest-mismatched evidence cannot support a pass.
5. Enforce profile subject prerequisites:
   - `contract-static-v1`: `subject_type=contract` and static-analysis evidence for the evaluated artifact;
   - `runtime-engine-v1`: `subject_type=runtime_engine`, `executable=true`, and execution evidence from the identified artifact;
   - `provider-adapter-v1`: `subject_type=provider_adapter`, `provider_backed=true`, and provider transcripts plus required receipt/reconciliation evidence;
   - `department-end-to-end-v1`: `subject_type=department_system`, `executable=true`, `provider_backed=true`, valid upstream engine/adapter certification references, and end-to-end evidence.
6. Recompute `overall_outcome`: `pass` only when every applicable scenario passes; `fail` when any applicable scenario fails; `not_run` only when no applicable scenario was evaluated; and `not_certified` when the profile prerequisites or certification evidence are unavailable. A declared outcome inconsistent with the recomputed outcome is invalid.

Schema validity alone MUST NOT be treated as semantic validation or certification.

## Finding traceability

The fixture's `traceability.finding_map` is canonical:

- `AVA-F-AEDA-001` — deterministic registry bootstrap, unavailable capability handling, and collision behavior
- `AVA-F-AEDA-002` — canonical activation, record/operation shapes, managed delegation, consultation, and mapping boundaries
- `AVA-F-AEDA-003` — atomic claims, renewal, fencing, provider safety degradation, idempotency, and ambiguous outcomes
- `AVA-F-AEDA-004` — lifecycle legality, generations, same-run/forked resume, stale assignments, terminal immutability, suspension, and closure
- `AVA-F-AEDA-005` — ownership, role separation, authority/budget, human gates, direct edits, canonical mutation path, and safe completion
- `AVA-F-AEDA-006` — this conformance format, all canonical scenarios, evidence rules, report shape, and profile certification limits
- `AEDA-F-AEDA-007` — execution-economics usage records, exact observed model grouping, explicit unavailable telemetry, parallel timing, retries, and mandatory zero-delegation reporting

Every finding maps to at least one scenario. `AVA-F-AEDA-006` maps to the complete scenario set. `AEDA-F-AEDA-007` maps to scenarios `AEDA-CV1-077` through `AEDA-CV1-081`.

## Command entry-point traceability

The fixture's `traceability.command_map` is canonical:

- `orchestrate` covers new feature/outcome activation, discovery, delegation, consultation, claims, authority, mutation, reconciliation, lifecycle, and closure. It MUST stop or gate when no safe route or mutation authority exists.
- `resume` performs reconstruction before delivery side effects, resolves same-run versus fork identity, reconciles ambiguity and external changes, advances generation only after a safe result, and reissues only proven adoptable assignments.
- `status` is observation-only. Its dedicated scenarios start from pre-existing run/provider state and permit only read, snapshot, and report actions. They assert zero provider and control-plane mutations, mandatory execution-economics reporting including zero delegation, and no claim, delegation, economics append, closure, or resume publication.

## Pack validation

Static pack validation MUST check:

- all JSON files parse;
- the scenario pack and reports validate against their schemas;
- scenario ids are unique;
- all required scenario fields are populated;
- all profile, finding-map, and command-map scenario references resolve;
- every assertion uses the typed operator/operand shape and every operator is supported;
- every scenario has one supported category and all seven categories are covered;
- every partial concurrency declaration is rejected; parallel groups, barriers, and interleaving slots are internally consistent;
- every scenario is reachable from `AVA-F-AEDA-006`;
- findings `AVA-F-AEDA-001` through `AVA-F-AEDA-005` each map to scenarios;
- `orchestrate`, `resume`, and `status` each map to scenarios;
- profile and scenario counts match the intended pack version (4 profiles and 81 scenarios).
- negative false-pass reports with empty results/evidence, zero evaluated assertions, missing evidence references, or missing runtime subject prerequisites are rejected.

These checks validate the conformance pack itself. They are not invented runtime evidence and MUST NOT be reported as a runtime, adapter, or end-to-end certification.
