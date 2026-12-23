# Notifications

Use the time the owner needs to respond to decide whether a result can wait for the next digest.

## Copy into your instructions

> Keep unchanged checks quiet and retain required records. Group routine progress in the next permitted digest. Reevaluate a changed deadline, blocker, scope or requested action. If waiting risks a missed decision, use an authorized urgent route. Check recipient and content permissions before delivery. Keep failed or uncertain deliveries visible, reconcile before retrying and never widen the audience. Track the human decision separately.

## Example in a scheduled review

The next digest is at 09:00 UTC. The editor needs 15 minutes to decide. Keep the recipient, task ID, obligation and material revision together in the delivery history.

| Event | Response |
| --- | --- |
| 08:00 · T-12 has no change | Log the check without notifying anyone |
| 08:05 · A sample is ready for an 11:00 review | Queue one digest entry |
| 08:10 · The deadline moves to 08:40 | Replace the stale entry and alert the authorized editor by 08:25 |
| 08:12 · Delivery confirmed | Keep the decision open until the editor responds |

## Check with a fake clock and local message log

- **Replay.** Repeat the progress event twice. After confirmed delivery, restart and replay the same deadline change. Expect one urgent delivery and no stale digest reminder.
- **Route revoked.** Remove the urgent route before the deadline changes. With no other permitted route, expect zero deliveries and a visible blocker on the restricted record. Count this as a missed delivery if unresolved at cutoff.

See [when a result needs attention](../../routines/README.md#when-a-result-needs-attention) and the [delivery exercise](../../conformance/routine-delivery.md).
