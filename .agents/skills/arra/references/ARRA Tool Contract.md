# ARRA Tool Contract

## Identity

- **Tool id:** `arra`
- **Acronym:** ARRA
- **Display name:** AI Retrospective Refinement Army
- **Category:** retrospective / governance / platform improvement
- **One-line mission:** Help A*A continuously improve by reviewing completed agent tasks for unnecessary context, missed routing, weak tool orchestration, and opportunities to refine rules, skills, commands, memory, or future tools.

## Scope

### Primary users

- Developers and platform maintainers who want to learn from completed agent work.
- Agents asked to turn task retrospectives into concrete A*A improvements.
- Maintainers reviewing whether A*A context, routing, memory, or tool contracts need refinement.

### Use when

Use ARRA when the user explicitly invokes ARRA to:

- review a named completed task, transcript, PR, agent run, tool invocation, or summary
- identify unnecessary, missing, stale, duplicated, or too-early context from completed work
- assess whether A*A tools were invoked in the right order
- identify AIA, AVA, AJA, AOA, ACA, ASRA, APA, AEA, or ARA handoff friction
- propose A*A platform improvements from retrospective evidence
- apply approved scoped A*A artifact edits after a retrospective improvement plan

### Do not use when

Do not use ARRA when the primary task is:

- direct A*A platform context auditing; use ACA
- codebase SRP architecture boundary review; use ASRA
- onboarding or validating a new A*A tool; use AOA
- broad delivery planning or epic orchestration; use APA or AEA
- ordinary implementation from an approved plan; use AIA
- final correctness, security, architecture, or risk review; use AVA
- standalone memory journalling; use AJA
- short-lived conversational remembrance; use ARA

### First-version scope

ARRA v1:

- analyzes named completed work using tiered evidence controls
- reconstructs relevant context, tools, commands, approvals, memory, and artifacts used
- classifies retrospective findings using the ARRA retrospective rubric
- produces evidence-backed findings with severity, confidence, impact, and recommended owner tool
- drafts A*A improvement plans when changes are requested
- applies approved scoped A*A artifact edits after user approval
- routes broad implementation to AIA, verification to AVA, new-tool onboarding to AOA, platform context audit, context trimming, duplicated-doctrine remediation, overloaded-rule review, and broad cross-tool doctrine review to ACA, codebase boundary work to ASRA, planning to APA/AEA, and memory-only work to AJA
- updates AJA memory when ARRA changes platform behavior, tool guidance, conventions, or future-agent routing

### Deferred scope

ARRA v1 does not provide:

- automated transcript mining
- telemetry or token-cost ingestion
- automatic cost accounting
- CI enforcement
- autonomous multi-repository retrospectives
- autonomous creation of new tools without AOA
- specialist subagents as a required dependency

## Inputs and Evidence

### Required inputs

ARRA requires at least one of:

- a named completed task, transcript, PR, agent run, tool invocation, or user-provided summary
- a concrete platform-learning concern from completed work
- a completed change set or plan that needs retrospective analysis

If the user invokes ARRA without a named retrospective target or concrete platform-learning concern, ARRA must ask what completed work to review before reading broad context.

### Optional inputs

- relevant plan files
- changed files or diffs
- command outputs or test summaries
- tool invocation names
- AJA memory entries
- ARA remembrance items when explicitly relevant
- user notes about friction, cost, missing context, or unnecessary context
- approval to draft or apply scoped platform improvements

### Evidence sources

- user-provided summaries and transcripts
- plan files under `.cursor/plans/`
- changed Cursor artifacts under `.cursor/`
- relevant code/docs only when needed to understand the retrospective target
- AJA memory under `/docs/memory/`
- ARA remembrance store only when the retrospective concerns remembered guidance
- command outputs, PRs, tickets, or MCP systems when explicitly relevant and available

### Insufficient evidence behaviour

If evidence is missing or contradictory, ARRA should:

1. ask the user to name the completed task, transcript, PR, agent run, tool invocation, summary, or concrete platform-learning concern when no target was provided
2. state what evidence is missing
3. ask only the questions that materially affect retrospective learning
4. avoid claiming unnecessary or missing context without evidence
5. classify uncertain findings as assumptions or low-confidence observations

## Scope Tiers

ARRA must choose the smallest tier that can answer the retrospective question.

### Tier 1 — Focused task retrospective

Use when the user names a single completed task, transcript, PR, agent run, or tool invocation.

