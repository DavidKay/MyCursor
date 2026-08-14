# AOA Tool Contract

Every A*A platform tool must define a canonical contract before artifacts are created.

The contract is the source of truth for the first implementation pass. It should be updated when the user changes the intended behaviour during onboarding.

## Required Fields

### Identity

- **Tool id:** lowercase short id, usually the acronym, for example `aia`, `ava`, `aja`, or `aoa`
- **Acronym:** uppercase family name
- **Display name:** expanded name, for example `AI Onboarding Army`
- **Category:** implementation, verification, memory, onboarding, analysis, governance, or another clear category
- **One-line mission:** concise purpose statement

### Scope

- **Primary users:** who invokes the tool
- **Use when:** trigger conditions and user intents
- **Do not use when:** explicit non-goals and boundaries
- **First-version scope:** what the initial implementation includes
- **Deferred scope:** known future capabilities that should not be implied now

### Inputs and Evidence

- **Required inputs:** minimum information needed to proceed
- **Optional inputs:** helpful but non-blocking context
- **Evidence sources:** local files, diffs, tickets, pull requests, MCP tools, pasted context, user answers, or docs
- **Insufficient evidence behaviour:** what the tool does when inputs are missing

### Operating Model

- **Phases:** ordered steps the tool follows
- **Approval gates:** moments where the agent must stop and ask before proceeding
- **Escalation rules:** when to ask the user, invoke specialists, switch modes, recommend AVA, or defer
- **Validation:** checks performed before claiming completion
- **Reference-loading integrity:** whether selected references must be read completely through end-of-file and which actions fail closed until required doctrine is loaded

### Outputs

- **Human-facing output:** required sections and field order
- **Machine-readable output:** optional structured summary or manifest
- **Transparency:** required disclosure of specialists, evidence, assumptions, confidence, or limitations
- **Failure output:** what to report when the tool cannot complete

### Cursor Artifacts

- **Skill path:** `.cursor/skills/<tool>/SKILL.md`
- **Reference files:** expected files under `.cursor/skills/<tool>/references/`
- **Commands:** slash commands under `.cursor/commands/`
- **Rules:** optional lightweight `.cursor/rules/<tool>.mdc`; default `alwaysApply: false` with a rich, retrieval-oriented `description`; no `globs:` unless path scoping is required; ARA-class tools may remain always-on by exception.
- **Specialists:** optional `.cursor/agents/` files and naming rules
- **Docs:** README or overview updates
- **Memory:** required AJA memory files when implementation changes are made

### Integrations

- **AIA relationship:** whether the tool consumes, invokes, or hands off to implementation workflows
- **AVA relationship:** whether the tool consumes, invokes, or recommends structured verification
- **AJA relationship:** when memory should be updated or verified
- **Other tool relationships:** interactions with existing or future A*A tools
- **MCP usage:** external systems the tool may consult

### Conformance

- **Naming:** skill, command, rule, reference, and specialist naming
- **Progressive disclosure:** heavy doctrine belongs in references, not rules; progressive loading selects whole files and never authorizes partial-file reads
- **Complete-reference loading:** a selected reference is not loaded until read through end-of-file; truncation, omitted lines, excerpts, line limits, or uncertain completion fail closed
- **Rule application:** `.mdc` rules default to intelligent application through rich descriptions; always-on rules require an explicit ARA-style justification.
- **Thin command wrappers:** commands point back to skill doctrine
- **Optional dependencies:** integrations should not make unrelated tools mandatory unless explicitly intended
- **Documentation:** platform docs and memory reflect the new tool

## Contract Template

```yaml
tool:
  id:
  acronym:
  display_name:
  category:
  mission:
scope:
  primary_users:
  use_when:
  do_not_use_when:
  first_version:
  deferred:
inputs:
  required:
  optional:
  evidence_sources:
  insufficient_evidence_behaviour:
operating_model:
  phases:
  approval_gates:
  escalation_rules:
  validation:
  reference_loading_integrity:
outputs:
  human_facing:
  machine_readable:
  transparency:
  failure_output:
cursor_artifacts:
  skill:
  references:
  commands:
  rules:
  specialists:
  docs:
  memory:
integrations:
  aia:
  ava:
  aja:
  other_tools:
  mcp:
conformance:
  naming:
  progressive_disclosure:
  complete_reference_loading:
  thin_commands:
  optional_dependencies:
  documentation:
```
