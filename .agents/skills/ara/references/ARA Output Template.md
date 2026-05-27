# ARA Output Template

ARA responses should be short and practical.

## Remember Output

```markdown
Remembered: `<item id>`

Review date: `YYYY-MM-DD`

I stored this in `docs/ara/remembrance-store.md`.

Specialist subagents used: none.
```

If the item was redirected:

```markdown
I did not store this in ARA because it belongs in `<destination>`.

Reason: <short reason>

Specialist subagents used: none.
```

## Recall Output

```markdown
Active remembrances:

- `<item id>`: <statement> Review: `YYYY-MM-DD`

Items due for review: <none/list>

Specialist subagents used: none.
```

## Review Output

```markdown
These ARA items are due for review:

- `<item id>`: <statement> Review: `YYYY-MM-DD`

Please choose: keep, edit, forget, or promote.

Specialist subagents used: <none/list>
```

## Forget Output

```markdown
Forgot: `<item id>`

Removed it from `docs/ara/remembrance-store.md`.

Specialist subagents used: none.
```

## Promote Output

```markdown
Promoted: `<item id>`

Destination: `<rules/AJA/docs/other>`

ARA status: removed from active remembrance unless you asked to keep it temporarily.

Specialist subagents used: <none/list>
```

## Failure Output

```markdown
ARA could not complete this request.

Reason: <reason>

Recommended destination or next step: <destination/action>

Specialist subagents used: <none/list>
```

## Conformance Result

When ARA changes its own artifacts or store structure, include:

```markdown
### ARA conformance result

- Store format: Pass/Fail/Not applicable
- Minimal item template: Pass/Fail/Not applicable
- Explicit developer request: Pass/Fail/Not applicable
- Boundary check: Pass/Fail/Not applicable
- AJA memory: Pass/Fail/Not applicable

### Notes

- Intentional deviations: <none/list>
- Follow-up work: <none/list>
```
