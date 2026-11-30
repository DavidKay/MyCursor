# Software Factory run runtime

1. Identify the requirement, acceptance criteria, repository and intended base.
   Preserve unrelated work. Read repository instructions, the approved factory
   configuration and only applicable referenced policies and standards. Run the
   deterministic factory configuration validator. Resolve material conflicts,
   missing authority or mandatory verification gaps before proceeding.
2. Classify by impact, not diff size: lightweight for contained changes without
   material behaviour or policy impact; standard for ordinary substantive
   changes; high-risk for governance, verification, security-sensitive,
   destructive or broad-impact changes. Escalate classification when warranted.
   Apply any stricter approved repository policy. Record the approved base
   revision; changes to governance apply only to later runs after approval.
3. Implement using relevant existing A*A capabilities. Run required configured
   commands and applicable tests directly through the host, subject to existing
   permissions and execution controls. Inspect the diff and acceptance criteria.
   Never claim a failed, unavailable or skipped required check passed. If a
   candidate changes a required check, assess whether the original criteria
   remain covered; disclose any gap and resolve it before claiming readiness.
4. Review independently when the configuration or policy requires it. With
   risk-based review, high-risk changes require a reviewer distinct from the
   implementer; select independent review for standard changes when complexity
   or risk warrants it. Lightweight work can use self-review. If an independent
   reviewer is required but unavailable, report a blocker. Address findings
   within the configured rework limit; rerun affected checks and reassess review
   after changes. Do not call self-review independent.
5. Prepare the permitted branch and PR for human review. Record the requirement,
   classification, base and candidate, checks and outcomes, review, and material
   gaps. Make clear when results do not cover the final candidate. Failed or
   unavailable required checks and unresolved blocking findings prevent a
   readiness claim; a permitted draft may document a blocker. Respect delivery
   flags and host permissions. Do not merge, release or deploy.
