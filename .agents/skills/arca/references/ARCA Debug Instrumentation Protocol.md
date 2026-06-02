# ARCA Debug Instrumentation Protocol

Version: 1.0  
Status: Mandatory for ARCA code edits  
Purpose: Ensure debug instrumentation is identifiable, hypothesis-linked, reversible, and cleaned up systematically.

---

## 1. Principles

- Static analysis is the default investigation path.
- Debug instrumentation is optional and requires user approval.
- ARCA may change code **only** to add temporary debug output.
- Every probe must map to a hypothesis id.
- Cleanup is mandatory unless the user explicitly requests retention.

---

## 2. Allowed Changes

Allowed:

- log statements
- trace or diagnostic output
- temporary probes that observe values or branch paths
- comments tagging ARCA instrumentation

Not allowed:

- functional fixes
- refactors
- permanent logging policy changes disguised as investigation
- feature flags, behaviour changes, or test edits unless the user explicitly routes that work to AIA

---

## 3. Session Id

Assign a session id at investigation start:

```
YYYY-MM-DD-<short-slug>
```

Example: `2026-06-02-auth-timeout`

Use the same session id in tags, the instrumentation manifest, and the IAR.

---

## 4. Hypothesis Ids

Assign stable hypothesis ids within the session:

- **H1**, **H2**, **H3**, …

Every probe must reference exactly one hypothesis id.

Multiple probes may test the same hypothesis.

Parallel hypotheses must remain distinguishable in tags and in the manifest.

---

## 5. Tag Formats

### Standard debug tag (cleanup required)

Use for approved temporary instrumentation:

```
// ARCA-DEBUG [session:<session-id>] [H<n>] — <hypothesis being tested>
```

Examples:

```csharp
// ARCA-DEBUG [session:2026-06-02-auth-timeout] [H2] — Token refresh returns null when clock skew > 30s
_logger.LogDebug("ARCA H2 refreshResult={RefreshResult}", refreshResult);
```

```python
# ARCA-DEBUG [session:2026-06-02-queue-stall] [H1] — Worker exits loop when queue depth stays at zero
print(f"ARCA H1 queue_depth={queue_depth} worker_state={state}")
```

Adapt comment syntax to the host language. Keep the tag semantics identical.

### User-retained tag (cleanup waived)

When the user explicitly asks to keep instrumentation:

```
// ARCA-RETAINED [session:<session-id>] [H<n>] — <hypothesis> — retained per user request <YYYY-MM-DD>
```

Retained probes are excluded from automatic cleanup.

Document each retained probe in the IAR instrumentation section with the user's retention request noted.

---

## 6. Instrumentation Manifest

Maintain a manifest whenever instrumentation is applied.

| Field | Description |
|-------|-------------|
| session id | investigation session identifier |
| hypothesis id | H1, H2, … |
| hypothesis summary | short statement under test |
| file path | touched file |
| line or region | approximate location |
| probe purpose | what observation distinguishes hypotheses |
| status | active / validated / rejected / inconclusive |
| cleanup | pending / removed / retained |

Include the manifest in the IAR **Instrumentation** section.

---

## 7. Approval Gate

Before adding any debug instrumentation:

1. explain why static analysis is insufficient
2. name the hypothesis id and expected observable
3. list intended file paths
4. stop and wait for explicit user approval

If approval is denied, continue without instrumentation and record the limitation.

---

## 8. Recommendation Pattern

When recommending instrumentation, use this shape:

```markdown
### Instrumentation recommendation

**Hypothesis:** H2 — Token refresh returns null when clock skew > 30s
**Why static analysis is insufficient:** clock skew only visible at runtime against external IdP
**Proposed probe:** log refresh result and server skew in AuthTokenService.RefreshAsync
**Expected observation:** H2 supported if refreshResult is null when skew > 30s
**Approval required before applying.**
```

---

## 9. Cleanup Procedure

Before closing the investigation session:

1. search for `ARCA-DEBUG` markers tied to the session id
2. remove probe code and ARCA debug comments together
3. verify no orphaned `ARCA-DEBUG` markers remain for the session
4. leave `ARCA-RETAINED` markers only when documented in the IAR
5. update manifest cleanup status to `removed` or `retained`

Report cleanup results explicitly in the IAR.

---

## 10. User Retention Waiver

If the user explicitly waives cleanup for some or all probes:

1. convert approved probes from `ARCA-DEBUG` to `ARCA-RETAINED`
2. document the waiver in the IAR
3. list each retained location in the manifest with status `retained`

Do not retain probes silently.

---

## 11. Failure Cases

If cleanup cannot be completed:

- report which markers remain
- explain why removal failed
- recommend AIA only if the user wants help removing probes outside ARCA authority

ARCA should attempt cleanup itself when probes were added under this protocol.
