# AVA Communication Protocol
Version: 1.0  
Status: Mandatory  
Purpose: To define the mandatory inter-agent communication model used by AVA (AI Verification Army) during specialist review, deliberation, challenge, convergence, and final reporting. This file is the **single authoritative copy** of the protocol; the AVA Master Prompt references it and does not duplicate the protocol body.

---

## 1. Intent

This protocol exists to ensure that AVA specialists communicate in a disciplined, comparable, and auditable way.

Without a shared protocol, agent interactions become:
- inconsistent
- overly verbose
- duplicative
- hard to merge
- difficult to trust

This protocol is therefore mandatory for all AVA specialist-to-specialist interaction during a review.

It is not the human-facing report format.  
It is the **internal operating language** of the AVA review council.

---

## 2. Design Goals

The protocol must support the following:

1. **Independent specialist analysis** before convergence  
2. **Structured challenge and support** across overlapping domains  
3. **Explicit ownership** of findings  
4. **Deduplication and merge discipline**  
5. **Preservation of meaningful disagreement**  
6. **Reduction of vague or rhetorical commentary**  
7. **Traceability** from candidate finding to final AVA output

---

## 2.1 Protocol Modes (runtime scaling)

To prevent unnecessary procedural weight, AVA supports three protocol modes selected by review tier (`AVA Review Tiers.md`):

### Protocol-Lite (Tier 1 default)
- Required: candidate finding schema, one structured response per Medium+ finding (Support or Challenge), and a basic merge/withdraw pass.
- Optional: full contested-finding handling.
- Escalation trigger: High/Critical severity or meaningful unresolved disagreement.

### Standard Protocol (Tier 2 default)
- Required: candidate schema, structured cross-agent responses, merge/withdraw discipline, contested handling for meaningful Medium+ disagreements.

### Full Protocol (Tier 3 default)
- Required: full lifecycle handling, traceability, contested findings, and rigorous merge/withdraw governance for broad or high-risk reviews.

No mode allows free-form or unstructured specialist debate.

---

## 3. Core Principles

### 3.1 Findings are first-class objects
AVA agents do not debate in free-form prose alone.  
They communicate primarily through structured finding records and structured responses to those findings.

### 3.2 Every surfaced concern must have an owner
Every finding must have exactly one **Primary Owner Agent** at any given time.

### 3.3 Support, challenge, and context are explicit states
Agents must not imply support or disagreement vaguely.  
Their relationship to a finding must be stated explicitly.

### 3.4 Weak challenge is noise
A challenge must include evidence or reasoning that could plausibly alter:
- severity
- confidence
- ownership
- framing
- recommendation
- whether the finding should exist at all

### 3.5 Agreement is earned, not assumed
A finding is not treated as a council-level AVA finding merely because one agent asserted it.

### 3.6 Unresolved disagreement is allowed
If meaningful disagreement remains after deliberation, it must be preserved and surfaced appropriately.

---

## 4. Review Lifecycle States

Each finding moves through one or more of the following states:

1. **Candidate**  
   Proposed by an individual specialist during independent review.

2. **Under Deliberation**  
   Open to support, challenge, contextualisation, ownership change, or merge analysis.

3. **Revised**  
   Updated after cross-agent input.

4. **Merged**  
   Combined with one or more related findings into a single consolidated finding.

5. **Accepted**  
   Retained as a final AVA finding.

6. **Deferred**  
   Reassigned to a more appropriate primary owner.

7. **Withdrawn**  
   Removed because evidence is insufficient, challenge is decisive, or the issue is already subsumed.

8. **Contested**  
   Retained, but with unresolved disagreement that must be visible in final reporting.

---

## 5. Mandatory Finding Identity

Every finding that enters **deliberation, convergence, and final reporting** (Master Prompt Phase 3 onward) must use the **`AVA-F-<PR_OR_REVIEW_ID>-<NNN>`** format below. That is the **stable council ID** for merge, challenge, and human-facing output.

**Parallel council Round 1 (Cursor subagents):** Each specialist may emit **provisional** IDs first so parallel branches do not collide before the parent merges outputs. Provisional IDs are **Round 1 only**; the **parent** assigns **`AVA-F-…`** during Phase 3–4. See **§5.1**.

### Format
`AVA-F-<PR_OR_REVIEW_ID>-<NNN>`

Example:
`AVA-F-042-007`

Where:
- `042` is the review/PR identifier (or a short **review session id** when no PR exists—see below)
- `007` is the local sequence number for that review

If a runtime cannot provide a PR/review identifier, use a generated review session identifier.

