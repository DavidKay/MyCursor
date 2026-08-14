# AEDA Execution Economics and Reporting

Version: 1.0  
Status: Canonical v1

## Purpose and boundary

This reference defines factual execution-usage recording and human reporting for AEDA runs and delegated executions. It does not select, recommend, escalate, or automatically route models.

AEDA records only telemetry exposed by the invocation host, capability provider, or another attributable source. It MUST NOT infer token counts from text length, invent prices, convert an unavailable charge to zero, or imply that Cursor or any other host exposes billing or token telemetry when it does not.

The detailed ledger is provider-backed operational state. Human-facing status and closure output is a concise aggregate grouped by the concrete model identifier exactly as observed.

## Canonical records

The normative field types and record-kind integration are in `AEDA Core Record Schemas.md`.

### Invocation usage record

One immutable `invocation_usage` record describes one completed or terminally observed invocation:

```yaml
invocation_usage:
  schema_version: 1
  invocation_usage_id: usage:<opaque>
  run_id: Ref<Run>
  assignment_id: Ref<Assignment>?
  assignment_attempt_id: Ref<AssignmentAttempt>?
  capability_id: CapabilityId?
  capability_provider_id: string
  specialist_family_member_id: string?
  effective_instance_id: string
  concrete_model_id: string | null
  invocation_ordinal: integer
  started_at: timestamp
  ended_at: timestamp
  elapsed_milliseconds: integer
  terminal_outcome: succeeded | failed | cancelled | timed_out | interrupted | ambiguous | unknown
  retry_of_invocation_usage_id: Ref<InvocationUsage>?
  telemetry:
    source: host | capability_provider | operational_provider | user | other
    source_ref: string
    availability: measured | partial | unavailable
    confidence: high | medium | low | unavailable
  tokens:
    input: integer | null
    output: integer | null
    other: integer | null
  cost:
    availability: measured | estimated | unavailable
    amount: number | null
    currency: string | null
    basis: string
    source: string
  recorded_at: timestamp
```

Rules:

- `invocation_usage_id` is stable and idempotent for the observed invocation.
- Delegated execution requires `assignment_id` and `assignment_attempt_id`; both are absent for an undelegated control-plane invocation. Attempt identity correlates retries without redefining the assignment.
- `capability_provider_id`, optional concrete member, and `effective_instance_id` identify the actual execution route. A specialist-family provider requires `specialist_family_member_id`.
- `concrete_model_id` is copied exactly from attributable telemetry. If no concrete model identifier is exposed, it is `null` and the run aggregate increments `unavailable_model_identifier_count`; AEDA MUST NOT substitute a family name, `"unknown"`, or a recommended model.
- `invocation_ordinal` starts at `1` and increases by exactly one within `(run_id, effective_instance_id)`.
- `elapsed_milliseconds` is the non-negative observed difference between end and start, subject only to documented source precision.
- A retry names the immediately retried invocation through `retry_of_invocation_usage_id`. The predecessor belongs to the same run and, when delegated, the same assignment; the link is acyclic. The first invocation has no retry link.
- Token fields are independently nullable. `null` means unavailable, not zero. A measured zero is valid only when the source explicitly reports zero.
- `cost.availability: measured | estimated` requires a non-negative `amount`, ISO 4217 uppercase `currency`, non-empty calculation or charge `basis`, and attributable `source`. `estimated` MUST say why it is an estimate. `unavailable` requires `amount: null`, `currency: null`, and a basis/source explaining unavailability.
- `telemetry.availability: unavailable` requires all token counts null and cost unavailable. `partial` permits only the fields actually exposed.
- Terminal outcome records invocation termination, not assignment or run completion.

### Run execution economics record

One immutable `run_execution_economics` record is published for each status or closure observation:

```yaml
run_execution_economics:
  schema_version: 1
  run_execution_economics_id: economics:<opaque>
  run_id: Ref<Run>
  provider_snapshot_id: Ref<ProviderSnapshot>
  observed_state_digest: string
  period_started_at: timestamp
  period_ended_at: timestamp
  run_wall_clock_elapsed_milliseconds: integer
  delegation_count: integer
  invocation_count: integer
  model_aggregates:
    - concrete_model_id: string
      invocation_count: integer
      distinct_assignment_count: integer
      retry_count: integer
      cumulative_execution_milliseconds: integer
      available_tokens:
        input: integer
        output: integer
        other: integer
      unavailable_token_counts:
        input: integer
        output: integer
        other: integer
      measured_cost_totals:
        - amount: number
          currency: string
      estimated_cost_totals:
        - amount: number
          currency: string
      unavailable_cost_count: integer
  unavailable_model_identifier_count: integer
  recorded_at: timestamp
```

Aggregation rules:

1. Group only non-null records by exact `concrete_model_id`; do not normalize aliases or merge model families.
2. `invocation_count` counts ledger records. `distinct_assignment_count` counts unique non-null assignment ids. `retry_count` counts records with a retry link.
3. `cumulative_execution_milliseconds` sums invocation elapsed durations. It MAY exceed `run_wall_clock_elapsed_milliseconds` when invocations overlap.
4. Each available token total sums only non-null values. Each unavailable count reports how many included invocations lacked that token field. Unknown is never added as zero.
5. Measured and estimated costs remain separate. Aggregate each currency independently; a model with multiple currencies has one entry per currency in the applicable totals array. Costs MUST NOT be converted unless an attributable conversion record is explicitly available.
6. `unavailable_cost_count` counts invocations whose cost availability is `unavailable`.
7. `unavailable_model_identifier_count` counts retained invocation records whose concrete model id is null because the source did not expose it. They are not silently assigned to an `"unknown"` model group.
8. Zero delegation requires `delegation_count: 0`, empty model aggregates when no conformant invocations exist, explicit unavailable counts as observed, and a mandatory human summary. It does not waive reporting.

## Runtime collection

At invocation termination, the execution host or participant returns the attributable fields it actually exposes. AEDA or the delegated participant normalizes those facts, appends one immutable usage record through the adapter, and reconciles it into the next provider snapshot. Missing billing or token telemetry is recorded as unavailable. Collection failure MUST NOT be disguised as zero use and does not by itself change assignment outcome.

A status operation remains read-only. It reconstructs retained usage records, computes a report-local aggregate, and reports it without appending an economics record or mutating the provider. A mutation-capable orchestration or closure path MAY append the immutable aggregate after the referenced complete snapshot is reconciled.

## Ownership, retention, and privacy

- The telemetry source owns the observed measurements.
- The participant owns truthful transmission of its invocation facts.
- AEDA owns canonical normalization and aggregate calculation.
- The adapter owns faithful persistence and reconstruction, not pricing truth.
- The operational provider retains detailed usage records and published aggregates under the run's retention policy.
- Human output omits prompts, responses, secrets, and provider-native billing payloads. Source references and basis text must be sufficient for audit without exposing sensitive material.

## Budget consumption

Usage recording and budget enforcement are related but distinct:

- A measured or estimated amount consumes a compatible cost budget only when the budget defines the same basis and currency.
- Exposed token counts consume a token budget only when that token dimension is the configured basis.
- Unavailable telemetry never consumes zero and never proves remaining budget. When a hard limit requires unavailable telemetry, AEDA must fail closed for additional budgeted execution, use a separately authorized conservative reservation, or open a precise human gate.
- Retry invocations consume budget independently when usage is measured or validly estimated.
- Resume carries prior consumption forward. It does not recalculate unknowns as zero.

## Mandatory human report

Every AEDA status and closure response includes `Execution economics`, including read-only status, zero delegation, and unavailable-cost cases. The section reports:

- run wall-clock elapsed;
- delegation and invocation counts;
- one concise row or bullet per exact concrete model with invocation count, distinct assignments, retries, cumulative execution time, available token totals plus unavailable counts, measured cost totals, estimated cost totals, and unavailable-cost count;
- unavailable concrete-model count; and
- telemetry limits, including which fields were unavailable and their source.

The detailed per-invocation ledger remains provider-backed. The report MUST NOT claim billing precision beyond the source's availability and confidence.

## Conformance boundary

Static fixtures can verify record shape, aggregation rules, read-only reporting, and non-fabrication. They do not certify that a runtime, provider adapter, Cursor, or another host exposes model, token, or billing telemetry. Runtime and adapter certification require real attributable execution/provider evidence.
