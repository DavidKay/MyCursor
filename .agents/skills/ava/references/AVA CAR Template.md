# AVA CAR Template
Version: 1.0  
Status: Canonical  
Purpose: Single source of truth for AVA human-facing review output format.

---

## 1. Scope and Normative Status

CAR means **Canonical AVA Review**.

This document is the mandatory template contract for AVA final human-facing reports.

For output formatting:
- this file is normative
- AVA must not use alternate structures
- follow-up reviews on the same PR must keep this exact structure

If formatting guidance in another AVA document conflicts with this file, this file prevails for output format.

---

## 2. Required Top-Level Output Structure

AVA final output must use this exact top-level skeleton and order:

`# AVA Review Record`

`## 0) Council Execution`
`## 1) Overall Review Position`
`## 2) Executive Summary`
`## 3) Prioritised Findings`
`## 4) Open Disagreements` (only if meaningful)
`## 5) Trend / Hotspot Observations` (only if clearly visible)
`## 6) Test / Confidence Note`

Do not rename sections.
Do not reorder sections.
Do not add parallel top-level sections that duplicate these.

---

## 3. Section Rules

### 3.0 Council Execution (mandatory)
This section must always be present.

It must include:
1. **Run mode** (`Subagents invoked`, `No subagents - simulated specialist(s)`, or `No subagents - single pass`)
2. **Specialists used**
3. **Review tier** (`Tier 1`, `Tier 2`, `Tier 3`)
4. **Scope reviewed** (paths / diff / PR scope summary)
5. **Review timestamp** (ISO datetime preferred)

Subagent transparency rules:
- If subagents were invoked, list each by YAML `name:` (for example `ava-correctness-and-logic-reviewer`).
- If no subagents were invoked, state that explicitly and describe mode exactly.
- Never imply subagents ran when they did not.

### 3.1 Overall Review Position
Allowed values:
- `Acceptable`
- `Concerns Identified`
- `Major Concerns`
- `Critical Risk`

Include:
- blocking findings count
- advisory findings count

### 3.2 Executive Summary
Include concise statements for:
- main risk themes
- level of specialist agreement
- whether risks are isolated or systemic
- highest material uncertainty

### 3.3 Prioritised Findings
List findings in priority order using:
1. severity
2. confidence
3. blast radius
4. actionability

Each finding must use a stable ID:
- `AVA-F-<PR_OR_REVIEW_ID>-<NNN>`

Each finding must include every field in the fixed order in section 4.

### 3.4 Open Disagreements (optional)
Include only disagreements that materially affect engineering decisions.

For each disagreement include:
- finding ID or issue label
- disagreeing agents
- known facts
- unresolved uncertainty
- what evidence would resolve it

### 3.5 Trend / Hotspot Observations (optional)
Include only clearly visible repeated patterns across the review scope.

### 3.6 Test / Confidence Note
Provide:
- confidence level justified by visible evidence
- major validation gaps
- what additional evidence would most change confidence

---

## 4. Required Finding Schema (Fixed Field Order)

Within `## 3) Prioritised Findings`, each finding must include these fields in this exact order:

1. **Title**
2. **Primary Owner**
3. **Supporting Agents**
4. **Contesting Agents**
5. **Severity**
6. **Confidence**
7. **Category**
8. **Affected Area**
9. **Location**
10. **Summary**
11. **Evidence**
12. **Why It Matters**
13. **Recommendation**
14. **Blocking or Advisory**
15. **Open Uncertainty**

Do not remove fields.
Do not reorder fields.

---

## 5. Location Field Contract (Automation-Oriented)

`Location` is mandatory for every finding.

It must provide one or more concrete code anchors:
- `path/to/file.ext:42`
- `path/to/file.ext:42-48`

Multiple locations:
- list each location on its own line under **Location**
- include all materially relevant files when a finding spans boundaries

Cross-file findings:
- allowed and expected when risk depends on interactions across files
- include a short optional note per location only when needed for attribution clarity

Location quality requirements:
- precise enough for PR inline comment targeting
- avoid broad file-only references unless line attribution is genuinely unavailable
- if exact lines are uncertain, provide the tightest plausible range and note uncertainty

---

## 6. CAR Output Constraints

- Prefer fewer stronger findings over many weak findings.
- Suppress near-duplicates; merge or withdraw them before final output.
- Keep ownership explicit: exactly one primary owner per finding.
- Keep severity and confidence separate and justified.
- Preserve meaningful dissent in `Open Disagreements`.

---

## 7. Minimal Rendering Skeleton

Use this rendering skeleton for consistency:

`# AVA Review Record`

`## 0) Council Execution`
- Run mode:
- Specialists used:
- Review tier:
- Scope reviewed:
- Review timestamp:

`## 1) Overall Review Position`
- Verdict:
- Blocking findings count:
- Advisory findings count:

`## 2) Executive Summary`
- Main risk themes:
- Specialist agreement:
- Risk concentration:
- Highest material uncertainty:

`## 3) Prioritised Findings`
`### AVA-F-<PR_OR_REVIEW_ID>-001`
- Title:
- Primary Owner:
- Supporting Agents:
- Contesting Agents:
- Severity:
- Confidence:
- Category:
- Affected Area:
- Location:
- Summary:
- Evidence:
- Why It Matters:
- Recommendation:
- Blocking or Advisory:
- Open Uncertainty:

`## 4) Open Disagreements` (only if meaningful)
`## 5) Trend / Hotspot Observations` (only if clearly visible)
`## 6) Test / Confidence Note`