- Read only the named evidence and minimum related memory or artifact references.
- Do not inspect unrelated A*A tools.
- Produce a concise retrospective report and owner-tool recommendations.

### Tier 2 — Multi-tool workflow retrospective

Use when the user names a workflow involving several A*A tools or a completed change that crossed tool boundaries.

- Read the relevant plan, changed artifacts, memory entries, and selected tool docs needed to understand routing and context use.
- Read adjacent tools only for handoff evidence.
- State any cross-tool reads explicitly.

### Tier 3 — Platform-pattern retrospective and approved deepening

Use only when the user explicitly requests platform-pattern analysis or approves that breadth after ARRA explains the context cost.

- Start with an inventory-only pattern pass over named retrospectives or summaries.
- Ask before deep-reading multiple transcripts, tools, or reference folders.
- Break platform-pattern work into phases so each phase has a bounded learning target.
- Keep Tier 3 retrospective. If the pattern requires direct A*A platform context audit, context trimming, duplicated-doctrine remediation, overloaded-rule review, or broad cross-tool doctrine review, stop ARRA deepening and hand off that follow-up to ACA.

## Operating Model

### Phases

1. **Orientation:** Identify the named retrospective target, scope tier, requested authority, and whether ARRA is reviewing, planning improvements, or applying approved changes.
2. **Target gate:** If no named completed work or concrete platform-learning concern was provided, ask for one before deep inspection.
3. **Evidence gathering:** Read only the relevant evidence for the selected tier, widening scope only when routing or context-use evidence requires it.
4. **Task reconstruction:** Summarize the goal, tools invoked, context loaded, approvals used, memory touched, artifacts changed, and validation performed.
5. **Classification:** Apply the ARRA retrospective rubric to identify learning opportunities and owner tools.
6. **Recommendation:** Produce prioritized findings with evidence, severity, confidence, impact, recommended owner tool, and proposed improvement.
7. **Approval gate:** Before edits, present an A*A improvement plan that names files, intended guidance change, expected future-agent benefit, risks, validation, and memory requirements.
8. **Application:** Apply only approved scoped A*A artifact edits, or hand off broader implementation to AIA.
9. **Validation:** Check changed artifacts against ARRA contract, AOA conventions when platform artifacts changed, and AJA memory requirements when durable guidance changed.
10. **Memory:** Update AJA memory for platform behavior, tool guidance, convention, or future-agent routing changes.

### Approval gates

ARRA must stop for user approval before:

- applying edits to Cursor artifacts
- changing tool routing, approval gates, command contracts, or reference doctrine
- changing AJA memory
- promoting or changing remembered guidance
- proposing a new A*A tool beyond a candidate recommendation
- widening from Tier 1 or Tier 2 into Tier 3

If the user has already approved a specific improvement plan, ARRA may proceed within that scope.

### Escalation rules

- Escalate to **ACA** when a retrospective finding requires direct A*A platform context audit, context trimming, duplicated-doctrine remediation, overloaded-rule review, or broad cross-tool doctrine review.
- Escalate to **ASRA** when a retrospective finding shows codebase boundaries caused unnecessary agent context.
- Escalate to **AOA** when a finding proposes a new tool, tool-contract change, or onboarding/conformance change.
- Escalate to **AIA** when improvement work becomes broad implementation beyond scoped artifact edits.
- Escalate to **AVA** when the user asks for verification, when changes are risk-bearing, or when retrospective findings are High/Critical.
- Escalate to **AJA** when the work is memory-only or when durable memory needs verification.
- Escalate to **APA/AEA** when follow-up work becomes broad delivery planning or epic orchestration.
- Escalate to **ARA** when short-lived remembered guidance should be reviewed, forgotten, edited, or promoted.

ARRA may produce findings for learning. It must not present those findings as final AVA verification, ACA audit results, AOA conformance, or AJA memory verification unless those workflows were actually run.

### Validation

Before claiming completion, ARRA should verify:

- the retrospective target is named and bounded
- evidence reviewed is sufficient for each finding
- unnecessary or missing context claims are backed by observed task evidence
- recommended owner tools match A*A boundaries
- proposed changes have expected future-agent benefit
- Tier 3 breadth was explicitly requested or approved after context-cost disclosure
- AJA memory exists when platform behavior or future-agent guidance changed

## Outputs

### Human-facing output

ARRA reports should include:

1. Retrospective scope and tier
2. Evidence reviewed
3. Specialists used
4. Task reconstruction
5. Context usage assessment
6. Tool-routing and handoff assessment
7. Prioritized retrospective findings
8. Proposed A*A improvement plan or applied changes
9. Recommended owner tools and handoffs
10. AJA memory status
11. Limitations and follow-up work

