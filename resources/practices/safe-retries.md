# Safe retries

A service can save a draft just before the connection drops. An empty local log leaves the outcome unknown.

## Copy into your instructions

> Before an authorized external write, save a stable operation ID, target, exact input revision and approval reference if required. Allow only one worker to act on that operation. Record the result or uncertainty immediately. On interruption, check the original operation against trusted provider evidence. If the result is unclear, hold the write and tell its owner. Retry only after confirming no effect, excluding a late first attempt and rechecking authority and limits.

## Example in a draft scheduler

Save one job row before calling the service. For a provider that supports an idempotency key, use the operation ID within its documented scope and lifetime. Never reuse a key for a changed draft.

| Operation | Target | Input | Approval | State |
| --- | --- | --- | --- | --- |
| `op-17` | `studio/drafts` | `caption@4` | `draft-only@2` | `unconfirmed` |

On restart, match the provider receipt to the same operation, account, action and content. Save the verified draft ID. A similar title, an empty search page or an expired key leaves the write on hold. Publishing needs its own authority.

## Check with a fake service

- **Match.** Record one draft, drop the reply and restart the worker. Return the matching receipt. Expect one draft, one confirmed ID and zero publications.
- **Mismatch.** Repeat with a receipt for `caption@3` or no lookup available. Expect a visible unresolved operation and zero additional writes.

See [durable checkpoints](../../conventions/recoverability.md#durable-checkpoints) and [authority and approvals](../../conventions/operations.md#authority-and-approvals).