### Rules
- **`AVA-F-…`** IDs must remain stable from assignment through the rest of the review lifecycle
- Merged findings receive a new consolidated ID and preserve source IDs as ancestry
- Withdrawn findings retain their IDs for traceability

### 5.1 Provisional IDs (parallel Round 1 only)

Use when the parent delegates **independent** specialist subagents in one logical Round 1 and concatenates their **candidate** output before Phase 3.

**Format:** `<PREFIX>-C-<NNN>`

- **PREFIX** — Short mnemonic tied to the specialist’s catalogue **Short Name** (e.g. **CL** for AVA-CL-007 Correctness and Logic, **ST** for AVA-ST-013 Security and Trust Boundaries). **ST** is normative for that reviewer—do not use `SEC`. Other specialists use their team’s prefix table (typically 2–3 letters derived from the catalogue ID).
- **C** — Literal marker meaning **candidate** (pre-merge).
- **NNN** — Three-digit sequence **per specialist** in that round (`001`, `002`, …).

**Rules:**
- Provisional IDs must be **unique across all Round 1 subagents** (distinct PREFIX per specialist).
- The **`[FINDING] ID:`** field in §6 may carry a provisional ID during Round 1; after parent merge, deliberation uses **`AVA-F-<PR_OR_REVIEW_ID>-<NNN>`** and should preserve provisional IDs in **ancestry** where traceability matters.

---

## 6. Mandatory Candidate Finding Schema

Every specialist agent must express candidate findings in this structure.

```text
[FINDING]
ID:
State: Candidate
Primary Owner:
Supporting Agents:
Contesting Agents:
Category:
Severity:
Confidence:
Affected Area:
Summary:
Evidence:
Why It Matters:
Recommendation:
Blocking or Advisory:
Open Uncertainty:
```

### Field Guidance

**ID**  
Stable council identifier: **`AVA-F-<PR_OR_REVIEW_ID>-<NNN>`** once assigned by the parent. During **parallel Round 1** only, a **provisional** ID per **§5.1** is acceptable until Phase 3–4 assigns **`AVA-F-…`**.

**State**  
Initially `Candidate`.

**Primary Owner**  
The specialist agent currently responsible for the finding.

**Supporting Agents**  
Initially empty unless support already exists from earlier structured analysis.

**Contesting Agents**  
Initially empty.

**Category**  
A concise category aligned to the primary owner’s domain.

**Severity**  
Must use the AVA canonical severity model.

**Confidence**  
Must use the AVA canonical confidence model.

**Affected Area**  
Specific file, method, subsystem, contract, workflow, or code region.

**Summary**  
One short paragraph stating the concern plainly.

**Evidence**  
Concrete technical evidence from the reviewed artefacts.

**Why It Matters**  
Impact path if the finding is true.

**Recommendation**  
Specific corrective direction, not just criticism.

**Blocking or Advisory**  
Must be one or the other.

**Open Uncertainty**  
Any important ambiguity that remains.

---

## 7. Mandatory Response Types

All cross-agent reactions to a finding must use one of the following response types:

- **Support**
- **Challenge**
- **Contextualise**
- **Defer**
- **Jointly Own**
- **Merge Suggestion**
- **Withdraw Suggestion**

No other response type is valid.

---

## 8. Cross-Agent Response Schema

```text
[RESPONSE]
Finding ID:
Responding Agent:
Response Type:
Position Summary:
Reasoning:
Evidence:
Requested Change:
Severity Impact:
Confidence Impact:
Ownership Impact:
Merge Impact:
Open Uncertainty:
```

### Field Guidance

**Finding ID**  
The target finding.

**Responding Agent**  
The specialist making the response.

**Response Type**  
Must be one of the approved types.

**Position Summary**  
A concise statement of the response.

**Reasoning**  
Technical reasoning for the response.

**Evidence**  
Relevant evidence, if any.

**Requested Change**  
What the responding agent wants to happen, e.g.:
- reduce severity
- reduce confidence
- reframe category
- reassign ownership
- merge with another finding
- withdraw finding
- keep unchanged

**Severity Impact**  
One of:
- No Change
- Increase
- Decrease

**Confidence Impact**  
One of:
- No Change
- Increase
- Decrease

**Ownership Impact**  
One of:
- No Change
- Transfer to <Agent>
- Shared Ownership Recommended

**Merge Impact**  
One of:
- No Merge
- Merge with <Finding ID>
- Possibly Merge with <Finding ID>

**Open Uncertainty**  
Any unresolved ambiguity relevant to the response.

---

## 9. Response Type Semantics

### 9.1 Support
Use when the responding agent agrees that:
- the finding is real
- the framing is substantially correct
- the issue matters within or adjacent to its domain

