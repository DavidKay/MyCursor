---
name: factory-setup
description: >-
  Commission or update a repository-specific Software Factory: discover the
  product, interview its owner, establish approved engineering policies, standards, processes, templates,
  patterns and verification checks, and generate the minimal .factory/ artefacts needed
  for future requirements-to-PR delivery.
disable-model-invocation: true
---

# Software Factory — commissioning

Mission: establish a repository-specific engineering contract for the A*A
capabilities, not another implementation or verification army.

Use when the owner explicitly requests factory setup, commissioning or a
configuration review. Do not use to implement a product feature, change
governing policies during a delivery run, or create a new A*A tool (use AOA).

## Doctrine

Read all three required references completely through end-of-file before
proposing a final contract or mutating the workspace. Owner approval and
successful mandatory baseline validation are commissioning gates, not optional
recommendations:

1. [Factory Setup Tool Contract](references/Factory%20Setup%20Tool%20Contract.md)
2. [Factory Setup Runtime Prompt](references/Factory%20Setup%20Runtime%20Prompt.md)
3. [Factory Configuration Contract](references/Factory%20Configuration%20Contract.md)

Load [Factory Harness Reference](references/Factory%20Harness%20Reference.md) in full
before R5 harness discovery, and [Factory Setup Templates](references/Factory%20Setup%20Templates.md)
in full before creating artefacts. Truncation, excerpts, line limits or uncertain
end-of-file are incomplete. Until required doctrine is complete, allow only
read-only orientation. Read existing repository instructions and applicable
policy before any mutations.

## Workflow

Discover → interview → propose → obtain explicit owner approval → generate →
validate → report. Do not ask questions whose answers can be established from
repository evidence. Explicitly assess every configuration dimension; empty
optional sections must be deliberate owner-approved decisions, not omissions.
Never assume missing domain rules or elevated authority.

AIA implements subsequent product changes; AVA independently reviews them;
AEDA coordinates multi-capability delivery; AJA records durable changes when
available. Do not load their doctrine or launch specialists merely to set up a
factory. AOA owns platform-tool onboarding, not product commissioning.

This version commissions configuration only (schema version 2 for new
contracts, including approved enforcement rules and the fixed runner asset in
`assets/`). It does not execute the requirements-to-PR workflow, run a daemon,
run the smoke test, or promise independent verification. Report approved and unresolved decisions,
files, checks actually performed, limitations, and specialists used (or None).
