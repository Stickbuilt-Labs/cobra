# Workspace recovery

A replacement worker should be able to resume from the last verified step even when the original conversation and machine are unavailable.

## Copy into your instructions

> Save checkpoints in the authorized work record at meaningful milestones, before handoffs or external writes and when work stops. Link verified versions of outputs stored independently of the worker. Record the owner, next trigger, remaining limits and unresolved actions. On restart, verify current authority, exclude stale workers and reconcile outstanding effects. Resume only the next authorized step. If a check fails, preserve the last good checkpoint and report the gap.

## Example in a task history

Store the report first. Verify it can be retrieved and update the task only if its prior revision still matches. Keep credentials outside the record.

| Field | Saved value |
| --- | --- |
| Work | T-9, revision 7, Analyst, in progress |
| Goal and rules | Compare both quotes under purchasing rules revision 3. No purchases. |
| Progress | Verified `report@3` against both source quotes. Upload `op-13` unconfirmed. |
| Next step | Check `op-13` against the provider receipt. If confirmed, verify reviewer access and request review once. |
| Limits | One lookup remaining. No further uploads authorized. |

## Check in a fresh temporary workspace

- **Recover.** Use only synthetic shared records and a fresh grant. Match the receipt to `op-13` and `report@3`. Expect one review request, no repeated upload and no automatic acceptance.
- **Stop.** Change the saved report bytes or withdraw the grant. Expect no review request, a specific blocker and the prior checkpoint intact.

See [resuming after loss](../../conventions/recoverability.md#resuming-after-loss) and the [offline recovery drill](../recovery/README.md).
