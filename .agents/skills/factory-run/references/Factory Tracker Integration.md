# Factory Tracker Integration

Use only configured tracker or authorised writes; never query unrelated systems.
Resolve full ID matching id_template ({n} = [0-9]+) as-is; digits-only fill
{n}; otherwise ask once. Linear MCP/CLI, ADO MCP or az boards, GitHub
authenticated gh scoped to owner/repo. Tracker none uses supplied text.
If configured tracker unreachable, permit only complete inline title,
description and acceptance criteria (source supplied, verified false,
INTAKE UNVERIFIED); otherwise BLOCKED(intake-access).

Tracker readiness: nonblank title/description, at least one explicit criterion;
state not Done/Closed/Cancelled/Duplicate (GitHub closed also not ready);
no unanswered human comment newer than last description edit ending with
a question mark. If comment check not determinable, record
question_check: not_determinable, not proof of no questions. Apply configured
definition_of_ready in full. If unmet, BLOCKED(intake-not-ready), no code;
post unmet items only if evidence_comment authorised and write access exists.

Link-back strictly by configured options:
- pr_link_comment: Factory run <run-id>: PR <url>.
- evidence_comment: outcome and concise evidence summary with run ID and
  candidate SHA; requested separate-author tests message once after intake:
  "Factory run <run-id>: separately authored acceptance tests are requested
  for this change. If you have them, commit them to the working branch before
  implementation."
- status_transition: approved in_progress at implementation start, in_review
  when draft exists. Missing exact status: skip and record
  status_transition: skipped (status not found).

For comments search existing prefix Factory run <run-id>:; edit/reconcile
rather than duplicate, preserve authorised content. Read back actual writes.
Do not repeat unchanged statuses/links. For Slack notify.kind slack, one
message to configured target after PR exists and at final READY/BLOCKED
(ticket, run ID, outcome, URL); avoid duplicate final messages. If unavailable,
record notify: skipped (no slack access). none: no notification.
No fabricated writes or permission escalation. Do not overwrite a newer human
decision; material changes invalidate affected requirement/check evidence.
