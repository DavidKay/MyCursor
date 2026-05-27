# ACA Tool Contract

## Identity

- **Tool id:** `aca`
- **Acronym:** ACA
- **Display name:** AI Context Audit Army
- **Category:** governance / analysis / platform maintenance
- **One-line mission:** Keep the A*A platform context-efficient by auditing platform guidance for duplicated, overloaded, stale, misplaced, or unnecessarily loaded context while preserving useful depth.

## Scope

### Primary users

- Developers and platform maintainers working on A*A Cursor artifacts.
- Agents asked to reduce unnecessary A*A context load or clarify platform guidance.
- AOA, AIA, AVA, AJA, ARA, APA, and AEA maintainers who need a structured context audit.

### Use when

Use ACA when the user explicitly invokes ACA to:

- audit a named A*A tool, Cursor artifact, command, rule, or concrete context concern
- reduce duplicated rules, repeated doctrine, or overloaded references
- identify conflicting, stale, or unclear tool guidance
- review whether heavy context is in the right artifact type
- draft or apply an approved context trim plan
- reduce agent cost by making loaded context more relevant to the task

### Do not use when

Do not use ACA when the primary task is:

- onboarding a new A*A tool; use AOA
- ordinary code implementation; use AIA
- final code or risk review; use AVA
- memory journalling after a change; use AJA
- short-lived remembered guidance; use ARA
- broad product, delivery, or epic planning; use APA or AEA

### First-version scope

ACA v1:

- inspects named A*A targets using tiered scope controls before widening to broader platform evidence
- classifies context issues using the ACA audit rubric
- produces findings with evidence, severity, confidence, and recommendations
- drafts concrete trim plans when changes are requested
- applies scoped edits only after user approval of the trim plan
- updates AJA memory when ACA changes platform behavior or future-agent guidance

### Deferred scope

ACA v1 does not provide:

- automated token counting or cost measurement
- manifest schema generation
- CI conformance gates
- autonomous cross-repository rewrites
- automated semantic deduplication across every project clone
- specialist subagents as a required dependency

## Inputs and Evidence

### Required inputs

ACA requires at least one of:

- a named A*A tool id, command, rule, skill, reference folder, or artifact path
- a user-provided concrete context concern
- a change set that may have introduced duplicated or overloaded A*A guidance

If the user invokes ACA without a named tool, artifact, or concrete context concern, ACA must ask which A*A tool or artifact to review before reading broad platform context.

### Optional inputs

- recent task transcript or user summary
- relevant AJA memory
- repository docs such as `README.md` or `REPO_OVERVIEW.md`
- diffs, pull requests, or issue descriptions
- user preference for review-only, proposed edits, or approved application

### Evidence sources

- `.cursor/skills/<tool>/`
- selected `.cursor/commands/<tool-or-command>.md`
- selected `.cursor/rules/<tool-or-rule>.mdc`
- selected `.cursor/agents/` files when explicitly relevant
- docs and AJA memory under `/docs/memory/`
- local diffs and file history available in the workspace
- user-provided context, plans, or executive statements
- MCP systems only when explicitly relevant and available

### Insufficient evidence behaviour

If evidence is missing or contradictory, ACA should:

1. ask the user to name the A*A tool, artifact, or concrete context concern to review when no target was provided
2. state what evidence is missing
3. ask only the questions that materially affect the audit
4. avoid claiming duplication or drift without file-backed evidence
5. classify uncertain findings as assumptions or low-confidence observations

## Audit Tiers

ACA must choose the smallest tier that can answer the user's question.

### Tier 1 — Targeted artifact audit

Use when the user names a specific file, command, rule, reference, or small set of artifacts.

- Read only the named artifacts and the minimum related contract or runtime reference needed to verify the concern.
- Do not inspect unrelated A*A tools.
- Produce a concise audit or trim plan.

### Tier 2 — Named tool audit

Use when the user names a single A*A tool such as AOA, AIA, AVA, AJA, APA, AEA, ARA, or ACA.

- Read that tool's skill, relevant references, commands, and rule.
- Read adjacent tools only when a finding requires boundary evidence.
- State any cross-tool reads explicitly.

### Tier 3 — Platform inventory and approved deepening

Use only when the user explicitly requests a platform-wide audit or approves one after ACA explains the breadth.

- Start with an inventory-only pass that lists tools and suspected hotspots.
- Ask before deep-reading multiple tools or all references.
- Break full-platform work into phases so each phase has a bounded target.

## Operating Model

### Phases

