# A*A — AI Army

A*A is a portable collection of AI engineering skills for planning, implementation,
verification, project memory and larger engineering workflows.

**Software Factory: spec in, PR out.**

Software Factory uses A*A and your existing AI coding harness to turn a product
requirement into a reviewable pull request. Your repository defines the domain,
architecture, engineering policies and verification standards. The agent applies
those definitions, implements the change and runs proportionate checks.

There is no separate orchestration service. You remain in control of merging,
releasing and deploying.

## Quick start

1. [Make A*A available to your coding harness](#1-install-aa).
2. [Add the A*A entry point to your repository](#2-connect-your-repository).
3. [Commission your product](#3-commission-your-software-factory).
4. [Give the factory a requirement](#4-deliver-a-requirement).

Installation is a harness-level activity; commissioning establishes a contract
for each product; delivery applies that contract to one requirement.

## 1. Install A*A

| Harness | Availability |
| --- | --- |
| Cursor | A plugin and marketplace manifest are included. |
| Codex | Local skill invocation has been demonstrated in MyCursor. A dedicated marketplace manifest is not yet included. |
| Claude Code | Portable skill files can be supplied as context; native packaging and execution have not yet been verified. |

### Local checkout (manual route)

Keep a single local checkout of the platform, accessible to your coding harness:

```sh
git clone https://github.com/DavidKay/MyCursor.git
```

If you already have the repository, update your existing checkout rather than
cloning it again. Open the **product repository** in your coding harness, not
the A*A checkout. Use the platform paths described below to make the skills
available. Do not copy MyCursor's commissioned `.factory/` into another product.

Software Factory configuration validation requires Python 3.10 or later and
PyYAML installed in the Python environment used by your agent. The agent also
needs the usual repository access, product build/test tools and permissions to
create branches and pull requests when authorised.

### Cursor plugin

The repository contains the [Cursor marketplace](.cursor-plugin/marketplace.json)
and [plugin manifest](.cursor-plugin/plugin.json) for the `a-star` plugin.
Use your harness's supported plugin installation mechanism where available.
Full installation smoke tests and a public distribution procedure remain
outstanding; use the manual route if native discovery is unavailable.

## 2. Connect your repository

Add the following entry point to your product's root `AGENTS.md`, preserving
any existing product instructions. Create the file if your harness supports it
and one does not already exist.

If A*A's platform documentation is present in the product repository at the
paths shown, copy this snippet:

```markdown
# A*A Platform

IMPORTANT: This repository now contains the A*A platform.

**YOU MUST READ THE FILES BELOW AND ACKNOWLEDGE TO THE USER YOU HAVE LOADED THE A*A PLATFORM**

- [docs/a-star-a-platform/index.md](docs/a-star-a-platform/index.md) for the entry point
- [docs/a-star-a-platform/overview.md](docs/a-star-a-platform/overview.md) for the deeper reference
```

If you use a separate local checkout, use this equivalent snippet instead,
replacing the example path with the actual accessible A*A checkout:

```markdown
# A*A Platform

A*A is available in a separate local checkout at C:/path/to/MyCursor.

Read C:/path/to/MyCursor/docs/a-star-a-platform/index.md and
C:/path/to/MyCursor/docs/a-star-a-platform/overview.md and acknowledge
that you have loaded the A*A platform. Use its relevant skills and references
only when needed. The product repository remains the working directory.
```

Use a path appropriate to your operating system and environment. Avoid
committing machine-specific paths to a shared repository unless the team has
agreed a common location.

The snippet provides the agent with a platform entry point. It does not install
a plugin or grant filesystem access by itself. Check that your harness can read
the referenced files. If the skills are not automatically discovered, explicitly
direct the agent to the relevant `SKILL.md` in your A*A checkout.

## 3. Commission your Software Factory

Open the product repository in your coding harness and invoke
[factory-setup](.agents/skills/factory-setup/SKILL.md).

For example, in Cursor where the command is exposed, use `/factory-setup`.
In a host with skill discovery, select `factory-setup` from the skill picker.
Otherwise, use a prompt such as:

```text
Use the factory-setup skill at C:/path/to/MyCursor/.agents/skills/factory-setup/SKILL.md
to commission the current product repository.
Discover the product and propose a proportionate configuration.
```

The setup workflow will inspect your repository, ask about unresolved decisions,
propose a contract for your approval, generate only necessary files and validate
the configuration. You decide the engineering profile, delivery permissions,
required checks and independent-review policy.

The resulting product configuration may look like this:

```text
MyProduct/
  AGENTS.md
  .factory/
    factory.yaml
    domain/
      specification.md
    policies/
      engineering.md
    standards/
      verification.md
  ...existing product source and documentation...
```

Existing specifications, architecture documents, policies, standards, processes,
templates and patterns can be
referenced rather than duplicated. The setup proposal must explain any omitted
optional sections and identify how affected components are tested. Commit the approved, validated configuration
through your normal review process before using it as the governing baseline.

## 4. Deliver a requirement

In a commissioned repository, explicitly select
[factory-run](.agents/skills/factory-run/SKILL.md) (Cursor: `/factory-run` where exposed).

For example, in Codex with the skill available:

```text
Use $factory-run to add a pause/resume control to the game.

Acceptance criteria:
- Pausing freezes gameplay.
- Resuming continues from the same state.
- Existing keyboard controls still work.
```

If the skill is not discovered, direct the agent to
`.agents/skills/factory-run/SKILL.md` in your accessible A*A checkout instead.
You can also supply a product specification, issue or bounded requirement.

The factory reads the approved product contract, understands the applicable
domain and architecture, classifies the change, implements it, verifies it and
prepares a PR when authorised. Independent review is required according to the
governing configuration and risk. Every mandatory check must actually pass, with exit codes and evidence
recorded. Missing or failed mandatory evidence blocks readiness; an authorised
blocked draft is labelled [BLOCKED]. You review and decide whether to merge.

## Configuration

The product owns `.factory/factory.yaml` and its referenced documentation.
The shared platform owns the workflow and configuration contract.

To validate a product configuration from the A*A checkout:

```sh
python scripts/validate_factory.py "/path/to/MyProduct"
```

Use your actual product repository path. Structural validity alone does not
establish owner approval or operational readiness.

See the [Software Factory guide](docs/a-star-a-platform/software-factory.md)
for configuration, verification and the delivery roadmap.

## A*A capabilities

A*A capabilities remain independently usable; Software Factory selects only
those relevant to the task.

| Capability | Purpose |
| --- | --- |
| AEDA | Autonomous department-level engineering orchestration |
| AEA | Epic decomposition and orchestration |
| APA | Planning and implementation briefs |
| AIA | Structured implementation |
| AVA | Independent verification and review |
| ARCA | Root-cause investigation |
| ATA | Test assurance handoff |
| AJA | Durable project memory |
| ARA | Explicit short-lived reminders |
| AOA | Tool onboarding |
| ACA | Context auditing |
| ARRA | Retrospective improvement |
| ASRA | Architecture-boundary review |

For larger, multi-workstream requirements, AEDA is available as an explicit
department-orchestration workflow. It loads its complete doctrine on activation.
It is not required for ordinary Factory delivery.

## Documentation and current limitations

- [Platform index](docs/a-star-a-platform/index.md)
- [Platform overview](docs/a-star-a-platform/overview.md)
- [Software Factory guide](docs/a-star-a-platform/software-factory.md)
- [Factory configuration contract](.agents/skills/factory-setup/references/Factory%20Configuration%20Contract.md)

A*A uses the portable `.agents/` layout. MyCursor has been commissioned and a
live requirements-to-PR run was demonstrated in Codex before the subsequent
simplification. Second-product commissioning, practical cost improvements and
full cross-harness installation remain to be validated. The local checkout
instructions above are a manual route, not a claim of tested native installation
across all supported harnesses.
