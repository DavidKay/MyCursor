# Factory Independent Review

Load only when independent review is mandatory. Base policy and contract govern.
No self-review. Required floor and count must be nonzero and satisfiable; else
BLOCKED(verifier-unavailable). For governance use highest configured floor
and required lenses. Levels: ci-job 4, cloud-agent 3, cli-process 2, subagent 1.
Walk approved verifier_preference in order, skipping levels below the floor.
First eligible available harness wins. Record harness, used/floor levels,
reduced_independence (below first preference), attempted failures and CLI
identifier/command (no credentials). Never silently lower the floor.

## Availability

- ci-job: configured approved unchanged workflow and matching CI producer,
  authenticated gh, required lenses covered and publication authorised. If forbidden, try other eligible
  approved harnesses; if none, BLOCKED(ci-cannot-run).
- cloud-agent: host can start separate agent on different runtime (e.g. Cursor
  cloud Task); unknown means unavailable.
- cli-process: load [Harness Reference](../../factory-setup/references/Factory%20Harness%20Reference.md)
  in full only on reaching this level; resolve only approved CLI IDs, use
  fresh isolated candidate checkout and documented restrictions.
- subagent: independent native subagent, separate context; read-only.

If none eligible works, BLOCKED(verifier-unavailable). Fallback is for
unavailable capability, never valid FAIL or invalid verdict. Keep valid
failures if later members cannot run; apply rework/block rather than shopping
for a pass. On a harness change restart the council; retain prior evidence.

## Required lenses and evidence

N = approved verifier_count[class]: one general, two add security, three add
policy-architecture. Separate invocations, no access to other reviewers'
outputs. Use same harness for the council. If reviewer raises risk, reassess
class/floor/count; run missing lenses on same eligible harness, or restart
on newly required eligible harness. Do not rerun completed valid lenses on
unchanged candidate/same harness just because the class rose. New candidate
invalidates every result. No count reductions beyond approved contract.

For CI verifier: after mandatory local checks pass, publish the authorised
draft before waiting (Deliver). Verify exact candidate head; read
[CI Checks](Factory%20CI%20Checks.md) in full. The configured unchanged
workflow must attest all required lenses. Exact named check success = PASS,
completed non-success = FAIL, absent/pending after timeout =
BLOCKED(verifier-ci-missing). No invented individual findings/classes:
record workflow, check name, candidate SHA, lenses and conclusion as
ci_attestation. Reuse that result during Deliver. Failure needs concrete
evidence for rework; otherwise block.

For non-CI review, load [Verifier Prompt](Factory%20Verifier%20Prompt.md) in full.
Fill every placeholder; unresolved placeholders block. Reuse a single
candidate packet apart from lens: ticket/requirement and frozen verbatim
criteria list; contract + base domain, architecture (if present), policies,
standards, applicable processes and selected pattern contents;
`git diff --no-renames <BASE>...<CANDIDATE>`; changed paths/path class; actual check results, exit codes and relevant
coverage limitations. Provide relevant read-only candidate context for
unchanged dependencies and boundaries; allow bounded read-only inspection of
related files in the exact isolated candidate when available. If context
needed for a mandatory judgement is unavailable, record incomplete coverage,
not a pass. Do not include implementation explanations,
conversation, earlier reviews, rework history or risk belief. Never truncate
mandatory evidence for token savings.

Save exact raw UTF-8 JSON response and run:
`python <trusted A*A checkout>/scripts/validate_factory_verifier.py --criteria <frozen-json> --response <raw-json> --lens <lens>`.
Exit 0 PASS, 1 FAIL, 2 or other error invalid/unavailable. Require matching
JSON and exit code; retain raw response and validated result. Missing or
partial criterion evidence cannot pass. Retry invalid output once with same
lens/packet; second invalid or unavailable validator BLOCKED(verifier-invalid-output).
Council passes only when every required lens passes; deduplicate findings
by path/line/rule_ref. Record non-FAIL observations without rework. Valid
failure remains valid even if another response is invalid or passes.
