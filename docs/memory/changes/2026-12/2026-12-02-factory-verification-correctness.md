# 2026-12-02 — Factory verification correctness (simplification PR 1)

Fix the correctness issues identified in the context audit before trimming
commissioning or runtime doctrine. Resolve all applicable mandatory checks,
including policy-conditional checks. Bind results to the candidate and original
enforcement tree; changed enforcement governance is a blocked draft for
separate review, not a self-approved bypass. Keep the original contract runner-free. CI verification
publishes the authorised draft before waiting, covers required lenses, and
reuses matching check evidence. Validate independent JSON responses with a
small deterministic Python check, including exact acceptance-criterion coverage.
Partial coverage now fails. Existing schema and configured review counts remain.

No automatic contract migration, runner replacement or weakening of gates.
PowerShell execution and end-to-end CI/agent integration require host testing.

Related: [Software Factory](../../../a-star-a-platform/software-factory.md).
