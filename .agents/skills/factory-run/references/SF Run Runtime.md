# Software Factory run runtime

## Readiness and authority

1. Resolve one target repository, one requirement and observable acceptance
   criteria. Identify the intended base and destination, check the worktree
   for existing user work, and establish host access to the needed capabilities.
   Use repository and work-record evidence first. Ask only for a missing
   decision or permission that materially blocks the run.
2. Resolve a full governing commit from evidence of owner approval, such as an
   explicitly approved revision or the owner-authorised base reference.
   Read .factory/factory.yaml and its applicable references from that commit.
   Use a separate clean checkout at that revision or read its committed
   content directly. Require a structurally valid, commissioned contract.
   Validate a clean baseline checkout using the trusted [configuration validator](../../../../scripts/validate_factory.py).
   Resolve policy warnings and conflicts with the owner when they affect readiness.
3. Record the approved contract commit, trusted A*A revision, required check
   IDs, independent-review requirement, remediation limit and delivery flags
   before edits. Resolve the tooling from a trusted pinned A*A checkout
   outside the candidate. Candidate changes to the skill, scripts, contract,
   acceptance criteria or referenced policies cannot change the current run.
   Stop if approved inputs or required capabilities cannot be established.
   Invoke an available host capability or explicitly follow its trusted A*A
   skill as doctrine. Existing opt-in metadata stays in force. Resolve older
   .cursor artifact references against the canonical .agents tree when the
   repository uses that layout. Independent verification still requires a
   reviewer distinct from the implementer.
4. Apply branch, commit, push and draft-PR permissions individually within
   actual host permissions. An explicitly selected existing branch may be
   reused when authorised. Preserve unrelated work. Use non-force pushes and
   obey protection rules. A draft-PR flag permits a draft. Promote it only
   when the owner or governing policy and host also authorise that transition
   and all gates pass. Never enable auto-merge or merge, release or deploy
   within this skill.

## Build and verify

1. Route implementation through AIA using the accepted requirement and criteria.
   Reuse existing tests and run applicable approved regression checks. Apply
   AJA to meaningful changes before making the review candidate. Commit only
   the scoped changes when permitted. Review the complete diff against the
   governing base, including memory and any proposed governance changes.
2. Confirm the approved baseline check, command, candidate scripts and
   dependencies are safe to run under the existing authority. Use trusted
   absolute Git and tool paths, a clean checkout at the full candidate
   commit, and a credential-free execution environment appropriate to the
   check. If the command or candidate behaviour exceeds the approved scope,
   stop for approval. Keep evidence outside the candidate checkout. Follow
   the [runner invocation guide](../../../../docs/a-star-a-platform/software-factory.md#run-approved-checks-and-verify-evidence)
   to run selected baseline checks and verify the saved evidence. Missing,
   failed, unavailable, timed-out, skipped or stale required checks block
   readiness. Host permission and isolation requirements still apply.

   A pinned argv can still execute check code from the candidate. Inspect the
   diff for changes to required check implementations, fixtures, imports or
   configuration that could weaken the governing criteria. A pass produced
   by those changes is supplementary. Require trusted evidence that the
   original check or an owner-approved equivalent tests the exact candidate
   against the same criteria. Use the governing implementation with candidate
   inputs when supported. A baseline-only run or a modified candidate snapshot
   cannot establish that evidence. If the original criteria cannot be
   verified, block readiness and keep the original contract in force.
3. Record acceptance and regression outcomes with direct evidence. When the
   contract requires independent review, give AVA or the independent
   reviewer the original requirement, governing commit, exact candidate,
   complete diff, standards and current evidence. An implementer cannot
   independently verify their own work. An unavailable reviewer or an
   unresolved blocking finding prevents readiness.
4. Remediate within the pinned budget. Count each round that changes the
   candidate after its initial implementation. Carry the count across
   handoffs. Stop earlier when blocked. Each changed candidate requires
   evidence bound to that commit, including final mandatory checks and
   independent review when required. Reassess affected criteria and tests.
   Keep final verification evidence in the work record or PR so recording it
   does not change the candidate reviewed.

## Deliver

- On success, push only the reviewed candidate and create a draft or update
  the existing authorised PR for the same branch and scope. Record the
  candidate and baseline pins, acceptance and check outcomes, independent
  review, remediation count and gaps. Read back the actual PR head, base
  and state before marking ready. Drift blocks promotion until reconciled
  against the pinned inputs. Recheck after a readiness change. If drift is
  detected after promotion, return the run's PR to draft when authorised
  and safe, or report the mismatch and the required human action. Stop at
  human review.
- On a blocker, report the earliest unmet gate, what evidence was obtained,
  and the smallest action that can unblock it. Keep an existing draft in
  draft. An in-scope, non-destructive candidate may be published as a
  permitted draft with the blocker recorded when useful for human review.
  Keep unverified changes off an existing ready PR. Leave an out-of-scope
  or unsafe candidate unpublished. Missing push or PR permission leaves the
  run local.
