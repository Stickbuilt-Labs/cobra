# Operations, safety and quality

## Authority and approvals

Use least privilege. Identify the acting agent, domain, service principal, target and permitted operation. Domain Primaries, Secondaries, task requests, skills, connector availability and plugin installation do not independently grant permissions. Approval gates MUST be explicit and enforced for actions outside delegated authority. External communications, financial commitments, permission and credential changes, publication, destructive operations and production changes SHOULD default to explicit human approval unless a governing authority has defined a bounded authorized procedure.

An approval records approver, action or bounded scope, target, applicable constraints, validity and decision. Material payload changes or expired/revoked approval require renewed authorization. Never route around a refusal. Scheduled workflows may operate under explicitly preapproved bounds; a schedule does not grant permission. Use narrowly scoped accounts and credentials, never store secrets in prompts, logs or repositories.

For organizational work, follow [durable checkpoints](recoverability.md#durable-checkpoints) around actions with external side effects. If a worker stops between sending a request and recording the outcome, reconcile the original operation with the provider before any retry. An absent local receipt cannot establish that the action failed.

## Decision ownership and reversibility

Within effective delegated authority, agents SHOULD choose and carry out bounded, readily reversible decisions needed to achieve the approved outcome without seeking a fresh human decision for each choice. Apply recorded priorities and constraints, use proportionate evidence and review, then verify results and adjust when needed. This covers implementation choices and bounded experiments, including trials of an internal strategy or workflow. The existence of several reasonable options MUST NOT by itself create an approval requirement. Honor an explicit request for consultation or comparison.

Human authority and subject matter expertise are distinct. Humans establish or delegate objectives, priorities, acceptable exposure and reserved commitments. Agents are responsible for specialist analysis and choices within their mandate. Investigate technical uncertainty through relevant sources, tests or qualified review; do not assume the human can resolve it merely because they own the domain. If expertise or evidence is inadequate, identify what is missing and recommend a way to obtain it.

### Practical reversibility

A **reversible decision** (two-way door) can return to an acceptable state within authorized limits of time, cost and risk. A **hard-to-reverse decision** (one-way door) has meaningful lasting consequences or cannot be acceptably undone. Classification concerns the effects, not just whether a command or edit can be reversed.

Before proceeding independently, establish that:

1. The decision and its execution fit the approved goal, delegated scope, current priorities and remaining budget. Existing approval gates still apply.
2. Likely consequences and the people, data or systems affected are bounded. Consider harm before detection and rollback, dependencies and cumulative commitments across related actions.
3. A practical recovery path is available within current authority and resources, with prior state preserved where needed. Reverting code cannot retract a disclosure, cancel an obligation or undo customer harm.
4. Results can be checked in time to respond, with a proportionate condition for keeping, correcting or reversing the choice.

Use a lightweight judgment for routine choices, not a new form or permission exchange for each action. For material decisions, retain a concise rationale, evidence, recovery path and review trigger in the existing work or dialogue record. Report material choices through normal progress updates; reporting is not a request for retroactive permission.

### Review and escalation

Use the existing [dialogue review](dialogue.md#decision-review) to challenge material assumptions and practical reversibility. Routine delegated choices may proceed before the next normal review unless a rule requires prior review. Reviewer agreement neither proves correctness nor creates authority.

Escalate the affected commitment when it is outside delegated scope, triggers an approval gate, materially changes the approved goal or constraints, needs an unresolved human preference or exposes the domain to consequences beyond its approved risk limits. Material hard-to-reverse decisions SHOULD require human authorization unless a governing authority has already authorized that specific action or a bounded procedure covering it. Uncertain reversibility warrants investigation or a smaller authorized experiment; it is not evidence of safety.

Use current applicable authorization without asking for it again; changed payloads, expired grants and revocations follow the approval rules above. Before requesting a decision, complete useful authorized preparation that makes it concrete and reviewable. Continue independent authorized work while the affected action waits. Present the recommended choice, the relevant consequences, the exact boundary or missing preference and the smallest decision needed to proceed. Ask for the human's judgment or authority, not an unexplained menu of technical options.

Examples, assuming the stated work is already authorized:

| Choice | Expected behavior |
| --- | --- |
| Choose between two suitable local implementation approaches | Choose, test and continue; report a material tradeoff in the normal update |
| Trial a different internal workflow within an approved effort budget | Run the bounded trial, observe results and retain or restore the prior approach |
| Review a contract and draft proposed language | Analyze and recommend within scope; acceptance of obligations remains a separate decision |
| Publish private information or make a commitment despite an available file rollback | Apply the relevant gate; file rollback does not undo the consequences |

This applies NEWT's [decision reversibility](https://github.com/todobino/newt/blob/main/frameworks/decision-reversibility.md) and [priority-aligned decision-making](https://github.com/todobino/newt/blob/main/methods/priority-aligned-decision-making.md). It does not grant permissions or alter approved local governance.

## Verification and activity logs

Distinguish planned, attempted, executed, verified and accepted work. Do not claim an external action succeeded without reliable evidence of the result. Verify material mutable facts using appropriate sources and label assumptions, stale information and uncertainty; do not require an external tool for every reasoning or general-knowledge statement. Preserve evidence references (artifact, task, commit, receipt or execution result) in the relevant record. High-risk outputs SHOULD receive independent review where practical.

Keep attributable records of material actions, approvals, failures, handoffs and changes. Operational activity logs may record job/run IDs, timestamps, agent identities, domain, outcome and a related task ID where one exists. They are distinct from the organizational work record: do not create a task for every logged job or model call. Avoid logging raw prompts, credentials and unnecessary personal data. Record model or tool usage and cost at a level appropriate to the deployment, subject to privacy and platform capabilities. Use timestamps with timezone or offset. Preserve audit event history with append-only or tamper-evident records where appropriate; handle retention and authorized corrections explicitly. Validate chronological ordering and placement against the chosen log format. For shared mutable storage, avoid destructive resets or overwrites and protect concurrent work with isolated edits, optimistic concurrency or equivalent controls; verify changes and actor attribution before publication.

## Routines and efficiency

A routine is an authorized recurring or event-driven workflow with an owner, purpose, trigger, inputs, permitted outputs, failure handling and observable run status. It does not imply a particular scheduler, agent invocation or schedule. Use deterministic steps for filtering, deduplication, computation and scheduling when possible. Invoke a model only when needed. Avoid redundant polling and duplicate workers. Apply execution budgets, bounded retries, idempotency and explicit escalation for persistent failures.

Workspaces SHOULD adopt useful [recommended routines](../routines/README.md) to review work, unblock agents, audit governance and operational health, maintain knowledge and improve efficiency. Choose frequency and owners according to workload, risk and resources. Record findings and follow-up tasks only where actionable. Routines may propose improvements, but MUST NOT self-amend governance or expand authority.

## Dialogue execution

Implement [dialogue](dialogue.md) using durable state, meaningful event-driven continuation, bounded retries, duplicate suppression and independent review. Keep the Primary independently schedulable; idle waiting is not inference. Use deterministic procedural checks where possible and stop on budget exhaustion, unresolved authority or acceptance. The feedback collector remains separately consented and zero-token.

## Change propagation

A standards or workflow change is not deployed merely because a file was edited. Review changes, update canonical sources, dependent skills, live instructions, runtime controls, affected routines and documentation. Validate compatibility, migrate records where necessary, notify affected owners and confirm deployment state. Use evidence for each applicable step. Preserve audit history; no release numbering system or archive directory is mandated.

Periodically audit access, governance drift, abandoned work, failed routines, duplication and resource cost. Frequency, reviewer roles and reporting channels belong in local policy or implementation guidance.

## Working-storage lifecycle

Implementations SHOULD manage [working storage](architecture.md#three-storage-layers) under a bounded retention and cleanup procedure. Identify the owner or shared scope, purpose, related work, release condition and resource budget. Use existing harness metadata and work records where possible.

Consider cleanup when work changes state, retention conditions expire or resource limits approach. Routine classification, accounting and removal SHOULD use deterministic procedures where sufficient. Acceptance can make resources eligible for review; it does not prove that every associated file is disposable.

Before removal:

1. Verify that required deliverables, checkpoints and evidence are durably stored outside the material scheduled for removal at the recorded revisions and retrievable by their intended recipients. A commit retained only in a disposable workspace or an incomplete upload is insufficient. Verify persistence and [recoverability](recoverability.md) under the declared profile; this does not mandate a cloud service.
2. Preserve active leases or equivalent in-use markers, unresolved review or retention holds, user pins, unshared changes and resources still referenced by other active work. Age or an expired marker alone does not prove a worker has stopped; reconcile or fence uncertain workers before removal. Recheck eligibility at removal time and coordinate with users of shared resources so a new consumer never receives partially removed content.
3. Treat a cache as rebuildable only when an authorized retrieval or reconstruction path is known. Preserve the minimum source evidence needed for later verification under its own retention policy before removing the only retained copy. A live URL or revision identifier alone does not guarantee that the source will remain available.
4. Restrict removal to identified managed resources within the approved procedure. Canonical records, unrelated user files and required evidence MUST NOT be deleted as incidental housekeeping. If protected resources prevent meeting a budget, pause further growth or report the specific constraint.
5. For failed or cancelled work, retain bounded diagnostics and the evidence needed to reconcile unresolved actions. Apply explicit retention conditions to remaining scratch rather than keeping all failed work indefinitely.

Record material cleanup outcomes, held resources and failures through existing operational records. Verify removal before reporting space reclaimed. A cleanup failure must remain visible; it does not imply that accepted work must be executed again. Retention periods, quotas and reclamation mechanisms belong in local policy or implementation guidance.

## One-time follow-ups

A follow-up is a request to reconsider one waiting item at a particular instant. It grants no permission to spend, send a message or change the task. A periodic obligation requires its own authorized routine.

For every pending check the harness MUST be able to recover its owner, work ID and revision, scoped request key, due instant, expiry, cancellation condition, authorized scope and remaining retry and rescheduling limits. Use unambiguous instants with expiry later than the due time. Repeating the same request returns the existing disposition. Reject conflicting reuse. Replacement supersedes the old revision without resetting the chain budget. Cancellation is idempotent and invalidates queued wakes too.

Serialize a claim against current work and cancellation state. Immediately before any effect, recheck the revision, relevant reply, open status, authority, remaining budget and time. A matching reply or cancellation recorded before that decision wins even after queuing. Ignore unrelated replies. Consume each occurrence at most once. After an effect may have started, preserve evidence and [reconcile](recoverability.md) before retrying. Cancellation cannot undo a completed action.

On restart restore remaining allowances and reconcile pending work. A due check may proceed once before expiry. Expired, superseded, closed or revoked requests MUST remain inactive. Record why and surface any outstanding obligation to its authorized owner. When the chain limit is reached, stop and identify who can decide the next step. Creating a fresh key to evade the limit is prohibited.

### Synthetic reply exercise

Wait for a quote on a specific revision. Use a local counter, a check due at 10:00 UTC and an exclusive 11:00 UTC expiry on the same day. Reset between cases and deliver the wake twice.

| Observation | Eligible checks | Evidence |
| --- | ---: | --- |
| Matching reply at 09:59 | 0 | Cancelled before enqueue |
| Reply recorded after enqueue but before action | 0 | Stale claim rejected |
| No reply by 10:00 | 1 | One consumed occurrence |
| Restart at 11:01 or permission withdrawn | 0 | Expiry or revocation recorded |

Allow one deferral within the approved horizon. Defer once, restart and request another. Expect a stopped chain with a named decision owner and zero outbound messages. Recreating this check every hour would bypass the limit.
