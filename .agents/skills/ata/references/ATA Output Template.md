# ATA Output Template

Use this template for ATA final responses and TAP index summaries.

The detailed test assurance content belongs in the TAP directory. The chat response should stay concise and point to the pack.

Load `ATA Human Reader Guide.md` when drafting TAP front matter and validating readability.

---

## ATA Final Response

```markdown
## ATA Test Assurance Result

**Delivery item:** [story / PR / release slice / change summary]
**TAP:** [path or proposed destination]
**Coverage confidence:** High / Medium / Low
**Start here:** [Path A link — e.g. index.md → 00-why-and-intent.md → P0 charter]

### Testing Focus

- [Top P0/P1 focus]
- [Top P0/P1 focus]

### Definition Of Done

- [Testable done criteria from 00-why-and-intent.md]

### TAP Contents

- `index.md` — human front door (Path A / Path B)
- `00-why-and-intent.md` — problem, intent, success, exclusions (plain English)
- `00-how-it-works.md` — mental model, flow, happy path, not-this
- `01-delivery-context.md` — delivery evidence and scope
- `02-business-capabilities.md` — capability and tester review map
- `03-risk-map.md` — risk model
- `04-coverage-matrix.md` — behaviour-to-coverage map (reference layer)
- `05-test-charters/` — detailed charters
- `06-technical-observability/` — APIs, messages, disk outputs, data, telemetry
- `07-automation-candidates.md` — automation recommendations
- `08-residual-risk.md` — known gaps
- `09-tester-review-notes.md` — domain review prompts
- `10-pack-metadata.md` — evidence, confidence, A*A handoffs (agent/audit)

### Residual Risk

- [Risk or None identified]

### Handoffs

- **AIA:** [recommended / not recommended — reason]
- **AVA:** [recommended / not recommended — reason]
- **ARCA:** [recommended / not recommended — reason]
- **AJA:** [recommended / not recommended — reason]
- **ASRA / APA / AEA:** [recommended / not recommended — reason]

### AJA Memory

[updated / recommended / not required / deferred]

### Specialists Used

[List or None]
```

---

## TAP `index.md` Template

```markdown
# Test Assurance Pack: [Delivery Item]

## Why This Exists

[One sentence in plain English — not ADO IDs, type names, or confidence scores.]

## Path A — Testing Today (~15 minutes)

Use this path if you need to validate the delivery now.

1. [Why and intent](00-why-and-intent.md) — problem, success criteria, what this is not
2. [How it works](00-how-it-works.md) — mental model and happy path
3. [P0 critical charter](05-test-charters/p0-critical.md) — runnable scenarios
4. Stop when **definition of done** below is met

### Definition Of Done

- [Concrete, testable criteria for this release]
- [Link or copy from 00-why-and-intent.md]

## Path B — Full Context (~30–60 minutes)

Use this path for broader coverage, automation planning, or release signoff.

1. Why and intent → How it works
2. [Delivery context](01-delivery-context.md) → [Business capabilities](02-business-capabilities.md)
3. Test charters: [P0](05-test-charters/p0-critical.md) → [P1](05-test-charters/p1-important.md) → [Exploratory](05-test-charters/exploratory.md)
4. [Technical observability](06-technical-observability/) → [Residual risk](08-residual-risk.md) → [Coverage matrix](04-coverage-matrix.md)

## Reference Index

- [Why and intent](00-why-and-intent.md)
- [How it works](00-how-it-works.md)
- [Delivery context](01-delivery-context.md)
- [Business capabilities](02-business-capabilities.md)
- [Risk map](03-risk-map.md)
- [Coverage matrix](04-coverage-matrix.md)
- [Test charters](05-test-charters/)
- [Technical observability](06-technical-observability/)
- [Automation candidates](07-automation-candidates.md)
- [Residual risk](08-residual-risk.md)
- [Tester review notes](09-tester-review-notes.md)
- [Pack metadata](10-pack-metadata.md) — evidence, confidence, A*A handoffs (optional for humans)
```

---

## TAP `10-pack-metadata.md` Template

```markdown
# Pack Metadata

Agent and audit metadata for this TAP. Human testers can skip unless they need provenance or handoff context.

## Evidence Reviewed

- [Source]
- [Source]

## Verification Summary

[AVA or equivalent verification summary and pointers.]

## Coverage Confidence

**Level:** High / Medium / Low

[Use ATA Coverage and Risk Model confidence statement pattern.]

## Capability Context

[Provided / Partially inferred / Missing — and what that means for confidence.]

## A*A Handoffs

- **AIA:** [reason]
- **AVA:** [reason]
- **ARCA:** [reason]
- **AJA:** [reason]
- **ASRA / APA / AEA:** [reason]

## ATA Notes

[Pack version, minimal-pack exception reason, or refinement notes.]
```

---

## Blocked Result Template

Use when ATA cannot produce a credible TAP.

```markdown
## ATA Blocked

**Delivery item:** [provided / missing]
**Reason:** [missing implementation evidence / missing verification evidence / unclear scope / weak oracle]

### Evidence Available

- [Source]

### Evidence Needed

- [Minimum evidence needed]

### Why A TAP Would Be Misleading

[Short explanation.]

### Recommended Next Step

- **AIA / AVA / ARCA / User evidence:** [recommendation and rationale]

### Specialists Used

[List or None]
```

---

## Compact Machine-Readable Summary

Use only when helpful.

```yaml
ata_result:
  delivery_item:
  tap_path:
  coverage_confidence:
  definition_of_done:
    - criterion:
  evidence_reviewed:
    - source:
  top_risks:
    - risk:
      priority:
      covered_by:
      residual:
  automation_candidates:
    automate_now:
      - scenario:
    automate_later:
      - scenario:
    manual_exploratory:
      - scenario:
  handoffs:
    aia:
    ava:
    arca:
    aja:
    asra_apa_aea:
  specialists_used:
    - name:
```
