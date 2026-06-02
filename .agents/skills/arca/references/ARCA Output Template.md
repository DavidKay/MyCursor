# ARCA Output Template

Use this template for all ARCA human-facing results: completed investigations, provisional conclusions, and blocked sessions.

Section order is mandatory. Do not reorder sections.

---

## Investigation Analysis Report (IAR)

```markdown
## ARCA Investigation Analysis Report

### 1. Session

- **Session id:**
- **Trigger:**
- **Scope:**
- **Evidence reviewed:**

### 2. Symptom Summary

[Concise description of the reported symptom, failure, or learning goal.]

### 3. System Context

[Mentor-style explanation of relevant architecture, flows, and integration points. Keep this approachable for engineers learning the system. Omit or shorten only when irrelevant to the trigger.]

### 4. Hypotheses

| Rank | ID | Summary | Likelihood | Evidence | Root-cause certainty | Status |
|------|----|---------|------------|----------|----------------------|--------|
| 1 | H1 | | High/Medium/Low | High/Medium/Low | High/Medium/Low | open/supported/weakened/rejected/confirmed |

**Scoring notes:**

- [Brief rationale for top hypotheses and why lower-ranked items remain open or rejected.]

### 5. Evidence Log

1. **[Source]** — [what was examined and what it showed]
2. **[Source]** — [what was examined and what it showed]

### 6. Instrumentation

- **Recommended:** [Yes/No — summary or None]
- **Applied:** [Yes/No — summary or None]
- **Retained per user request:** [Yes/No — list or None]
- **Cleaned up:** [Yes/No/Partial — summary]

#### Instrumentation manifest

| Hypothesis | File | Probe purpose | Status | Cleanup |
|------------|------|---------------|--------|---------|
| H1 | | | active/validated/rejected/inconclusive/retained | pending/removed/retained |

### 7. Conclusion

- **Best current explanation:**
- **Root cause status:** confirmed / provisional / inconclusive
- **Why:**

### 8. Recommended Next Steps

1. [Action]
2. [Action]

### 9. Handoffs

- **AIA:** [recommended / not recommended — reason]
- **AVA:** [recommended / not recommended — reason]
- **AJA:** [recommended / not recommended — reason]
- **ASRA:** [recommended / not recommended — reason]
- **APA / AEA:** [recommended / not recommended — reason]
- **Other:** [recommended / not recommended — reason]

### 10. Limitations

- [Evidence gaps, assumptions, unresolved questions, or instrumentation limitations.]

### 11. Specialists Used

- [List specialist handles, or **None**]
```

---

## Blocked Session Variant

Use the same section order. Mark the conclusion as **inconclusive** and emphasize sections 5, 6, 8, 9, and 10.

```markdown
### 7. Conclusion

- **Best current explanation:** inconclusive — investigation blocked by insufficient evidence
- **Root cause status:** inconclusive
- **Why:** [evidence gap]
```

---

## Compact Machine-Readable Summary

Use only when helpful. Place after the IAR.

```yaml
arca_iar:
  session_id:
  trigger:
  scope:
  evidence_reviewed:
    - source:
  hypotheses:
    - id:
      summary:
      likelihood:
      evidence_strength:
      root_cause_certainty:
      status:
  instrumentation:
    recommended:
    applied:
    retained:
    cleaned_up:
    manifest:
      - hypothesis_id:
        file:
        status:
        cleanup:
  conclusion:
    status: confirmed | provisional | inconclusive
    summary:
  handoffs:
    aia:
    ava:
    aja:
    asra:
    apa_aea:
  specialists_used:
    - name:
  limitations:
    - text:
```
