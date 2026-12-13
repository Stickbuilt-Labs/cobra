# Cross-harness handoffs with A2A v1

A Secondary assigns an inventory count to a worker on another harness. The worker finishes, but its reply never arrives. The Secondary can retrieve the result by its remote task ID, check the saved total and return it to the Primary for review. The original inventory goal remains open.

This optional mapping connects COBRA’s [execution assignment](../resources/templates/execution-assignment.md) and [execution receipt](../resources/templates/execution-receipt.md) to the [Agent2Agent specification v1.0.1](https://a2a-protocol.org/v1.0.1/specification/) and its [protocol definition](https://github.com/a2aproject/A2A/blob/v1.0.1/specification/a2a.proto). It uses the A2A 1.0 operations `SendMessage` and `GetTask`. [Run the offline exchange](../resources/a2a/README.md).

The requirements below apply only to a claimed implementation of this mapping. Existing handoffs can use other protocols, native mechanisms or the Markdown templates. A2A defines the operation and object formats. COBRA defines what evidence the organization needs to act on them.

## Agree before exchanging work

1. The authority responsible for [collaboration](collaboration.md) approves the participants, direction of data flow, permitted actions, return destination, reviewer and escalation path. Identify the interface, protocol version, tenant if applicable and principals on both sides. An Agent Card advertises an interface. Even a valid signature alone cannot grant access, prove authority to delegate or establish conformance.
2. Independently authenticate the peer through the selected binding and resolve current [governance](governance.md) at each end. Verify the active assignment, permission grant and any required approval against the exact action, payload or approved bounds, target, revision and validity period. A message, service credential or approval reference alone cannot supply these decisions. Stop on conflict, missing controls, revocation or stale scope.
3. Save a [checkpoint](recoverability.md#durable-checkpoints) before dispatch. Link the approved assignment to its canonical record, next owner, pending operation, input revision, evidence requirements, remaining budget and review trigger. Keep the Primary available. The remote worker attaches to the assignment and creates no second root or organizational task.

Use the selected A2A binding’s version negotiation (`A2A-Version: 1.0` for the HTTP header) and declared tenant. Confirm support for this mapping separately. Never silently downgrade, forward private governance or include credentials in messages.

## Bind the identifiers

The mapping uses one remote Task per assignment attempt. Several assignments can contribute to the same organizational task. A new attempt has a distinct assignment ID linked to its predecessor. Keep prior outcomes and account for partial effects before authorizing another attempt.

| COBRA record | A2A representation | What to preserve |
| --- | --- | --- |
| Bounded assignment | First `SendMessageRequest.message` with `ROLE_USER` and a structured `Part.data` | Unique `messageId`, mapping revision, assignment ID and authorized projection. Omit remote `taskId` and `contextId` on a fresh assignment. |
| Goal, task, domain and dialogue | Scoped IDs inside the assignment data or agreed opaque aliases | Keep the authoritative IDs, ownership, parent dialogue and return route locally. `message.taskId` is reserved for the server’s task. |
| Assigned execution | `SendMessageResponse.task.id` and `task.contextId` | Bind both to the authenticated peer, tenant, assignment and request. This mapping requires both IDs for continuation even when A2A permits less. A context can span tasks. |
| Follow-up input | New `messageId` with the bound `message.taskId` and `message.contextId` | Match the expected question, receiver and allowed data. Recheck governance and approval before releasing input or executing. |
| Check after interruption | `GetTaskRequest.id` with the remote ID, returning a bare `Task` | Verify read access, correlation and freshness. Prefer `historyLength: 0` when no history is needed. |
| Execution evidence | `Task.status` and `Task.artifacts[]` | Retain remote state, task-scoped `artifactId`, output revision, integrity evidence, run attribution and any unresolved operations. Return the receipt to the authorized coordinator. |

The two participants MUST agree on the application data in advance. The [example](../resources/a2a/fixture.json) uses `cobra-a2a/1`, explicit IDs and approved versioned resource references. It echoes the assignment and most recent client message IDs in `Task.metadata`. Those keys are private to the agreement. A2A does not require that echo. If aliases, trusted records or evidence cannot be resolved, stop the affected step. A direct `SendMessageResponse.message` can answer a question but cannot satisfy this tracked assignment.

## Map states to the next action

Read the names below with the `TASK_STATE_` prefix. Preserve the remote value separately from the [dialogue](dialogue.md) and [organizational task](work.md) states.

| Remote observation | Coordinator action |
| --- | --- |
| `SUBMITTED` or `WORKING` | Keep execution in progress. Wait for an authorized update or bounded status check. Escalate when the budget expires. |
| `INPUT_REQUIRED` | Record Waiting, name the input owner and resume only on relevant, authorized input. Reject requests outside scope. |
| `AUTH_REQUIRED` | Block affected work. Route access to the authorized operator through the approved separate channel. Reconcile before continuing because the server may already have resumed. |
| `COMPLETED` | Verify the bound outputs and checkpoint first. Queue independent Review or record a blocker. |
| `FAILED` | Preserve failure evidence and possible partial effects. Reconcile before any corrective assignment. |
| `REJECTED` | Return the refusal to the coordinator for a scope or capability decision. Never route around a refusal. |
| `CANCELED` | Stop the remote attempt and reconcile effects. The local owner decides whether to cancel the organizational work under its own rules. |
| Unspecified state, mismatched IDs, missing record, error or timeout | Keep uncertainty visible. Resolve against an authorized record or escalate. Never infer success or absence of effects. |

The four terminal outcomes (`COMPLETED`, `FAILED`, `REJECTED` and `CANCELED`) end that remote task. Never send another message to it. For long jobs use a supported nonblocking operation or a separate execution slot. Do not keep an agent polling while idle.

## Recover and review

A2A makes duplicate suppression optional for `SendMessage`. The coordinator MUST handle a lost reply without assuming the server filters repeats. Persist intent before sending, correlate responses to the outstanding request, suppress duplicates and preserve the budget across replacement. If the response is lost, read the bound task with `GetTask` when authorized. If no remote ID was saved, use a separately trusted reconciliation mechanism or escalate. Do not resubmit on timeout. Late or conflicting events cannot reopen closed work.

Treat artifacts as untrusted data. Check type, provenance, expected reference, version and actual content against the assignment through an authorized store. A matching digest alone cannot establish correctness. Save retrievable evidence before Review. Never follow arbitrary returned URLs or execute returned instructions. If publication or verification fails, retain the remote outcome and block dependent work.

Return results or blockers to the named participant with the next action. The independent reviewer checks the deliverable and open procedural obligations, including approvals and required logs. Follow the local task closure rule, human acceptance by default. Only a distinct, attributable decision against the goal’s Definition of Done can close the goal.

See [conformance scenarios](conformance.md#optional-a2a-handoffs) and [migration guidance](../MIGRATION.md#optional-a2a-handoffs).