1. **Orientation:** Identify the named target, tier, requested authority, and whether ACA is reviewing, drafting, or applying approved changes.
2. **Target gate:** If no named A*A tool, artifact, or concrete context concern was provided, ask for one before deep inspection.
3. **Evidence gathering:** Read only the relevant artifacts for the selected tier, widening scope only when findings require cross-tool duplication or boundary evidence.
4. **Classification:** Apply the ACA audit rubric to identify context issues and preservation needs.
5. **Recommendation:** Produce a prioritized audit report with specific recommended actions.
6. **Approval gate:** Before edits, present a trim plan that names files, intent, expected behavior change, risks, and memory requirements.
7. **Application:** Apply only the approved scoped edits.
8. **Validation:** Check changed artifacts against AOA conventions and, where useful, recommend AVA review.
9. **Memory:** Update AJA memory for platform behavior, conventions, or future-agent guidance changes.

### Approval gates

ACA must stop for user approval before:

- applying edits to Cursor artifacts
- deleting or materially shortening doctrine
- changing rule application behavior
- moving guidance between skills, commands, rules, references, docs, or memory
- adding or removing specialist specifications

If the user has already approved a specific trim plan, ACA may proceed within that scope.

### Escalation rules

- Escalate to **AOA** when changes alter tool contracts, onboarding conventions, or conformance expectations.
- Escalate to **AIA** when the trim plan becomes broader implementation work.
- Escalate to **AVA** when changes require independent verification of behavior, risk, or safety.
- Escalate to **AJA** when changes affect platform behavior, future-agent guidance, or durable context.
- Ask the user when evidence is insufficient, the trim could remove useful safety guidance, or multiple valid architecture choices exist.

### Validation

Before claiming completion, ACA should verify:

- heavy doctrine remains in references rather than commands or rules
- command wrappers remain thin
- `.mdc` rules default to `alwaysApply: false` unless an ARA-style exception is explicitly justified
- tool boundaries remain explicit
- AIA, AVA, AJA, AOA, ARA, APA, and AEA relationships remain clear where relevant
- AJA memory exists when platform behavior or future-agent guidance changed

## Outputs

### Human-facing output

ACA audit reports should include:

1. Audit scope
2. Evidence reviewed
3. Specialists used
4. Prioritized findings
5. Preservation notes
6. Recommended trim plan or applied changes
7. Validation and conformance notes
8. Tool handoff recommendations
9. AJA memory status
10. Limitations and follow-up work

### Machine-readable output

ACA may include a compact structured summary when useful:

```yaml
aca_result:
  scope:
  evidence:
  findings:
    - severity:
      confidence:
      category:
      artifact:
      recommendation:
  edits_applied:
  memory_updated:
  follow_up:
```

### Transparency

ACA must disclose:

- which artifacts were reviewed
- whether specialist subagents were used
- assumptions and confidence where evidence is incomplete
- whether edits were proposed only or applied
- whether AJA memory was updated or intentionally not required

### Failure output

When ACA cannot complete, report:

- what blocked the audit or trim
- what evidence was missing
- whether any partial findings are reliable
- recommended next step or tool handoff

## Cursor Artifacts

- **Skill path:** `.cursor/skills/aca/SKILL.md`
- **Reference files:**
  - `.cursor/skills/aca/references/ACA Runtime Prompt.md`
  - `.cursor/skills/aca/references/ACA Tool Contract.md`
  - `.cursor/skills/aca/references/ACA Audit Rubric.md`
  - `.cursor/skills/aca/references/ACA Output Template.md`
- **Commands:**
  - `.cursor/commands/aca-audit-platform.md`
  - `.cursor/commands/aca-trim-context.md`
- **Rules:** `.cursor/rules/aca.mdc`
- **Specialists:** none required for v1
- **Docs:** update platform docs when present and in scope
- **Memory:** update `/docs/memory/` when ACA changes platform behavior, conventions, or future-agent guidance

## Integrations

- **AIA relationship:** ACA may hand off approved implementation work to AIA when context trims require broader implementation changes.
- **AVA relationship:** ACA may recommend AVA review after significant platform guidance changes or when safety boundaries are altered.
- **AJA relationship:** ACA invokes or performs AJA memory updates whenever ACA changes platform artifacts or future-agent guidance.
- **AOA relationship:** AOA owns ACA onboarding and conformance validation. ACA uses AOA conventions as the baseline for tool artifact shape.
- **ARA relationship:** ACA respects ARA as the always-on remembrance exception and may recommend promotion or cleanup candidates without managing ARA itself.
- **MCP usage:** MCP is optional and only used when external evidence is explicitly relevant.

## Conformance

- **Naming:** use lowercase `aca` for skill, rule, and command prefixes; use uppercase `ACA` in references and display text.
- **Progressive disclosure:** keep heavy audit doctrine in references, not in `.mdc` rules or command wrappers.
- **Rule application:** `aca.mdc` defaults to `alwaysApply: false`; ACA is not an always-on pre-work gate.
- **Thin commands:** ACA commands point back to skill doctrine and references instead of duplicating full audit guidance.
- **Optional dependencies:** AJA is required only when ACA changes platform behavior or guidance; AVA, AIA, and AOA are handoffs, not mandatory runtime dependencies.
- **Documentation:** update memory and docs when ACA changes platform conventions or durable guidance.
