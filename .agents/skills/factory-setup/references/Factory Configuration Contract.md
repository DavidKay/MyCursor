# Factory Configuration Contract (v1)

The product repository owns .factory/factory.yaml and any referenced documents.
The plugin owns shared defaults; the product owner approves refinements.
A run must identify the approved base revision and use its contract and workflow
throughout. A run must not modify its own governing baseline to pass a gate.

## Minimum contract

```yaml
schema_version: 1
status: draft
profile: prototype
domain:
  specification: README.md
  architecture: null
policies: []
standards: []
processes: []
templates: []
patterns: []
verification:
  checks: []
  independent_review: true
execution:
  max_rework_attempts: 2
delivery:
  allow_branch: false
  allow_commit: false
  allow_push: false
  allow_draft_pr: false
  auto_merge: false
```

This is an illustrative starting template, not an approved configuration.
Profiles: prototype, production, high-risk. Apply higher-risk rules to
sensitive components via referenced policies, not by silently lowering controls.
status is draft or commissioned. An owner-approved configuration with no
unresolved mandatory decisions and structurally valid references may be
commissioned; factory-run must reject drafts even if structurally valid.
Commissioned status is not a claim that delivery works. An empty checks list
is acceptable only in a draft or if the owner explicitly documents why
there are no applicable executable checks and what alternative evidence is
mandatory. Production/high-risk missing verification must be escalated.

domain.specification is a repo-relative path to a substantive product spec
(which may already exist); architecture can be null if not relevant.
policies, standards, processes, templates and patterns are lists of repo-relative
document paths, not copies of platform doctrine. Patterns describe reusable
solutions rather than mandatory workflow steps; apply only relevant patterns.
Patterns may be omitted in existing v1 configurations (equivalent to an empty
list). New commissioning proposals explicitly assess all dimensions, explain
empty lists and obtain owner approval. Upgrade the validator before introducing
the patterns field into a previously commissioned repository. Paths must resolve inside the target
repository (including symlinks) and exist. References cannot override host
permissions, reserved human decisions or mandatory platform boundaries.
A genuine conflict blocks rather than silently choosing the weaker rule.

Each verification check declares a unique id, an executable argument list
(argv, not an interpolated shell string), repo-relative cwd, and required
boolean. A required check applies to every run; a check with required: false
can still be mandatory when an approved policy or standard makes it applicable.
Where component-specific checks are needed, specify the applicability rule and
exact command or deterministic selection rule in the referenced verification
standard; register stable commands here when practical. Missing applicable
mandatory functional checks block readiness even if structural checks pass.
Define how each mandatory check executes and what constitutes success; its
actual exit code and applicable success criteria determine the outcome. A failed
restore, incomplete run or unavailable result cannot pass. If CI is the approved
execution source, define that explicitly and require its result for the final
candidate. Do not substitute future CI or narrower checks for missing evidence.
Example only:

```yaml
verification:
  checks:
    - id: unit-tests
      argv: [dotnet, test]
      cwd: .
      required: true
  independent_review: true
```

Never assume this command applies to a repository. Only owner-approved
commands may run; argv is not itself a security boundary. Inspect command
behaviour for destructive, publishing, network or live-system effects.
Use the host’s appropriate execution controls. independent_review may be true
(always independent), false (unless the profile or policy requires it), or
risk-based (required for standard and high-risk changes; lightweight changes
are exempt unless stricter policy applies). Self-review cannot satisfy independent review. High-risk work
requires independent review and explicit human decisions at critical boundaries. A check cannot be removed mid-run to obtain a passing
outcome.

execution.max_rework_attempts is a non-negative integer, a proposed default
of two. Delivery flags are explicit booleans defaulting to false. Permission
for draft PR requires branch, commit and push permissions; host capabilities
and authorisation still apply. auto_merge must be false in v1. Deployment
and release are outside scope.

The [configuration validation guide](../../../../docs/a-star-a-platform/software-factory.md#validate-a-factory-configuration)
documents the standalone v1 validator. Human review still establishes owner
approval, readiness, policy conflicts and any exception for missing checks.
The validator reports policy gaps that require that review.