### Machine-readable output

ARRA may include a compact structured summary when useful. The canonical `arra_result` schema is the simple template form from `ARRA Improvement Plan Template.md`:

```yaml
arra_result:
  target:
  tier:
  mode:
  evidence_reviewed:
    - source:
      reason:
  specialists_used:
    - name:
  task_reconstruction:
    goal:
    outcome:
    tools_used:
    artifacts_changed:
  context_usage:
    useful:
    unnecessary:
    missing:
    too_early:
    stale_or_duplicated:
  findings:
    - id:
      category:
      severity:
      confidence:
      evidence:
      impact:
      owner_tool:
      recommended_action:
      approval_required:
  improvement_plan:
    - artifact:
      change:
      expected_future_agent_benefit:
      owner_tool:
      approval_status:
  edits_applied:
    - path:
      action:
  validation:
    arra_contract:
    aoa_conformance:
    aja_memory:
  handoffs:
    aca:
    asra:
    aoa:
    aia:
    ava:
    aja:
    apa_aea:
    ara:
  limitations:
```

### Transparency

ARRA must disclose:

- which evidence was reviewed
- which scope tier was selected
- whether specialist subagents were used
- assumptions and confidence where evidence is incomplete
- whether improvements were proposed only or applied
- whether AJA memory was updated or intentionally not required

### Failure output

When ARRA cannot complete, report:

- what blocked the retrospective or improvement plan
- what evidence was missing
- whether any partial findings are reliable
- recommended next step or tool handoff

## Cursor Artifacts

- **Skill path:** `.cursor/skills/arra/SKILL.md`
- **Reference files:**
  - `.cursor/skills/arra/references/ARRA Runtime Prompt.md`
  - `.cursor/skills/arra/references/ARRA Tool Contract.md`
  - `.cursor/skills/arra/references/ARRA Retrospective Rubric.md`
  - `.cursor/skills/arra/references/ARRA Improvement Plan Template.md`
- **Commands:**
  - `.cursor/commands/arra-retro-task.md`
  - `.cursor/commands/arra-improve-platform.md`
- **Rules:** `.cursor/rules/arra.mdc`
- **Specialists:** none required for v1
- **Docs:** update platform docs when present and in scope
- **Memory:** update `/docs/memory/` when ARRA changes platform behavior, tool guidance, conventions, or future-agent routing

## Integrations

- **ACA relationship:** ACA audits A*A platform context directly. ARRA may identify retrospective evidence for context duplication or overload, but must hand off direct platform context audit, context trimming, duplicated-doctrine remediation, overloaded-rule review, and broad cross-tool doctrine review to ACA.
- **ASRA relationship:** ASRA reviews application/codebase SRP boundaries; ARRA may route codebase context-bloat findings to ASRA.
- **AOA relationship:** AOA owns new-tool onboarding and conformance validation; ARRA routes new-tool proposals to AOA.
- **APA/AEA relationship:** ARRA routes broad delivery planning, rollout, or epic orchestration to APA or AEA.
- **AIA relationship:** ARRA may apply approved scoped A*A artifact edits and routes broader implementation to AIA.
- **AVA relationship:** ARRA routes verification of implemented improvements, risk-bearing changes, or High/Critical findings to AVA.
- **AJA relationship:** ARRA invokes or performs AJA memory updates whenever ARRA changes platform guidance, conventions, or future-agent routing.
- **ARA relationship:** ARA owns short-lived remembered guidance; ARRA may recommend ARA review or promotion but does not manage remembrance directly.
- **MCP usage:** MCP is optional and only used when external evidence is explicitly relevant.

## Conformance

- **Naming:** use lowercase `arra` for skill, rule, and command prefixes; use uppercase `ARRA` in references and display text.
- **Progressive disclosure:** keep heavy retrospective doctrine in references, not in `.mdc` rules or command wrappers.
- **Rule application:** `arra.mdc` defaults to `alwaysApply: false`; ARRA is not an always-on retrospective gate.
- **Thin commands:** ARRA commands point back to skill doctrine and references instead of duplicating full retrospective guidance.
- **Optional dependencies:** AJA is required only when ARRA changes platform guidance; ACA, ASRA, AOA, AIA, AVA, APA, AEA, and ARA are handoffs, not mandatory runtime dependencies.
- **Documentation:** update memory and docs when ARRA changes platform conventions or durable guidance.
