# Work management

## Organizational work structure

The recommended vocabulary separates strategic direction, organized undertakings, desired outcomes and execution. These are optional layers, not a required strict tree.

| Layer | Purpose |
| --- | --- |
| Mission | Enduring purpose and problem addressed |
| Vision | Desired future state |
| Initiative | Strategic direction advancing the vision |
| Project | Temporary undertaking with scope, timeline and resource budget |
| Program | Coordinated related projects and activities delivering shared benefits |
| Goal | Authorized desired outcome with observable completion criteria |
| Workstream | Related collection of work organized around a theme or outcome |
| Task | Accountable unit of organizational work |
| Step | Discrete action or checkpoint within a task plan |

A typical strategic hierarchy is mission, vision, initiatives, programs, projects, workstreams, tasks and steps. Programs coordinate related projects rather than being defined by recurrence. Omit layers that add no coordination value.

Goals are outcome objects, not a compulsory level in the work hierarchy. They may belong directly to a domain or be linked to an initiative, program, project, workstream or task as appropriate. A single goal may require one task or several projects. A project may pursue multiple goals. An accepted standalone goal may have tasks and steps without requiring a project. Keep relationships explicit rather than forcing a rigid nesting model.

Workstreams group related work by subject or outcome and may run in parallel. Sprints can time-box a portion of a workstream or draw from several workstreams; dependencies determine execution order. Milestones mark significant achievements and can be associated with a workstream, goal or project.

A project has a finite intended outcome, defined scope, time constraints and allocated resources (money, people, compute or other capacity). These constraints interact: changing scope can change resource or time requirements. A goal may also carry limits, deadlines or budgets; it describes an outcome rather than the undertaking itself.

A program is a higher-order coordination structure for related projects and activities. It can be ongoing or finite. Operations are ongoing or indefinitely recurring work that sustains a domain; recurring projects, recurring programs and routines may contribute to operations. Repetition alone does not create a program. A routine is a recurring or event-triggered workflow, not a synonym for operations.

A workstream groups related work; a sprint is a time-boxed iteration, not its synonym. A milestone is an observable achievement or checkpoint, often at the end of a workstream or project phase; it is not a task or a time-box. A milestone may depend on several tasks or workstreams. The Definition of Done (DoD) specifies conditions for accepting an outcome, while a deliverable is an output. An organization may use a shared quality standard plus outcome-specific acceptance criteria. Do not confuse completion of a checklist with acceptance of the intended result.

Domains and work objects are orthogonal: a project can have its own domain when separate governance is useful, but does not have to. A domain may have many projects, programs or goals.

## Work, jobs, tasks and runs

Work is activity toward an outcome. Organizational work is the subset undertaken to meet a domain's objectives, commitments, projects or operational responsibilities. A task represents a discrete accountable unit of organizational work. A job is a unit of agent or automated execution; a run is an execution instance. These are logical distinctions, not requirements for a particular job scheduler or data schema.

A task may contain several steps and require several jobs or runs across multiple agents and humans. Steps describe the task plan; jobs describe execution. A step can require multiple jobs, one job can cover several steps, and a job need not map to a step. Runtime workflow steps and tool calls are not automatically organizational steps. In this standard, an action is a discrete execution operation such as a tool call, command, write or human action. A planned step may be realized by multiple actions, and an action may occur without a task. Use steps for the organizational plan and actions for actual execution; map native harness terminology rather than requiring renaming. A job can also exist independently of a task. A single conversation may produce multiple jobs; a failed job may be retried in a new run. Job plans, tool calls, temporary checklists and reasoning are not automatically organizational tasks.

| Example | Classification |
| --- | --- |
| Answer a question using existing documents | Job(s); no organizational task needed by default |
| Brainstorm possible project names | Job(s); ideas, not tasks unless accepted as actionable commitments |
| Prepare and send a requested supplier email for a company project | Organizational task; drafting, approval and sending may be separate jobs |
| Generate a weekly domain review | Routine with jobs/runs; create or update organizational tasks only for actionable findings |
| Deliver a product release | Organizational work comprising tasks, dependencies and multiple agents/jobs |

Classify work by purpose and accountability, not duration, complexity or whether a tool is used. An immediate action can be organizational work. A lengthy exploratory question can remain an agent job. A domain SHOULD define clear intake criteria and exemptions for low-impact interactions.

## Authoritative work record

A domain managing organizational tasks MUST designate an authoritative, durable work record. It SHOULD be external to the workspace and harness: a shared task system, independent database, structured files or another durable store that authorized humans, agents and other software can read and write without reliance on the originating harness.

