# Dialogue

Dialogue is a durable, bidirectional coordination relationship for advancing and reviewing authorized work. A message or handoff alone is not a dialogue. A dialogue has identifiable participants, a linked work outcome, state, an accountable next action and a reliable continuation mechanism. It is independent of any chat interface.

## Mandatory organizational behavior

In the organizational profile, every domain MUST have a distinct Domain Primary and Domain Secondary with independently schedulable execution capacity. They MUST maintain a domain dialogue capability. For each substantive accepted goal, project or task, the Primary MUST initiate or explicitly join a tracked dialogue with the Secondary or an authorized specialist. The Primary remains accountable for direction, decisions, follow-through and acceptance; the Secondary coordinates delivery, performs or delegates work, monitors evidence and reports exceptions. Direct delegation to a specialist is valid; preserve Secondary visibility and coordination where authorized. A simple question, clarification or immediate authorized decision need not create a dialogue or organizational task.

The default for leadership is delegation first: acknowledge the request, preserve its intent, assign accountable work, then yield execution capacity rather than performing long-running work inline. An exception for direct execution must be bounded, justified by the work and compatible with availability and independent review. Delegation does not transfer governing authority or remove the delegator's responsibility to follow through.

## Recursive coordination

A participant may create a child dialogue for a bounded assignment to a direct report, peer specialist or authorized executor. Direct report describes a work accountability relationship, not a second domain hierarchy or automatic permission grant. Each dialogue has one coordinating owner and one next-action owner or explicit waiting condition; one goal may link multiple dialogues. Record parent/child references without cycles, prevent circular delegation of the same responsibility and keep the canonical task/goal identity intact. A child returns evidence or an actionable blocker to its parent; it does not declare the parent's goal complete. Do not require extra agents at every execution depth.

## Durable record

Use the [dialogue record](../resources/templates/dialogue.json) as an illustrative portable shape, not a wire protocol. Store in an authorized durable coordination store or as linked metadata in the canonical work record. Maintain stable IDs, owning domain, participants and roles, parent dialogue if any, canonical goal/task IDs, current governance revision, expected outcome/acceptance criteria, assignment scope, status, next-action owner or waiting condition, reactivation trigger, deadline/review checkpoint, budget and retry limits, evidence, blockers and attributable event history. Do not copy private transcripts or secrets.

