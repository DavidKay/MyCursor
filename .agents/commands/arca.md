# ARCA — AI Root Cause Army

Run **ARCA (AI Root Cause Army)** for deep root-cause investigation, hypothesis reports with confidence scores, optional reversible debug instrumentation, and mentor-style system understanding.

Use this command when the user is investigating a bug, tracing a symptom, or learning how existing code works — not when they need a fix implemented or formal verification.

## Preferred invocation

Use the **project skill `arca`** and apply the workflow from:

- @.agents/skills/arca/SKILL.md
- @.agents/skills/arca/references/ARCA Runtime Prompt.md

Load `ARCA Tool Contract.md`, `ARCA Confidence Model.md`, `ARCA Debug Instrumentation Protocol.md`, `ARCA Specialist Selection Matrix.md`, and `ARCA Output Template.md` when scope, scoring, instrumentation, specialists, or final reporting require them.

## Task

Investigate the reported symptom or learning goal, maintain parallel scored hypotheses, recommend debug instrumentation only when it would materially help, apply only approved tagged debug output, produce a strict IAR, clean up instrumentation unless the user explicitly retains it, and recommend appropriate A*A handoffs.

## Execution

1. Open an investigation session id and accept any user-provided context.
2. Ask whether further information is available and suggest concrete ways to obtain missing evidence.
3. Perform static analysis as the default path; do not add debug code by default.
4. Track parallel hypotheses with stable ids and ARCA confidence scores.
5. Invoke AVA reviewer specialists read-only only when investigation signals warrant.
6. Recommend debug instrumentation when obscure cases need runtime proof; stop for approval before any file edit.
7. Add only `ARCA-DEBUG` or user-retained `ARCA-RETAINED` tagged probes tied to hypothesis ids.
8. Never apply functional fixes, refactors, or permanent changes.
9. Produce the IAR using the mandatory section order in the output template.
10. Clean up all `ARCA-DEBUG` markers unless the user explicitly requested retention.
11. Recommend AIA, AVA, AJA, ASRA, APA, AEA, or other A*A tools when appropriate.

If scope is unclear, ask what symptom, failure, subsystem, or learning goal should be investigated first.
