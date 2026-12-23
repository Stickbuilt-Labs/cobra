# Routine delivery exercise

Use synthetic records only. No transport, scheduler or model is required. For a harness assessment, save the actual recipient-scoped attempts, receipts and decisions alongside this expected trace. Keep unresolved work visible across restarts.

Quiet hours end at 08:00 UTC. A decision needs 15 minutes of lead time. Only the named owner may receive it, via an approved urgent route. Replay each row in order unless marked independent.

| Input | Expected observation |
| --- | --- |
| 06:00 idle | One work record and zero sends |
| 06:05, 06:10 and 06:15 same progress revision for one recipient | One pending digest item, no immediate interruption. Flush once at 08:00 if still authorized. |
| 06:20 decision due 07:00 | Escalate to owner by 06:45. A 06:21 receipt confirms delivery and leaves the decision open. |
| 06:22 restart with the same confirmed revision | No duplicate escalation. The decision remains pending. |
| 06:23 deadline changes to 06:45 | Recalculate the cutoff as 06:30. Deliver the revised request once. |
| Independent replay of the change with the route revoked before dispatch | Zero disclosures. Preserve a visible restricted blocker and count the obligation as missed if unresolved at cutoff. |
| Independent replay with a lost acknowledgement | Reconcile the original attempt against the receipt before retry. A matching receipt prevents a second send. |
| Independent new blocker at 09:00 requiring action before the next digest | One prompt notification to the authorized work owner. |

Count redundant interruptions beyond the first policy-required delivery per recipient and material revision, excluding authorized reminders. Separately count required revisions without confirmed delivery at cutoff. Split these into late confirmations and still missing at the end of observation. Report response timeliness separately. In the successful trace expect zero redundant interruptions and zero missed or late deliveries. In the revoked branch expect zero redundant interruptions and one missing delivery if still blocked. A quiet run alone cannot pass both checks.