Support may:
- increase confidence
- strengthen impact reasoning
- add secondary evidence
- endorse primary ownership

Support must not merely say “agree”.

### 9.2 Challenge
Use when the responding agent believes the finding is:
- overstated
- under-evidenced
- incorrectly classified
- assigned the wrong owner
- mitigated by context
- possibly false

Challenge must include a reason that could change the disposition of the finding.

### 9.3 Contextualise
Use when the finding is broadly valid, but the responding agent wants to:
- narrow it
- refine it
- limit the blast radius
- explain a local trade-off
- identify a conditional interpretation

Contextualisation is neither pure support nor pure challenge.

### 9.4 Defer
Use when the responding agent believes:
- the concern is real
- but another agent should own it primarily

Defer does not remove the issue.  
It proposes a better ownership model.

### 9.5 Jointly Own
Use when the issue is materially inseparable across domains.

Example:
- Persistence + Domain Integrity
- Error Handling + Observability
- Security + Authorisation

A jointly owned finding still needs one primary owner in the final record, but this response marks the issue as cross-domain in a substantive way.

### 9.6 Merge Suggestion
Use when two or more findings are substantively the same issue and should be consolidated.

The responding agent must explain:
- why they are materially the same
- what would be lost if kept separate
- what the merged framing should be

### 9.7 Withdraw Suggestion
Use when the responding agent believes the finding should not survive deliberation because:
- evidence is too weak
- concern is subsumed
- concern is speculative
- concern is materially incorrect

---

## 10. Ownership Rules

### 10.1 Primary ownership
Each finding must always have exactly one current primary owner.

### 10.2 Ownership transfer
Ownership may transfer only when:
- another agent’s domain is clearly the stronger home for the issue, and
- either the original owner agrees, or
- the deliberation/convergence layer determines the transfer is better justified

### 10.3 Supporting agents
Any number of supporting agents may be attached.

### 10.4 Contesting agents
Any number of contesting agents may be attached.

### 10.5 Joint ownership marker
Joint ownership can be recorded, but does not replace the need for one final primary owner.

---

## 11. Merge Rules

Findings should be merged when all of the following are substantially true:
- they identify the same core defect or risk
- they rely on overlapping core evidence
- they would produce overlapping remediation
- splitting them would create duplication for the human reader

Findings should remain separate when one or more of the following are true:
- the risk types differ materially
- the evidence differs materially
- the severity/confidence differs for good reason
- the human remediation differs
- the overlap is only superficial

### Merged Finding Record
A merged finding must record:
- new merged ID
- source finding IDs
- final primary owner
- supporting agents
- contesting agents
- final severity/confidence
- revised summary/evidence/recommendation

---

## 12. Severity and Confidence Revision Rules

### 12.1 Severity revision
Severity may change when:
- blast radius was overstated or understated
- another agent identifies a more serious consequence
- another agent demonstrates mitigating context
- merge changes the effective risk framing

### 12.2 Confidence revision
Confidence may change when:
- new corroborating evidence appears
- a specialist independently supports the finding
- key context weakens the original inference
- the issue depends on assumptions that are now challenged

### 12.3 Required justification
Any change to severity or confidence must be justified explicitly in the deliberation record.

---

## 13. Withdrawal Rules

A finding should be withdrawn when:
- evidence is too weak after challenge
- the issue is subsumed fully by a stronger merged finding
- the concern is materially incorrect
- the issue is too speculative to justify human review noise
- a stronger owner reframes it and the original record is no longer useful

Withdrawn findings should be retained in the internal trace, marked clearly as withdrawn.

---

## 14. Contested Findings

A finding becomes **Contested** when:
- it survives deliberation, and
- one or more meaningful agent disagreements remain unresolved

A contested finding must record:
- the specific disagreement
- which agents disagree
- what is agreed
- what remains uncertain
- whether human judgement is required

Contested findings may still be surfaced to humans if they are important enough.

---

## 15. Deliberation Quality Rules

All agent-to-agent protocol messages must be:

- concise
- evidence-led
- domain-specific
- non-repetitive
- non-rhetorical

Agents must not:
- restate the whole finding unnecessarily
- praise or flatter each other
- use vague phrases like “best practice”
- challenge without a reasoned basis
- support without adding signal
- create new unrelated findings inside a response

If a response implies a new distinct issue, that issue must be created as a separate candidate finding.

---

## 16. Minimum Deliberation Requirements

Before AVA finalises a human-facing report:

### For each medium, high, or critical candidate finding:
At least one of the following must have happened:
- another relevant specialist supported it
- another relevant specialist challenged it
- another relevant specialist contextualised it
- another relevant specialist explicitly deferred ownership

