# ASRA — plan approved SRP refactor

Use **ASRA (AI SRP Refactoring Army)** to draft a single-responsibility architecture refactor plan for a named codebase target, or apply only minimal approved scaffolding or documentation edits.

Use this command after ASRA identifies responsibility, coupling, ownership, dependency, test, deployment, or integration-boundary issues and the user wants a concrete migration path.

## Preferred invocation

Use the **project skill `asra`** and apply the workflow from:

- @.cursor/skills/asra/SKILL.md
- @.cursor/skills/asra/references/ASRA Runtime Prompt.md

Load `ASRA Tool Contract.md`, `ASRA Boundary Rubric.md`, and `ASRA Refactor Plan Template.md` only when the named refactor target and selected tier require them.

## Task

Turn ASRA boundary findings into a staged SRP refactor plan with future-agent scope reduction rationale, ask for approval before edits, apply only minimal approved scaffolding or documentation edits inside ASRA, route executable refactors to AIA, route severe or architecture-affecting verification to AVA, and update AJA memory when architecture guidance changes.

## Execution

1. Confirm the named project, subsystem, module, workflow, folder, boundary findings, or concrete boundary concern that justifies refactoring.
2. If no target is named, ask which codebase target should be refactored before reading broad repository context.
3. Select the smallest useful scope tier before drafting the refactor plan: Tier 1 targeted module, Tier 2 named subsystem/project, or Tier 3 repository inventory and approved deepening.
4. Do not enter Tier 3 unless the user explicitly requests repository-wide planning or approves breadth after a context-cost disclosure.
5. Draft a staged refactor plan naming files, target boundaries, preserved behavior, future-agent scope reduction rationale, integration contracts, dependency direction, tests, migration risks, and AJA memory impact.
6. Ask for user approval before changing files unless the user has already approved the specific edit scope.
7. Apply only minimal approved scaffolding or documentation edits inside ASRA.
8. Hand off to AIA before executable refactors, contract changes, cross-subsystem moves, dependency-direction changes, build/CI/package changes, test project layout changes, or multi-file implementation.
9. Validate changed artifacts against ASRA guidance and the approved plan.
10. For architecture-affecting edits, High/Critical ASRA findings, contract/deployment/migration/runtime risks, or user-requested verification, complete the ASRA result and route verification to AVA.
11. Invoke or perform AJA memory updates when ASRA changes architecture, boundaries, conventions, or future-agent guidance.
12. Report artifacts changed, validation status, specialists used, memory status, and follow-up work.

If scope is unclear, ask for the boundary report, files, or concrete boundary concern that should drive the refactor.
