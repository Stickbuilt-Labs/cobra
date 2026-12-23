# Grok Bot operating model

## Domains and agents

A domain is a recursive organizational and governance object, not a native Bot, chat or sidebar section. The root Primary directs the domain; the distinct Secondary coordinates delivery. For a new domain, follow [domain creation](../../../resources/templates/domain-creation.md). Record the authorized parent, Primary, Secondary and charter. A company, project or team can be a domain when separate governance is useful.

Each specialist receives a minimal assignment: role, active domain, approved governance reference, available authorized resources, work record and escalation route. Do not create specialists merely because a skill exists. A persistent Bot is appropriate for ongoing responsibility; temporary delegated execution is useful for discrete work.

## Goal-oriented interaction

The human gives the Domain Primary a goal and Definition of Done. The Primary confirms scope and initiates dialogue; the Secondary plans or delegates tasks, tracks next actions and returns evidence. The Primary reviews results and procedural obligations. Specialists execute jobs and actions. Use [goal template](../../../resources/templates/goal.md) and the [work convention](../../../conventions/work.md).

- A casual question may require jobs but no organizational task.
- A task belongs in the canonical work record; steps belong to its plan.
- Jobs, runs, actions and tool calls are execution evidence, not additional task commitments by default.
- A goal stays incomplete if its Definition of Done fails even after every planned task is accepted.

For dialogue-driven Bot handoffs, provide goal/task ID, scope, constraints, acceptance criteria, relevant resources and escalation path. When the channel cannot fit the full request, point to a scoped durable note or use numbered parts and wait for all parts. Never truncate constraints silently.

## Decision ownership

Apply [decision ownership and reversibility](../../../conventions/operations.md#decision-ownership-and-reversibility). Carry approved decision scope, priorities, limits and reserved decisions in the assignment. Primary/Secondary dialogue resolves specialist choices using evidence and bounded review; an ordinary technical disagreement does not automatically become a human question. Verify actual consequences and recovery options, not just whether a file can be restored.

For example, an authorized worker choosing between two local implementations selects an approach, checks it against acceptance criteria and returns evidence. It can restore the previous version within scope if the check fails. The Primary reviews the result. A material choice belongs in a normal progress update, while a required release approval or final human acceptance remains a separate gate. If a choice changes the approved product goal or creates an unapproved commitment, prepare the available analysis and ask for the specific human decision with a recommendation.

## Skills, routines and knowledge

Use [recommended skills](../../../skills/README.md) only where relevant, and use native skill mechanisms available in the account. Inspect any third-party skill before installation. Do not assume that a directory copied to the shared computer is automatically registered or discovered.

Choose useful [routines](../../../routines/README.md) after the user approves owner, schedule/trigger, time zone, inputs, outputs, budget and approval boundaries. Initially propose work/blocker review, workspace health/efficiency review and knowledge maintenance. Test with native routine test controls where available and confirm saved schedule and behavior. Do not schedule duplicate reviews or authorize sensitive actions through a routine.

Prefer canonical external knowledge and work stores. Keep shared-host data and credentials within the trust boundary of every Bot able to reach them. Never use native memory as the sole authoritative source for changing facts or approved governance.

## Checkpoints and context

Use the [storage and retrieval example](storage.md) to map operational state, durable knowledge and working storage. Fetch the current assignment first. Filter authorized indexes before opening relevant sections. Prefer three lines and a reference for handoffs. The receiver must verify the complete assignment before acting.

Save [durable checkpoints](../../../conventions/recoverability.md#durable-checkpoints) during Doing and verify published outputs before Review. A replacement must be able to recover an open dialogue without local files or chat history.

## Updating COBRA

Record the adopted revision and review later changes. The Workspace Manager may propose upgrades and identify drift; the accountable human approves governance or authority changes. Do not periodically inject the entire repository into all Bots. Preserve approved local rules and verify affected instructions, resources, controls and routines after updates.

During standalone bootstrap, offer the [COBRA Feedback review](../../../routines/cobra-feedback.md) once. If the user approves local-only review, configure a reviewed deterministic collector with an approved host timer or native non-inference scheduler only if supported; verify zero model calls and owner, time zone, scope and private output. Do not use a Grok Bot routine that wakes a model. If the necessary collector or scheduler is unavailable, defer automation or offer manual feedback. Do not create an outbound submission routine; the proposed receiver is not deployed. Combine it with an existing Workspace Manager review where appropriate.

## Dialogue and delegation-first coordination

For organizational adoption, follow the [dialogue convention](../../../conventions/dialogue.md) and designate one distinct Primary and Secondary per domain. Verify independent scheduling, durable state, meaningful completion/failure callbacks or an approved deterministic queue/timer and independent review. Do not infer these capabilities from the existence of multiple agents or chat messages. If unavailable, report partial adoption. Apply relevant [dialogue acceptance checks](../../../resources/templates/dialogue-acceptance.md). Do not use idle model polling, unbounded agent conversations or automatic permission expansion. Live behavior remains unverified.