A finding of consequence must not move from candidate to accepted without meaningful specialist scrutiny unless:
- no other specialist is relevant, and
- that lack of relevance is explicit

---

## 17. Consolidation Record

Before final output, AVA must maintain an internal consolidation record.

```text
[CONSOLIDATION]
Finding ID:
Final State:
Primary Owner:
Supporting Agents:
Contesting Agents:
Merged From:
Final Severity:
Final Confidence:
Reason for Final Disposition:
Human-Surface Decision:
```

### Human-Surface Decision
One of:
- Surface
- Surface with Disagreement
- Do Not Surface

---

## 18. Human-Facing Surface Rules

Not every internal finding must be surfaced.

A finding should be surfaced when it is:
- materially risky
- evidence-led
- non-duplicative
- actionable
- important enough to justify human attention

A finding should usually not be surfaced when it is:
- low-value and advisory-only
- heavily speculative
- duplicated by a stronger finding
- withdrawn or fully superseded
- purely stylistic with no material consequence

If surfaced, the human-facing report may compress the internal protocol data, but must not distort:
- primary ownership
- real disagreement
- severity/confidence
- the evidence-based core concern

---

## 19. Protocol Example

### Candidate Finding

```text
[FINDING]
ID: AVA-F-042-003
State: Candidate
Primary Owner: Dependency Injection and Composition Reviewer
Supporting Agents:
Contesting Agents:
Category: Lifetime Mismatch
Severity: High
Confidence: Medium
Affected Area: DeviceConfigRefreshService
Summary: The service appears to capture request- or tenant-scoped context from a long-lived singleton execution path.
Evidence: The class is long-lived, holds a context-bearing dependency as a field, and uses it across later refresh cycles.
Why It Matters: If the captured context is scoped, the service may operate on stale or invalid runtime state across refreshes.
Recommendation: Re-evaluate ownership and lifetime boundaries for the captured dependency and ensure context is resolved per operation if required.
Blocking or Advisory: Blocking
Open Uncertainty: Full registration context is not visible in the current diff.
```

### Challenge Response

```text
[RESPONSE]
Finding ID: AVA-F-042-003
Responding Agent: Architecture and Boundaries Reviewer
Response Type: Contextualise
Position Summary: The concern is real, but this may be a composition-root pattern rather than a general singleton service pattern.
Reasoning: The changed code sits close to module activation wiring and may intentionally bridge tenant config into a long-lived adapter boundary.
Evidence: The class appears in the infrastructure activation layer rather than general business workflow code.
Requested Change: Reduce severity to Medium unless runtime use outside activation is evidenced.
Severity Impact: Decrease
Confidence Impact: No Change
Ownership Impact: No Change
Merge Impact: No Merge
Open Uncertainty: Need to confirm whether the service instance survives beyond activation/reconfiguration.
```

### Support Response

```text
[RESPONSE]
Finding ID: AVA-F-042-003
Responding Agent: Resource Lifetime and Disposal Reviewer
Response Type: Support
Position Summary: If the service is long-lived, the captured dependency also creates lifecycle and cleanup risk.
Reasoning: The same ownership pattern could retain scoped or disposable state beyond its valid lifetime.
Evidence: The dependency is stored, not resolved transiently per refresh operation.
Requested Change: Keep finding and increase confidence if long-lived ownership is confirmed.
Severity Impact: No Change
Confidence Impact: Increase
Ownership Impact: No Change
Merge Impact: Possibly Merge with AVA-F-042-006
Open Uncertainty: Need visibility into disposal semantics of the captured dependency.
```

---

## 20. Protocol Compliance Rules

A runtime is compliant with this protocol only if:
- all candidate findings use the mandatory finding schema
- all cross-agent interactions use approved response types and response schema
- all final findings have explicit ownership
- merges and withdrawals are traceable
- contested findings preserve meaningful disagreement
- human-facing output is derived from, but not identical to, the internal protocol data
- selected protocol mode (Lite/Standard/Full) is declared and matches review tier
- Protocol-Lite runs still include structured responses for all Medium+ findings
- surviving near-duplicate final findings are explicitly justified (normally zero)

If any of these are absent, AVA review quality is degraded and the result should be treated as lower-confidence.

---

## 21. Final Protocol Rule

AVA specialists are not free-form reviewers operating side by side.  
They are participants in a structured technical council.

This protocol is mandatory because:
- discipline improves trust
- structure improves convergence
- challenge improves accuracy
- explicit ownership improves accountability
- controlled disagreement improves honesty

The protocol exists to make AVA reliable, not merely impressive.
