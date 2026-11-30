# 2026-11-30 — Harden Factory-run gates

Factory-run now contains its full execution doctrine in SKILL.md; the separate
runtime reference is removed. Explicit invocation and a thin command expose
the same workflow. Mandatory checks use actual exit codes and approved success
criteria; environmental failures or incomplete evidence block readiness.
The final delivery gate reconciles all mandatory checks and required independent
review. An authorised blocked draft is explicitly labelled [BLOCKED].
Commissioning references and verification guidance are aligned.

This is a host-led contract, not a mechanical enforcement system. Existing
CI, branch protection and human review remain authoritative. No custom runner
or schema change is introduced.

Related area: [Platform tooling](../../areas/platform-tooling.md).