External means independently accessible and controlled, not necessarily hosted remotely. A repository on local infrastructure may qualify; an agent's private memory, chat transcript, internal execution queue or harness-only task list does not qualify as the recommended external record.

For shared organizational work, participants MUST have an authorized interoperable way to read and update the canonical record, directly or through an approved integration. A harness-native tracker can be an interface or a synchronized view, not an isolated competing source of truth. Define the canonical source, identity mapping, access boundaries and conflict handling. If an external record cannot be used, document the limitation and a migration/export approach; do not claim independent interoperability when it is absent.

For full organizational conformance the record MUST survive loss of the execution environment. Apply [durable checkpoints](recoverability.md#durable-checkpoints) during Doing, including after significant progress and before handoff, suspension or Review. A replacement must be able to recover the next action without reconstructing the assignment from a conversation.

## Task model and intake

A task has a stable ID, owning domain, accountable owner (agent or human), action/outcome, state and completion criteria. It may have an ordered or dependency-based step checklist. Steps need not become separate task records unless independently assigned, tracked, accepted or otherwise important for accountability. A subtask is still a task; a step is normally part of its parent's execution plan. It SHOULD carry priority, dependencies, related task IDs, evidence and timestamps where useful. Parent-child task relationships are independent of domain relationships. Projects may group tasks without becoming domains.

Before executing tracked organizational work, find the existing task or create one with a clear action and owner. Avoid duplicates. Keep uncommitted ideas and reference information out of the task queue. A job's internal execution checklist does not have to be copied into the work record; link relevant jobs or results when useful.

## Readiness before delegated execution

For tracked work selected for delegated execution, a domain MUST define how it distinguishes a submitted request from an executable assignment. Apply the same criteria across people, agents, imports and integrations. Keep exemptions for other work explicit. A record can be complete as a proposal, finding or coordination tracker and still carry no execution authority.

- **At intake** the author SHOULD provide a verifiable outcome, scope and exclusions, relevant sources with rationale, dependencies, observable acceptance criteria, a reproducible check and evidence to return. Include a refusal or failure case proportionate to risk. Reuse existing records and link supporting material.
- **Before dispatch or resumption** the selector MUST independently validate the current assignment against the domain's required fields and assess its substance. Check source relevance, feasibility, consistency, duplicate ownership, active conflicts and whether the evidence would actually demonstrate success. Verify prerequisites and authority separately. A label, prior review or author assertion alone cannot grant readiness.
- **When a check fails** withhold the affected assignment, identify the specific omission and follow the existing selection policy for remaining work. Preserve priority and dependency order. An invalid request cannot authorize its own repair, execution or escalation.
- **When material inputs change** invalidate stale reviews and repeat affected checks before further effects. Bind the decision and rationale to the reviewed revision. Report any checks the harness could not perform.

A domain MAY use automated validation, event-driven feedback, periodic reconciliation or a human reviewer. Implementations SHOULD make repeated feedback idempotent and keep untrusted submission text separate from executable policy. No particular template, model or task system is required.

### Example and verification

With six review slots and five occupied, submit a complete assignment that expects two new starts. The format check passes. The substantive review must identify that only one slot is free and withhold dispatch. Submit the same request by a second channel and verify the same decision without duplicate work. Correct the expected count and verify the new revision is reviewed before selection. Withdraw authority and confirm that even a valid revision cannot start. Record the revisions, reasons and observed start counts without copying restricted material.

## Lifecycle

Every tracked task MUST have an unambiguous state, permitted transitions and closure criteria. The recommended interoperable mapping is:

| State | Meaning |
| --- | --- |
| Backlog | Accepted or queued, not actively being worked |
| Doing | In progress with a responsible owner |
| Blocked | Cannot progress without a dependency, decision or capability |
| Review | Work delivered, pending acceptance or verification |
| Completed | Accepted and closed |
| Cancelled | Terminated without completion; retain the reason |

The first four are active states. Implementations may map terminal states to native close/archive features. Domain policies may define additional states and work-in-progress limits, provided mappings are explicit.

Default closure requires human acceptance after the agent supplies evidence and moves the task to Review. A policy MAY delegate closure for defined low-risk work with verifiable criteria and an audit record. Approval for a task does not imply permission for gated external actions. Record partial completion and blockers truthfully. Reopen failed acceptance or invalid closure with a reason.

Acceptance of the outcome is separate from choosing how to achieve it. A human closure requirement does not require human approval of each intermediate method; agents apply [decision ownership and reversibility](operations.md#decision-ownership-and-reversibility) within their delegated scope while preserving the final acceptance gate.

## Goals and domain coordination

A goal is an authorized desired outcome with observable completion criteria. It is the recommended primary interface for directing sustained agentic work. A human may describe the outcome, constraints, known steps or milestones and what success looks like without specifying every task. The accountable human establishes or explicitly delegates authority to establish goals; agents MUST NOT independently redefine an approved objective. Preserve the original request and confirm material changes.

An accepted organizational goal SHOULD have a stable ID, owning domain, accountable Primary, original request, desired outcome, Definition of Done, applicable limits, linked tasks and dependencies, status and evidence. Workstream and milestone links are optional. Record it in or link it from the authoritative work record rather than only storing it in an agent's conversation. A request without clear completion criteria may be refined with the Primary before execution; do not fabricate acceptance criteria or authority.

The recommended interaction pattern is outcome-first: the human describes a goal to the Domain Primary; the Primary initiates a durable [dialogue](dialogue.md), delegates planning and delivery to the Secondary or an appropriate specialist, and remains available. The Secondary coordinates execution, monitors progress and returns evidence. The Primary reviews the outcome against the Definition of Done and obtains required acceptance. The user may supply a detailed plan or specific tasks instead. A goal is not a blanket approval for gated actions.

The Domain Primary is the main coordination point for domain objectives and substantive work requests. In organizational domains it MUST initiate or join a dialogue and delegate first, with the Secondary or an authorized specialist. Maintain a named next-action owner, event-driven continuation, budget and independent review. Advance authorized work while useful progress is possible, without generating unnecessary activity or exceeding budgets and permissions. When all available work is complete, blocked or awaiting its authorized trigger, the team may be idle.

For each accepted goal, the Primary SHOULD deliver a completion report with evidence, or a blocked report identifying the cause, available options and specific decisions needed to resume. Keep blocked goals visible until resolved, cancelled or accepted by the accountable authority.

## Goal progress and acceptance

Goals SHOULD be persistent, independently identifiable objects in the authoritative work record, with their own status, ownership and acceptance criteria. Conversations, threads, tasks, jobs, runs, actions, deliverables and evidence may be associated with them through identifiers. A harness MAY present active goals as progress indicators, lists, conversations or threads. Presentation is not the canonical work record. Progress SHOULD derive from the authoritative plan and evidence, not model self-reports or the number of calls, tokens or completed jobs.

A simple indicator may display accepted required tasks out of total required tasks (for example, 5 of 10). Label it as task completion, not estimated effort or outcome completion. If weighted progress is used, define the weights and denominator before reporting; expose changes to the plan and avoid double-counting nested tasks or shared dependencies. For unknown scope, use indeterminate progress instead of a fabricated percentage. Show blocked items and review status separately. Never mark a goal complete solely because its tasks or steps are checked off: its Definition of Done MUST be verified against actual outcomes or deliverables and any required acceptance obtained. Goal completion is a separate, attributable status transition. Authorized verification may be automated when criteria are machine-checkable and policy permits, or performed by a human reviewer. If acceptance fails, record the evidence, reopen or revise the plan within authorized scope and keep the goal incomplete. A 100% task count can coexist with a goal awaiting validation.

## Handoff size and completeness

Prefer three short lines and a scoped reference to the complete assignment. This example delegates a comparison and keeps the outreach restriction visible.

> **T-1042** Compare shipping providers for the approved region.
>
> **Progress** Four reviewed. Two meet the delivery requirement.
>
> **Next** The analyst must verify insurance limits before recommending a provider. No outreach authorized.
>
> [Assignment A7](../implementations/harnesses/grokbot/storage.md#compact-handoff) includes the scope, criteria, evidence and return route.

The receiver MUST retrieve and verify the current assignment, constraints and authority before acting. The summary is a notification. If the reference is inaccessible, pause the dependent work and obtain the complete authorized packet. A limited channel may carry numbered parts if all parts are received and checked. Never truncate material constraints to meet a size target.

## Ownership, handoffs and evidence

Each task has one accountable owner at a time. The Primary or Secondary coordinates work and delegates within authority; the accountable owner remains explicit. Link delegated organizational work to a dialogue in the organizational profile. A handoff includes task ID, outcome, scope, constraints, required inputs, completion criteria and escalation route. Confirm ownership when transfer occurs; delegation of a step need not transfer task ownership.

Material progress, state changes, decisions, completion and cancellation MUST leave a durable attributable record with task ID, actor, timestamp and evidence as applicable. Job-level telemetry and activity logs are operational evidence, not a substitute for the organizational work record. A tracker history may itself serve as the audit record if suitable; duplicate comments and repository log lines are not universal requirements. Preserve privacy and scope access to summaries.

A domain SHOULD set prioritization, work-in-progress limits, intake and review policies suited to its workload. Use the lowest overhead workflow consistent with accountability.
