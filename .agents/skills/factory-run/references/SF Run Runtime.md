# Software Factory run runtime

1. Identify the requirement, acceptance criteria, repository and intended base.
   Preserve unrelated work. Read repository instructions. Before implementation,
   confirm the approved base revision already contains the owner-approved
   configuration with status: commissioned. Run the deterministic configuration
   validator against that committed baseline. A draft, uncommitted setup or
   configuration attached after implementation cannot qualify. If missing,
   stop and complete commissioning separately; do not retrofit compliance. Read and apply domain.specification and the
   relevant parts of domain.architecture (when non-null), and applicable
   policies, standards, processes, templates and patterns before implementation.
   Resolve material conflicts, missing authority or mandatory verification gaps.
2. Classify by impact, not diff size: lightweight for contained changes without
   material behaviour or policy impact; standard for ordinary substantive
   changes; high-risk for governance, verification, security-sensitive,
   destructive or broad-impact changes. Apply stricter approved repository
   policy. Record the approved base revision and use its contract, workflow
   and required checks throughout the run, including self-modification.
   Candidate governance takes effect only after human approval and merge.
   Before implementation, identify affected components, required functional
   checks and their applicability from the approved contract. Reassess this
   selection if the actual change expands scope.
3. Implement using relevant existing A*A capabilities. Run required configured
   commands and applicable tests directly through the host, including checks
   made mandatory by applicable policy or standards. A structural or convention
   check does not substitute for required functional/regression tests. Inspect the diff and
   acceptance criteria. Never claim a failed, unavailable or skipped required
   check passed. For governance changes, verify against the original criteria
   and record evidence in the PR; do not substitute weakened candidate checks.
4. Independent review requires a reviewer distinct from the implementer:
   true means every change; risk-based means standard and high-risk changes;
   false exempts only work not requiring review under risk, profile or policy.
   High-risk changes always require independent review. Governance review must
   cover the final candidate against the approved base. If a required reviewer
   is unavailable, report a blocker. Address findings within the configured
   rework limit; rerun affected checks and reassess review after changes.
5. Prepare the permitted branch and PR for human review. Record the requirement,
   classification, base and candidate, checks (commands, exit codes and outcomes),
   applicable functional evidence and any omitted checks with reasons, review (reviewer
   identity, candidate and findings where required), and material gaps.
   Failed or unavailable required checks, missing independent review or
   unresolved blocking findings prevent readiness; a permitted draft may
   document a blocker. Respect delivery flags and host permissions.
   Do not merge, release or deploy.
