# Grok Bot storage and retrieval example

A shipping analyst is comparing four providers. After the computer is replaced, a new worker should find the two remaining candidates, verify the insurance terms and return the same assignment for review.

This optional implementation pattern assumes authorized access to PostgreSQL and a private GitHub domain repository. It illustrates [workspace recoverability](../../../conventions/recoverability.md). It has not been validated against a live Grok Bot deployment. Use other approved stores when appropriate.

## Map the three layers

| Responsibility | Example placement | What to keep there |
| --- | --- | --- |
| Operational state | PostgreSQL | Current task and dialogue state, next owner, trigger, deadline, budget, pending operations, approvals, obligations and artifact references |
| Durable knowledge | Private GitHub domain repository | Specifications, decision notes, research, verified outputs and any authorized durable reports |
| Working storage | Bot computer | Local checkouts, unshared drafts, intermediate calculations and rebuildable caches |

Keep the operational history and queue in durable storage. A report can cite an event without duplicating the live queue or sensitive audit log in Git. A single service can perform more than one responsibility. If PostgreSQL and the only repository clone both live on the disposable computer, the design fails the recovery requirement.

## Read the smallest useful record

For a known task, start with a scoped query like this. The example assumes one canonical task per domain and task ID. Authorize the caller independently and bind parameters in the adapter.

```sql
SELECT task_id, status, owner_id, next_step, due_at, assignment_id,
       dialogue_id, artifact_path, artifact_commit, revision
FROM tasks
WHERE domain_id = $1 AND task_id = $2
LIMIT 1;
```

For queue views, select just the fields the decision needs. Filter by authorized domain, owner and eligible state before returning data. Use a stable cursor such as priority plus task ID. Try a page of 10 to 20 rows and measure actual token use and missed work. Resolve the complete assignment and governing constraints before executing. This lookup alone confers no access.

When the path is unknown, filter a scoped discovery index such as `_index.md` before sending results to the model.

| Key | Summary | Path | Document status | Updated |
| --- | --- | --- | --- | --- |
| SHIP-4 | Quotes and insurance terms for four providers | logistics/providers.md | Draft | 2026-12-11 |
| SHIP-5 | Approved insurance criteria | logistics/insurance.md | Approved | 2026-12-10 |

The index describes documents. PostgreSQL owns live task status. Use the index to find a source, then verify the actual revision and its authority. Keep unauthorized entries out of search results. Rebuild stale index entries from the sources. A known pointer can skip this step.

## Compact handoff

The message carries the task, progress, next action and a reference to the complete record.

> **T-1042** Compare shipping providers for the approved region.
>
> **Progress** Four reviewed. Two meet the delivery requirement.
>
> **Next** Verify insurance limits for both. No outreach authorized.
>
> **Reference** Logistics assignment A7, dialogue D2, task revision 17.

In this example, assignment A7 links goal G8, the applicable governance, the current operational record and the exact repository path and full commit SHA for the comparison. It authorizes the analyst to read the approved quotes and criteria and submit the comparison to the Secondary. Only the designated publishing service may update the repository and task in this example. The analyst must cite both limits against current criteria and return the result to the Secondary in D2. If either source is missing, report the gap to the Secondary. The Primary retains responsibility for the goal.

Read the relevant sections first and expand when necessary. Recheck current authority and approval validity even when reading historical evidence. Follow the [assignment checklist](../../../resources/templates/execution-assignment.md) for attached workers.

## Save a checkpoint before review

The Secondary requests publication through the authorized service. The service verifies the active assignment and records the operation ID and intended content digest before publishing.

1. Publish the comparison under a unique revision for this assignment in the private repository. Keep it reachable for the required retention period. A stale worker must never be able to overwrite the published version. Verify the remote commit and confirm the intended reviewer can read it. A local commit alone is insufficient.
2. Update the task only if its expected revision and current owner still match. This update selects the authoritative artifact. Save the repository identity, path, commit SHA, outstanding checks and next action. In the same database transaction record the status change and a unique review event for delivery.
3. If the upload fails, keep the task out of Review. If the database update fails after a successful push, reconcile the existing commit and latest task before retrying. Never overwrite a newer assignment or duplicate an external action.
4. Deliver the event once per logical transition using its stable ID to suppress duplicates. Verify the reviewer received it. Keep task acceptance and goal verification separate.

For a clean replacement, restore approved access independently, look up the canonical assignment, retrieve the pinned comparison and restore the next authorized trigger. Reconcile any in-flight effects first. Use the [recovery receipt](../../../resources/templates/recovery-receipt.md) to verify the actual integration.

The [retrieval guidance](../../../conventions/context.md#progressive-disclosure) explains how to compare token use without dropping evidence or governance. The [offline drill](../../../resources/recovery/README.md) models the same failure boundaries with local test records.

## Retrieve, reuse and release working copies

For a read-only repository question, use an approved connector or scoped source lookup to find the relevant path and retrieve the needed content at a recorded commit. Reading a vault does not require a new clone for each bot invocation. When broad searches, offline work or tools justify a local copy, reuse a verified copy within the same authorized access scope. Check current access and whether the task requires a newer revision before reuse.

Authorized editing may need a separate writable workspace. Keep its changes distinct from the reference cache and publish required outputs using the checkpoint procedure above.

When a run finishes, an approved cleanup routine can release its disposable workspace after checking publication, outstanding review, other users of shared resources and retention conditions. Failed runs retain the required diagnostics under a bounded policy. Neither a task's acceptance nor a directory's age alone proves that its contents may be removed.

This is proposed mapping guidance, not a claim about Grok Bot's default storage capacity or cleanup behavior. Apply the [source-reuse convention](../../../conventions/context.md#source-acquisition-and-reuse) and [working-storage lifecycle](../../../conventions/operations.md#working-storage-lifecycle), then verify the actual controls.
