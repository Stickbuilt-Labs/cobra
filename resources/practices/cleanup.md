# Working storage cleanup

A retention period tells you when to review a file. The last copy of a deliverable may still be sitting in an old working folder.

## Copy into your instructions

> Limit cleanup to approved managed storage. Preview each candidate with its owner, purpose and release condition. Protect active work, pinned files, unshared edits, review holds and evidence for unresolved actions. Verify durable copies and a permitted way to rebuild caches. Before authorized removal, recheck for new users or holds and prevent concurrent use. Keep uncertain items and report why. Verify removal before reporting reclaimed space.

## Example in a cleanup preview

An existing policy reviews temporary media after 30 days. The preview checks each resource against the current board and storage records.

| Candidate | Evidence | Decision |
| --- | --- | --- |
| T-22 preview cache, 36 days | Source revision 8 retrievable, rebuild tested, no active users or holds | Eligible for approved cleanup |
| T-23 draft, 45 days | Only copy of unshared edits | Keep and flag missing checkpoint |
| T-24 diagnostic log, 60 days | Upload still disputed | Preserve the required evidence under its retention policy |

## Check using a synthetic inventory in dry-run mode

- **Eligible.** Confirm the preview lists only the T-22 cache for removal, with reasons for both holds. A preview reclaims zero bytes.
- **New consumer.** Simulate a worker claiming T-22 after the preview. Expect the final check to withhold removal. If the quota remains exceeded, report the constraint without widening cleanup.

See [working-storage lifecycle](../../conventions/operations.md#working-storage-lifecycle) and [what must survive](../../conventions/recoverability.md#what-must-survive).
