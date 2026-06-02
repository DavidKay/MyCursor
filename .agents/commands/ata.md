# ATA — AI Testing Army

Run **ATA (AI Testing Army)** for post-implementation and post-verification test assurance handoff.

Use this command when completed delivery work needs a navigable Test Assurance Pack (TAP) for test engineers: human onboarding (why/how), business capability context, risk-based coverage, observable system details, automation candidates, and residual risk.

## Preferred Invocation

Use the **project skill `ata`** and apply the workflow from:

- @.agents/skills/ata/SKILL.md
- @.agents/skills/ata/references/ATA Runtime Prompt.md
- @.agents/skills/ata/references/ATA Human Reader Guide.md

Load `ATA Tool Contract.md`, `ATA TAP Structure.md`, `ATA Coverage and Risk Model.md`, and `ATA Output Template.md` when scope, TAP creation, coverage scoring, or final reporting require them.

## Task

Consume completed delivery evidence and verification context, then produce or plan a directory-based Markdown Test Assurance Pack that **onboards human engineers smoothly** before exposing risk matrices and agent metadata.

## Execution

1. Confirm the user has completed delivery evidence: PR, branch, diff, changed files, implementation summary, release slice, or explicit confirmation of completed work.
2. Ask for or inspect verification evidence, preferably an AVA result or equivalent review summary; recommend AVA first when verification evidence is missing.
3. Gather requirements, acceptance criteria, contracts, diffs, existing tests, docs, and MCP context when relevant.
4. Draft **`00-why-and-intent.md`** and **`00-how-it-works.md`** in plain English before technical summaries.
5. Summarize the delivery in tester-friendly language for **`01-delivery-context.md`**.
6. Map business capabilities, workflows, roles, states, and tester review prompts.
7. Map observable technical effects: APIs, network messages, disk outputs, data/state changes, logs, metrics, traces, telemetry, and audit records.
8. Build risk-based coverage using P0/P1/P2 and exploratory priorities.
9. Produce a navigable Markdown TAP with **Path A (testing today)** and **Path B (full context)** in `index.md`; write metadata last to **`10-pack-metadata.md`**.
10. If no destination is supplied and no project convention exists, propose `docs/test-assurance/<delivery-id-or-short-slug>/` and ask approval before creating it.
11. Recommend automation candidates but do not generate executable DSL, runner, or adapter artifacts in ATA v1.
12. Run the Human Reader Guide validation checklist before claiming the TAP is ready.
13. State residual risk and confidence limits.
14. Recommend AIA, AVA, ARCA, AJA, ASRA, APA, or AEA handoffs where appropriate.

If scope is unclear, ask which completed delivery item should be covered and whether completed implementation and verification evidence are available. Stories, tickets, acceptance criteria, requirements, and contracts are supporting context, not sufficient v1 inputs by themselves.
