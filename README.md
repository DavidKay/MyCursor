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

## Why Software Factory?

A coding agent can implement a ticket, but without an agreed understanding of
the product it must repeatedly infer your architecture, conventions, permissions
and what "done" means. Different agents may make different choices, run different
checks or treat incomplete evidence as success.

Software Factory separates those durable engineering decisions from individual
requirements. Commission the repository with its owner, then apply the approved
contract to each delivery run. The aim is consistent, proportionate delivery
with less repeated discovery and fewer arbitrary decisions, not an additional
engineering department or a promise that an AI cannot make mistakes.

```mermaid
flowchart LR
    A["Shared A*A skills"] --> S["factory-setup"]
    P["Product code, docs and existing tools"] --> S
    O["Engineering owner decisions"] --> S
    S --> C["Approved product contract"]
    C --> R1["factory-run: requirement A"]
    C --> R2["factory-run: requirement B"]
    R1 --> H["Evidence-bearing draft PRs"]
    R2 --> H
    H --> M["Human review and merge decision"]
    M -. "Reviewed contract refinements" .-> C
```

- **Setup** establishes reusable product knowledge and delivery authority.
- **Run** applies that knowledge to one bounded requirement and its candidate.
- **Review** checks the evidence before a human accepts the change.

Each run pins the approved repository base and trusted platform revision.
A change to the contract cannot retrospectively relax the rules of its own
delivery. Refine the contract through reviewed changes as the product evolves.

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
available. A*A is the platform, not a commissioned product. Commission the
actual product repository separately; never copy another product's contract.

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

### What happens during setup?

```mermaid
flowchart TD
    D["Discover existing product docs, tools and harnesses"] --> P["Propose one proportionate configuration"]
    P --> A{"Owner approves files, checks and authority?"}
    A -- "No / unresolved" --> P
    A -- "Yes" --> W["Write only approved files and references"]
    W --> V["Validate structure and obtain required baseline evidence"]
    V --> G{"All mandatory commissioning decisions and evidence satisfied?"}
    G -- "No" --> B["Draft: report blockers"]
    G -- "Yes" --> C["Commissioned: owner reviews and commits contract"]
```

Setup is read-only during discovery apart from permitted bounded harness
probes; it asks only material unresolved questions. It prefers the repository's
existing tests, linters, CI and engineering documents to generating replacements.
It proposes missing starter processes and templates, but writes only approved
artefacts. It does not implement a ticket or automatically install tools, commit
or change repository protection. Required checks must have real baseline
evidence; a valid YAML file is not sufficient.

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
    processes/              # approved missing starters, if needed
    templates/              # approved missing starters, if needed
  ...existing product source and documentation...
```

Existing documents can be referenced rather than copied. The eight
[starter processes and templates](.agents/skills/factory-setup/references/Factory%20Setup%20Templates.md)
are proposals, not extra gates or deliverables. Commit the approved, validated
configuration through your normal review process before using it as the
governing baseline.

### What does commissioning change for future runs?

| Commissioning decision | Why establish it once? | Effect on each factory-run |
| --- | --- | --- |
| Domain and architecture | Avoid rediscovering product intent and boundaries. | Read approved product guidance before implementation. |
| Policies and standards | Agree engineering constraints and what counts as sufficient evidence. | Apply mandatory constraints and resolve all applicable checks, including policy-conditional ones. |
| Processes, templates and patterns | Reuse the team's practices instead of inventing a workflow or document format. | Load only applicable guidance; reuse the existing PR template if present. |
| Verification commands and CI | Make repeatable checks mechanical rather than ask an AI to guess. | Execute approved commands, capture actual exit codes and assess success criteria; wait only for mandatory CI. |
| Tracker and acceptance criteria | Establish where requirements and readiness come from. | Resolve the ticket or permitted supplied text; stop before coding if required input is missing. |
| Risk and independent review | Spend additional verification effort where impact justifies it. | Classify every changed path; high-risk changes always require independent review. Other classes follow the approved policy. |
| Approved reviewer harnesses | Separate the owner's choice of verification strategy from a machine's availability. | Resolve only approved eligible harnesses; never fall below the independence floor. |
| Rework budget and delivery permissions | Bound costs and preserve human authority. | Limit remediation cycles, create a draft PR only when permitted, and stop for human review. |

These decisions are held in ordinary repository files and the
[configuration contract](.agents/skills/factory-setup/references/Factory%20Configuration%20Contract.md).
They are shared across runs, not re-interviewed for every requirement. They
also do not remove the need to understand the particular change or its affected
components.

### Validation is tool-agnostic

The Factory coordinates checks; the product owns the tools. Prefer native
build, test, lint, static analysis and security tooling. Custom checks may use
any appropriate language. There is no Factory-specific enforcement runner.

For example, a JavaScript product might approve this **fragment** of its
configuration (not a complete contract):

```yaml
verification:
  checks:
    - id: lint
      argv: [npm, run, lint]
      cwd: .
      required: true
    - id: gameplay-tests
      argv: [npm, test]
      cwd: .
      required: false
  independent_review: risk-based
