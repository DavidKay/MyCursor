# AVA + AIA for Cursor

This repository packages two complementary multi-agent systems for Cursor:

- **AVA — AI Verification Army**: a structured, specialist-led verification and review system for code changes
- **AIA — AI Implementation Army**: a structured, specialist-led implementation system for delivering code changes

Together, they form a practical delivery loop:

1. **AIA** helps shape and implement the change
2. **AVA** helps verify, challenge, and sign off the result

---

## What lives in this repo

### AVA

AVA is a verification-focused council.

Use it when you want:
- formal PR-style review
- evidence-led specialist scrutiny
- severity/confidence-based findings
- structured deliberation across domains such as correctness, security, APIs, tests, performance, and operability

### AIA

AIA is an implementation-focused army.

Use it when you want:
- structured code delivery rather than informal coding
- specialist-led implementation planning and execution
- better handling of companion work such as contracts, migrations, config, wiring, tests, rollout safety, and docs
- clearer hand-off from implementation into verification

### Relationship between them

These systems are designed to work together, but they are not interchangeable.

- **AIA builds**
- **AVA verifies**

AIA may recommend AVA when implementation risk, breadth, or uncertainty justifies structured review.

---

## Repository layout

| Path | Role |
|------|------|
| `.cursor/skills/ava/` | AVA skill entry and doctrine references |
| `.cursor/skills/aia/` | AIA skill entry and doctrine references |
| `.cursor/agents/*.md` | Specialist subagent specifications for both AVA and AIA |
| `.cursor/commands/` | Slash commands for AVA and AIA workflows |
| `.cursor/rules/` | Always-on nudges toward the intended workflows |
| `.cursor/mcp.json` | Optional MCP servers |

---

## How this maps to Cursor

### Rules

Rules provide lightweight steering so formal review or structured implementation uses the right workflow instead of dumping the whole doctrine into every chat.

In this repo:
- `ava.mdc` nudges formal verification toward `/ava`, `/ava-review`, or `/ava-review-parallel`
- `aia.mdc` nudges structured implementation toward `/aia`, `/aia-implement`, or staged AIA delivery

### Skills

Skills are the main entry points.

In this repo:
- **`ava`** is the orchestration skill for verification
- **`aia`** is the orchestration skill for implementation

Both use progressive loading through `references/` rather than forcing all doctrine into every chat.

### Commands

In this repo:
- `/ava-review` — standard AVA review
- `/ava-review-parallel` — AVA parallel council mode
- `/aia-implement` — structured AIA implementation
- `/aia-implement-staged` — staged AIA implementation for broader or riskier work

### Subagents

Each agent file is a Cursor subagent specification with YAML frontmatter.

Naming convention:
- AVA reviewers use `ava-<reviewer-kebab>-reviewer`
- AIA builders use `aia-<agent-name-in-kebab-case>`

---

## Suggested usage flow

### Use AIA first

Use AIA when you want to build or change code.

Examples:

```text
/aia Implement the attached change in @src/orders. Goal: add retry-safe order submission.
```

```text
/aia-implement
```

Use staged delivery when the work is too broad for one coherent pass:

```text
/aia-implement-staged
```

### Use AVA next

Use AVA when you want structured review of a code change.

Examples:

```text
/ava Review @src/orders and related tests. Focus on retry correctness and rollout risk.
```

```text
/ava-review
```

```text
/ava-review-parallel
```

---

## Choosing between AIA and AVA

Use **AIA** when the question is:
- how should we implement this?
- what code should change?
- what companion work is needed?
- how should we stage or sequence this delivery?

Use **AVA** when the question is:
- is this implementation safe, correct, and complete enough?
- what risks or defects remain?
- what specialist concerns should block or challenge this?

Use **both** when the change is significant:
- AIA to shape and implement
- AVA to verify and challenge
