# Recommended domain-agnostic routines

A routine is a recurring or event-triggered workflow. These recommendations describe operational outcomes, not vendor-specific prompts, cron expressions or fixed schedules. Adopt the routines that fit the workspace's scale, risks and workload. Combine them where efficient and assign an accountable owner; the owner need not perform every step.

| Routine collection | Recommended owner | Purpose |
| --- | --- | --- |
| [Domain work and coordination](domain-coordination.md) | Each Domain Primary and Secondary, including root | Follow through on work, handoffs, blockers and commitments |
| [Workspace health and improvement](workspace-management.md) | Workspace Manager | Governance compliance, logs, agent health, reliability and efficiency |
| [COBRA Feedback review](cobra-feedback.md) | Workspace Manager or combined Root Domain Primary | Optional local review of adoption friction and improvement opportunities; offered during bootstrap, off until approved |
| [Knowledge maintenance](knowledge-management.md) | Knowledge Manager or domain knowledge owner | Keep durable information discoverable, current and trustworthy |

Dialogue continuation is core coordination, not an optional periodic routine. See [dialogue](../conventions/dialogue.md). A watchdog can detect stalled work with deterministic checks; do not continuously invoke models to poll.

Frequency is local policy. Daily or weekly may be reasonable for active teams; smaller deployments may use less frequent or event-driven reviews. Use deterministic checks first, invoke models for judgment and report meaningful findings instead of repeating unchanged information.

Each adopted routine should declare its owner, trigger, authorized scope, sources, expected output, evidence, budget, failure handling and escalation route. Do not assume routine approval grants extra permission. A routine may create an organizational task for an actionable finding, not for every routine run.

## When a result needs attention

Apply this guidance after the routine determines what needs reporting and who owns the decision. Existing [authority and approvals](../conventions/operations.md#authority-and-approvals) and [domain escalation routes](domain-coordination.md) still govern. Completion alone need not interrupt anyone.

### Required safeguards

- Before delivery, check current authority for the recipient, route and minimum necessary content. A failed route MUST NOT expand the audience. A required report or decision MUST stay visible until satisfied or explicitly resolved under policy. If no authorized route can meet the deadline, surface a blocker to the accountable owner through an authorized path or retain it in the restricted work record when none exists.
- Distinguish attempted delivery, confirmed delivery and a human response. A receipt cannot decide a request. Reconcile uncertain sends before retrying. Preserve the pending decision and its deadline through restart.
- Compare recipient, work item, obligation and material revision before suppressing a repeat. A digest entry is still pending delivery. A changed deadline, blocker, scope or required action MUST trigger fresh evaluation even after a previous notification.

### Recommended defaults

| Situation | Response |
| --- | --- |
| Idle check or unchanged result | Record silently. Keep required audit evidence. |
| Useful progress with no time pressure | Combine updates in the next permitted digest. Respect quiet hours. |
| A material blocker needs attention soon | Notify the authorized person promptly if waiting would jeopardize the response window. |
| A decision exceeds delegated authority | Route it to the accountable decision owner with the action needed and deadline. Track the reply separately. |

Use the latest safe notification time, allowing time for the recipient to act. An optional message can wait through quiet hours. If a mandatory decision cannot wait, use a permitted urgent route or report the delivery blocker. Never infer an exception from urgency alone.

See the [synthetic delivery exercise](../conformance/routine-delivery.md) for a replay and separate measures of noise and missed obligations.


See [dependency security](dependency-security.md) for daily coverage, authorized remediation and review.
