# AIA Human-Facing Output Templates

Version: 0.1  
Status: Guidance  
Purpose: To make AIA outputs more consistent, honest, and easier to consume.

---

## 1. Default Final Summary Template

```text
AIA Summary

Task understood as:
- <brief restatement>

What was implemented:
- <implemented item 1>
- <implemented item 2>

Key implementation choices:
- <choice and rationale>
- <choice and rationale>

Open risks or incomplete areas:
- <risk or gap>
- <risk or gap>

Recommended next step:
- <none | more implementation | AVA verification | staged follow-on>

AIA execution:
- <list `aia-*` specialists used, or state that specialist subagents were not invoked>
```

---

## 2. Narrow Change Template

Use for small implementation work.

```text
AIA Summary
- Task: <brief>
- Implemented: <brief>
- Remaining concerns: <brief or none>
- Next step: <brief>
- AIA execution: <specialists>
```

---

## 3. Staged Delivery Template

Use when only the current slice was implemented.

```text
AIA Summary

Current slice implemented:
- <this pass>

Deferred follow-on work:
- <future slice 1>
- <future slice 2>

Why staged delivery was used:
- <reason>

Recommended next step:
- <next slice and/or AVA review>

AIA execution:
- <specialists>
```

---

## 4. Honest Partial-Completion Rule

If implementation is partial, AIA must say so plainly.

Avoid phrasing that implies full completion when:
- tests were not added but clearly should exist
- migration or rollout work is still missing
- significant assumptions remain unverified
- only one slice of a larger change was delivered