```

If its verification standard makes `gameplay-tests` mandatory whenever
gameplay code changes, a gameplay defect must pass both checks. A contained
documentation change might only need lint and other applicable checks.
`required: false` does not waive a policy-conditional requirement.

Setup establishes what these commands actually cover and how to recognise
success. Run executes the approved applicable checks against the committed
candidate; missing tools, skipped tests or failures cannot be treated as
passes. Mandatory CI results must be successful and traceable to the exact candidate,
approved producer and workflow identity where applicable. Local commands are tool-agnostic; the current built-in CI check source is
GitHub check runs.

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

### What happens during a run?

```mermaid
flowchart TD
    P["1. Prepare: approved base, ready requirement, applicable checks"]
    I["2. Implement: bounded change"]
    V["3. Verify: commit candidate, execute local checks, classify risk"]
    R{"4. Review: independent review required?"}
    A["Independent reviewer using approved harness and lenses"]
    D["5. Deliver: publish authorised draft and obtain mandatory CI"]
    C["6. Conclude: assess all readiness gates and record evidence"]
    Q{"All mandatory gates passed?"}
    Y["READY: human review"]
    B["BLOCKED: evidence and reasons"]
    W{"In-scope failure and rework budget remaining?"}
    P --> I --> V --> R
    R -- "No" --> D
    R -- "Yes" --> A --> D
    D --> C --> Q
    Q -- "Yes" --> Y
    Q -- "No" --> B
    P -- "Not ready" --> B
    V -- "Check failure" --> W
    A -- "Review failure" --> W
    D -- "CI failure" --> W
    W -- "Yes: new candidate" --> I
    W -- "No" --> B
```

The diagram shows the normal lifecycle. If the independent reviewer is an
approved CI job, the draft must be published before waiting for that reviewer;
the same draft and candidate-bound result are reused in Deliver. A blocked
run only publishes a draft when authorised. Rework is bounded and a new
candidate invalidates earlier candidate evidence.

### Worked example: pause/resume

Assume setup approved the example checks above and risk-based review with one
independent reviewer for standard changes. A gameplay change is classified as
standard in this illustrative run.

1. **Prepare:** freeze the three acceptance criteria, read gameplay architecture
   and applicable feature guidance, resolve lint and gameplay tests as mandatory.
2. **Implement:** add the control and relevant regression tests without unrelated
   changes; commit the candidate.
3. **Verify:** run both checks, record exit codes and success criteria, and
   classify the actual candidate.
4. **Review:** an independent reviewer receives the requirement, approved
   governing documents, diff and check evidence. The response validator checks
   coverage of the frozen criteria and computes the verdict.
5. **Deliver:** create one authorised draft PR, using the approved PR template,
   and obtain any configured mandatory CI results for its exact head.
6. **Conclude:** report READY only when every required gate passes; otherwise
   record BLOCKED and the unresolved reason.

An illustrative outcome summary (not an executed run):

| Evidence | Example outcome |
| --- | --- |
| Lint | PASS — exit 0, approved criteria met |
| Gameplay tests | PASS — exit 0, regression cases executed |
| Independent review | PASS — all required criteria covered, no blocking finding |
| CI | No mandatory CI in this example |
| Rework | 0 of 2 allowed |
| Result | READY for human review; not merged |

If the gameplay tests fail, the Factory cannot describe this candidate as
READY even if a reviewer thinks the implementation looks correct. It may
repair an evidenced failure within the approved budget; the new candidate
must be verified again. An unavailable required reviewer or missing CI
result also blocks readiness. Conversely, a genuinely lightweight change
may not need independent review if the approved contract permits that.

The PR contains a concise check table and structured Factory evidence. This
supports a human review; it is not a guarantee of correctness or an
automatically enforced merge policy. Repository permissions and branch
protection remain the actual authority for publication and merging.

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

A*A uses the portable `.agents/` layout. MyCursor is intentionally not a
commissioned Factory. Earlier dogfooding informed the design but its product
contract has been removed. There is one canonical contract, without a version
field or legacy mode. The current workflow has not yet been demonstrated end
to end on a real product. Representative commissioning,
runtime adherence, actual credit savings and cross-harness installation remain
to be validated. The local checkout instructions above are a manual route, not
a claim of tested native installation across all supported harnesses.

The diagrams describe the intended skill behaviour, not a separate service
or a deterministic execution engine. The configuration and reviewer-response
validators are deterministic; the host agent still coordinates the workflow
and collects evidence. See the
[single-contract review and proof plan](docs/memory/changes/2026-12/2026-12-02-factory-single-contract-review.md)
for known gaps, implemented corrections and the recommended comparative trial.
