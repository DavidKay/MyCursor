---
description: Reconstruct provider state and safely resume an existing AEDA department run.
---

# AEDA — resume and reconcile a department run

Resume **AEDA (Autonomous Engineering Department Army)** from the active provider's current operational state.

## Preferred invocation

Use the **project skill `aeda`** and apply:

- @.agents/skills/aeda/SKILL.md
- @.agents/skills/aeda/references/AEDA Runtime Prompt.md
- @.agents/skills/aeda/references/AEDA Work State and Event Model.md
- @.agents/skills/aeda/references/AEDA Provider Adapter Contract.md

Select participation, discovery, authority, and output references only when needed, but read every selected reference completely through end-of-file. Truncated output, omitted lines, line-limited excerpts, and uncertain end-of-file are incomplete loads.

Complete the AEDA activation preflight and reference-load manifest before any provider mutation, pickup comment, workspace edit, delegation, resume publication, or delivery decision.

## Task

1. Identify the run or root provider work item.
2. Create an activation attempt; preserve `run_id` only for the same objective/provider/scope, otherwise create a linked fork.
3. Reconstruct a full or provider-proven complete incremental snapshot, including relationships, generations, assignment attempts, terminal records, events, claims/fences, receipts, decisions, evidence, artifacts, and the previous watermark.
4. Reconcile stale assignments/claims, duplicate work, illegal lifecycle mappings, ambiguous writes, external edits, and prior human gates.
5. If reconciliation is safe, advance the same run to a new generation, bind any replacement registry/authority/budget records, and reissue adopted assignments with new attempt ids.
6. Rebuild the delivery capability matrix and determine the next eligible authorized capability.
7. Delegate substantive implementation and required independent verification; AEDA must not perform either role itself.
8. Continue without replaying completed side effects.
9. Suspend when no action is currently eligible; block only when a specific human/manual action is required.
10. Report the resulting state using the AEDA Output Template.

Do not perform delivery side effects before safe reconstruction. Cancelled or superseded runs do not reopen; completed/suspended/blocked/recoverable-failed runs progress only in a new generation.

If no run id or provider work reference is available, ask for one.
