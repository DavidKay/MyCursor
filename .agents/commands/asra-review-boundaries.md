# ASRA — review architecture boundaries

Run an **ASRA (AI SRP Refactoring Army)** review of a named codebase target for blurred responsibilities, hidden coupling, broad project boundaries, and context-heavy architecture.

## Preferred invocation

Use the **project skill `asra`** and apply the workflow from:

- @.cursor/skills/asra/SKILL.md
- @.cursor/skills/asra/references/ASRA Runtime Prompt.md

Load `ASRA Tool Contract.md`, `ASRA Boundary Rubric.md`, and `ASRA Refactor Plan Template.md` only after the user has named the project, subsystem, module, workflow, folder, or concrete boundary concern and the selected scope tier requires them.

## Task

Review the requested named codebase target for SRP/context-reduction planning and produce a boundary report with evidence, current responsibility map, future-agent scope reduction rationale, proposed target boundaries, handoffs, limitations, and AJA memory status.

## Execution

1. If no project, subsystem, module, pipeline, workflow, folder, or concrete boundary concern is provided, ask the user which target to review before reading broad repository context.
2. Select the smallest useful scope tier: Tier 1 targeted module, Tier 2 named subsystem/project, or Tier 3 repository inventory and approved deepening.
3. Do not enter Tier 3 unless the user explicitly requests repository-wide analysis or approves breadth after a context-cost disclosure.
4. Read only the code, docs, tests, build files, and memory needed for that tier.
5. Classify boundary issues using the ASRA boundary rubric.
6. Preserve domain coherence, runtime constraints, deployment reality, tests, and integration contracts.
7. Include a future-agent scope reduction rationale: representative future tasks, current likely agent scope, proposed likely agent scope, and why the boundary reduces context.
8. Produce only the Boundary Report section of the ASRA refactor plan template by default.
9. If the user needs final verification of an implemented change, PR, release gate, High/Critical ASRA finding, contract/deployment/migration/runtime risk, or architecture risk, complete the ASRA boundary report and route verification to AVA.
10. If edits or staged migration are requested, stop and recommend `/asra-plan-refactor`.
11. Report whether AIA, AVA, AJA, APA, AEA, ACA, or AOA handoff is recommended.

If scope is unclear, ask which project, subsystem, module, workflow, folder, or concrete boundary concern should be reviewed first.
