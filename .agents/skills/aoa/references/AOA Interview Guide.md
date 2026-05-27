# AOA Interview Guide

Use this guide to turn an executive tool statement into a complete A*A tool contract.

Ask only the questions needed for the current level of ambiguity. Prefer two to five questions per round.

## Round 1 — Intent

Use when the user has only provided a broad idea.

- What task should this tool help with?
- Who is expected to invoke it?
- What problem does it solve that AIA, AVA, or AJA do not already solve?
- Should the tool advise, implement, verify, journal, approve, or govern?
- What would a successful first version do?

## Round 2 — Boundaries

Use to prevent scope drift.

- What should the tool explicitly not do?
- Should it ever make changes automatically, or should it draft and ask first?
- What decisions must remain with a human?
- What existing tool should handle adjacent work instead?
- What risks would make the tool unsafe or misleading?

## Round 3 — Inputs and Evidence

Use to define the tool's evidence bar.

- What minimum input is required before the tool can start?
- Should it inspect files, diffs, tickets, pull requests, MCP systems, prior memory, or user-provided context?
- What should happen if evidence is missing or contradictory?
- Does the tool need confidence levels, assumptions, or caveats?
- Are there privacy, security, billing, legal, or commercial sensitivities?

## Round 4 — Operating Model

Use to define repeatable behaviour.

- What phases should the tool follow?
- Where must it stop for user approval?
- When should it invoke specialists?
- When should it recommend AVA review?
- When should it update or verify AJA memory?

## Round 5 — Outputs

Use to define the user experience.

- What sections must appear in the final response?
- Should outputs include severity, confidence, scores, estimates, decisions, recommendations, or file lists?
- Should output be concise prose, a structured report, a checklist, or a template?
- What must the tool disclose for transparency?
- What should a failure or blocked result look like?

## Round 6 — Platform Artifacts

Use before implementation.

- What commands should users type?
- Should this tool use a thin `.mdc` rule with `alwaysApply: false` and a rich `description` by default, or is there a rare need for an always-on rule like ARA?
- Does the tool need specialist subagents?
- Which reference files are needed for progressive disclosure?
- Which docs should mention the tool?

## Round 7 — First-Version Cut

Use to keep onboarding manageable.

- What is required for v1?
- What can wait for a later manifest, scaffold script, or CI validation?
- What conformance checks must pass before completion?
- What memory should be recorded for future agents?

## Confirmation Prompt

Before creating artifacts, summarise:

- the proposed tool contract
- artifacts to create
- artifacts intentionally not created
- AJA memory plan
- open risks or assumptions

Then ask the user to approve or adjust the brief.