For organizational work, persist the [durable checkpoint](recoverability.md#durable-checkpoints) before transferring execution. Link the current assignment and last verified outputs. On replacement recover the outstanding duties, pending event IDs, remaining budget and next owner. Reconcile queued work before restoring the trigger. Losing a session must never reset retry limits or reactivate closed work.

## Lifecycle and continuation

| State | Meaning / next action |
| --- | --- |
| Proposed | Scope, ownership and acceptance criteria await authorization or clarification |
| Ready | Authorized next action is available |
| In progress | A named participant owns active work; checkpoint or completion event expected |
| Waiting | Awaiting a declared event, dependency, scheduled review or response |
| Blocked | A specific decision, capability or dependency prevents progress; escalate to an authorized owner |
| Review | Evidence delivered; a separate authorized reviewer checks outcome and applicable procedures |
| Accepted | Required acceptance is verified and recorded; stop |
| Cancelled | Authorized termination with reason; stop |

A failed review returns to Ready or Blocked with evidence and a bounded corrective assignment. Acceptance follows work and governance conventions, including human acceptance where required; agent review is not authority to bypass it.

The harness MUST reliably resume eligible dialogue work on meaningful events (assignment acceptance, completion, failed test, changed dependency, approval, scheduled review or timeout). Prefer durable event queues, native callbacks or deterministic timers. When a worker finishes, the result MUST reach the named reviewing participant and cause a review or an explicit queued next action. A durable checkpoint and watchdog SHOULD detect missed delivery, silent workers and stale waiting states; on timeout, use bounded retry or escalation. A message sent is not proof of receipt or progress.

## Safety, efficiency and independent review

Do not implement an unbounded model-to-model chat loop. Require finite per-dialogue execution budgets (calls/turns, time, cost and retries as applicable), duplicate suppression, idempotent event processing, single ownership of each active action and concurrency limits. Do not retry side effects blindly. If no meaningful progress is available, wait without inference. If budget is exhausted, no owner is available or governance is stale, stop affected execution and escalate. Resume only within authorized scope and renewed budget when needed. Persist state across restarts; reconcile queued actions before resuming.

The Primary MUST remain independently reachable and schedulable while the Secondary or specialists execute. Reserve coordination capacity; asynchronous assignment is preferred. A second persona on one blocking session is not sufficient. An implementation that cannot prove this behavior is partial organizational adoption, not full organizational conformance.

Every substantive dialogue MUST include review by an authorized participant other than the executor or a suitable independently controlled deterministic verifier; use human review where required. Check deliverables against Definition of Done and relevant procedural obligations, such as required logging, approvals and evidence. Use deterministic checks for mechanical rules. Higher-risk work SHOULD use independent review proportionate to risk. A model's self-report alone is insufficient.

### Decision review

Apply [decision ownership and reversibility](operations.md#decision-ownership-and-reversibility) within existing assignments. The executor owns routine choices delegated to it. For material choices, the reviewer challenges evidence, constraints, likely effects and the recovery path. Use the existing dialogue and normal checkpoints rather than requiring a separate approval exchange for every small decision.

When participants disagree, use bounded investigation or a safe authorized test where useful. The accountable decision owner, normally the Primary for unresolved domain choices, decides among acceptable options within its authority; unanimity is not required. Escalate unresolved authority, material risk or human-owned tradeoffs with a recommendation. Do not send ordinary specialist disagreements to the human merely to break a tie. Agreement between agents cannot substitute for evidence or override an approval gate.

### Authority during continuation

The dialogue scheduler does not grant access or override a charter. Resolve effective governance on each resumed action, preserve constraints in child assignments and record provenance. Do not activate timers or incur spending without approved scope. Optional COBRA Feedback remains a separate zero-token collector, not a dialogue inference loop.

### When a rule creates an obligation

Where [structured governance](structured-governance.md#obligation-lifecycle) applies, link each triggered duty to the assignment and its evidence. The next reviewer checks both the deliverable and open duties. A missing log entry can send work back for correction without repeating the original action. Keep the failed check in the history and escalate if correction is no longer authorized or the budget is exhausted.

## Profiles

Organizational: dual roles, reliable continuation and review are required at every domain. Personal: one agent may operate as Primary; a Secondary/dialogue is optional and unavailable independence is disclosed. Execution: a bounded worker participates in the assigning coordinator's dialogue when attached; standalone execution uses its declared scope and does not require a permanent second agent unless claiming organizational conformance. Independent review remains required where applicable; use a verifier or human rather than pretend two personas are independent.

See [architecture](architecture.md), [work](work.md), [operations](operations.md), [dialogue acceptance](../resources/templates/dialogue-acceptance.md) and [migration](../MIGRATION.md).

## When several workers share an outcome

Keep one accountable owner for each conflicting effect. Compare the intended change and its consumers across assignments, even when identifiers and files differ. For example, coordinate removing an interface with adding a consumer. Serialize or isolate conflicting changes and verify the combined result before acceptance. Independent reads may continue. On silence, apply [recovery](recoverability.md) before reassignment. Check current ownership at the write boundary. A late result can supply evidence but cannot revive an obsolete claim.

Where multiple dialogues draw from one limited service, implementations MUST account for their combined use within the authorized allocation. Link children to the actual shared allowance. Subdivide it or reserve against it atomically before dispatch, including retries. Serialize access if reliable concurrent reservations are unavailable. Protect capacity for current permission checks, verification and reconciliation ahead of optional scans. Release unused holds on confirmed settlement, preserve uncertain charges through restart and defer when capacity cannot be established. Sharing a limit grants no access to another participant’s data.

For consequential or disputed factual judgments, reviewers SHOULD record an initial assessment from authorized original evidence before seeing peer verdicts. Keep governing instructions visible. Record the source revision, finding and unresolved questions, then compare with the draft. Count copied summaries from one origin as a single line of evidence. Preserve material dissent and route unresolved conflicts to the accountable decision maker. A deterministic check can suffice. Label draft-visible critique and disclose any inability to isolate the first assessment.

## Asynchronous event intake

A transport receipt confirms arrival. **Acceptance** means the receiver has taken responsibility for recovery. **Settlement** records a verified outcome or an explicit terminal disposition for one event. Neither receipt nor acceptance proves the work finished.

Before acknowledging acceptance, the receiver MUST persist or reliably retain the source, authorized scope, event ID, revision or content fingerprint, recoverable reference and processing state. A durable upstream log plus a saved cursor suffices when retention covers recovery and the cursor cannot skip unsettled work. Keep gaps separately or advance only through the contiguous settled prefix. If storage fails, leave responsibility with the sender or upstream log. Event content never grants authority.

Treat identical deliveries under the same source, scope and ID as retries. Flag conflicting content under that key for reconciliation. Preserve distinct identities across domains. Serialize conflicting updates to the same work through a single current owner or equivalent conditional writes. Independent work can proceed concurrently.

Receivers MAY batch compatible items and SHOULD bound batch size and waiting time. Preserve access boundaries, ordering and deadlines. Record each disposition independently. After interruption, resume only outstanding items and [reconcile uncertain effects](recoverability.md) before retrying.

### Intake exercise

Use a local counting sink and one source. Deny the first write for domain X event A. Expect zero acceptances. Restore storage and deliver X/A twice, X/B and Y/A. Expect three scoped records. Settle both A records, interrupt B before its effect and restart with a retry of X/A. Only X/B should remain outstanding. Finish B and verify one effect per scoped record. Replay X/A with changed content and expect a conflict with no fourth effect. Retain the acceptance and settlement trace separately from effect counts.
