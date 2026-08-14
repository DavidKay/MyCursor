# AOA Conformance Checklist

Use this checklist when creating or validating an A*A platform tool.

Record any intentional deviations in the final response.

## Skill

- Skill folder exists at `.cursor/skills/<tool>/`.
- `SKILL.md` includes YAML frontmatter.
- `name:` is the lowercase tool id.
- `description:` clearly states purpose and trigger conditions.
- `disable-model-invocation: true` is set unless there is a deliberate reason not to.
- The skill explains identity, use cases, non-goals, operating model, integrations, and final output expectations.
- Heavy doctrine is placed in `references/`, not in thin `.mdc` rule stubs.

## References

- Runtime prompt defines phases and approval gates.
- Master or contract reference defines mission, scope, non-goals, and operating principles.
- Output template or equivalent defines human-facing response shape.
- Selection, scoring, validation, or specialist references exist when the tool needs them.
- Reference files are selected progressively and are named consistently with the tool acronym.
- The skill defines progressive disclosure as file-granular: every selected reference is read completely through end-of-file.
- Truncation, omitted lines, line limits, excerpts, oversized-file responses, and uncertain end-of-file are explicitly treated as incomplete loads.
- Mutation-capable tools fail closed before provider/workspace writes when required doctrine or their reference-load manifest is incomplete.

## Commands

- Commands are Markdown wrappers under `.cursor/commands/`.
- Command names use the lowercase tool id as a prefix, for example `/aoa-create-tool`.
- Commands point to the skill and relevant references.
- Commands do not duplicate full doctrine unnecessarily.
- Commands state what context to ask for when scope is unclear.
- Commands state that selected references must be read completely through end-of-file before action.

## Rules

- Rule file is optional and lives at `.cursor/rules/<tool>.mdc`.
- Default for A*A tools: `alwaysApply: false` so Cursor applies the rule intelligently from `description`.
- ARA-style tools that must run before ordinary workspace work may use `alwaysApply: true` as an explicit exception.
- Rule frontmatter includes a rich `description` with slash commands, `.cursor/...` paths, and plain-language developer triggers.
- Omit `globs:` unless the rule is intentionally scoped to specific file patterns; do not add globs by default.
- Rule remains lightweight and only nudges toward the skill or commands.
- Rule does not paste full doctrine into the rule file.

## Specialists

- Specialist agents are optional.
- If present, specialist specs live under `.cursor/agents/`.
- Specialist frontmatter `name:` uses a consistent family prefix.
- The tool skill explains whether specialists are required, optional, or not used in v1.
- Human-facing output lists invoked specialists or states none were used.

## Integrations

- Relationship to AIA is explicit.
- Relationship to AVA is explicit.
- Relationship to AJA is explicit.
- Optional dependencies do not block the tool unless the contract says they should.
- MCP usage is documented when external systems are part of the evidence model.

## Documentation

- `README.md` documents the tool in the platform overview, repository layout, Cursor mapping, commands, usage flow, and troubleshooting where relevant.
- `REPO_OVERVIEW.md` is updated when present and used as a repository map.
- Documentation distinguishes the tool from existing AVA, AIA, and AJA responsibilities.

## AJA Memory

- Meaningful tool onboarding updates `/docs/memory/`.
- Relevant area memory exists or is updated.
- A dated change entry exists under `/docs/memory/changes/YYYY-MM/`.
- `docs/memory/index.md` lists any new memory area.
- Memory records intent, affected areas, design notes, risks, and follow-up work.

## Validation Result

Use this summary format:

```markdown
### AOA conformance result

- Skill: Pass/Fail/Not applicable
- References: Pass/Fail/Not applicable
- Commands: Pass/Fail/Not applicable
- Rules: Pass/Fail/Not applicable
- Specialists: Pass/Fail/Not applicable
- Integrations: Pass/Fail/Not applicable
- Documentation: Pass/Fail/Not applicable
- AJA memory: Pass/Fail/Not applicable

### Notes

- Intentional deviations:
- Follow-up work:
```
