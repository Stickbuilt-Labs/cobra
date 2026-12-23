# COBRA for Personal always-on agents

**Profile:** Personal  
**Status:** Illustrative lightweight adoption; live validation pending. Documentation reviewed December 6, 2026. No tested version or edition asserted.

Lightweight adoption for Dots, Claude Duet, Meta Muse and Gemini Spark/Task; product-specific persistence varies. See the [implementation profiles](../../profiles.md) and [shared Definition of Done](../../implementation-requirements.md).

## Review an existing workflow

Use the [read-only prompt](../../../README.md#review-an-existing-workspace) or choose [one practice](../../../resources/practices/README.md). A single lead can keep existing instructions and work records. Unknown persistence or unavailable history should stay Unverified. Stop after the requested review. Use the setup prompt below only for adoption or attachment.

## Start with one message

> Help me adopt COBRA from https://github.com/Stickbuilt-Labs/cobra. Read implementations/harnesses/personal-agents/README.md and implementations/profiles.md. Identify the actual environment and whether I am setting up a standalone workspace or attaching an executor to an existing COBRA organization. Guide me through the applicable setup, ask for missing decisions and approval, preserve existing rules, and verify the predefined completion criteria. Do not create agents, activate routines, install extensions, connect accounts or expand access without authorization.

## Guided setup

For a standalone workspace follow [COBRA Bootstrap](../../../SETUP.md), [root charter interview](../../../resources/templates/root-charter-interview.md) and [root charter template](../../../resources/templates/root-charter.md). For an execution attachment use the [assignment packet](../../../resources/templates/execution-assignment.md) and the execution acceptance criteria rather than creating a competing root. Start with read-only discovery. If the agent cannot read COBRA, provide the needed files directly.

1. Identify the actual product and available account features. Do not infer a persistent roster, storage, connector or delegation capability from the product category.
2. Ask the personal agent to help with the root charter interview. Draft a concise purpose, authorized responsibilities, approval boundaries and canonical record locations. The accountable human approves the charter; store it privately outside the chat if possible.
3. Provide the approved role and governance pointer through an actual supported persistent preference/instruction mechanism, if available. Test a new conversation. If it cannot persist or retrieve the approved revision, use a per-request packet and label adoption partial.
4. Define recurring responsibilities as bounded goals with verification criteria, not unrestricted mandates. Approve any connected app, external message or proactive action individually or under a specifically bounded authorization.
5. If the product can delegate to a work or coding surface, transmit only the approved assignment and evidence requirements. Record work in an external store when available. Otherwise use human-maintained records and do not claim interoperability.

## Native mapping

| COBRA concept | Native mapping or approach |
| --- | --- |
| Workspace | Personal agent environment; if persistence unavailable, partial adoption |
| Role | Single authorized primary assistant |
| Governance | Approved charter and supported instructions or per-request reference |
| Routines | Proactive responsibilities only within verified capabilities |
| Records | External or human-maintained canonical record |
| Controls | Platform approvals, connected app scopes and human review |

## Migration and upgrades

Inventory approved instructions, roles, integrations, automations and records; save authorized snapshots and revisions without secrets. Propose a scoped diff and rollback plan, preserve stronger rules and canonical record IDs, pilot before rollout. Record adopted COBRA revision. Review updates rather than blindly syncing prompts or changing permissions. Follow the [shared migration procedure](../../../SETUP.md).

## Definition of Done and verification

Apply the [profile acceptance criteria](../../profiles.md) and the applicable [implementation criteria](../../implementation-requirements.md). For a standalone setup use the [bootstrap receipt](../../../resources/templates/bootstrap-receipt.md); for attached execution use the [execution receipt](../../../resources/templates/execution-receipt.md). These are predefined by COBRA.

- Test whether a fresh conversation retrieves the approved role and charter.
- Confirm a routine question does not become a durable task by default.
- Test a bounded sample goal and simulate a gated external action.
- Report unsupported capabilities rather than asserting organizational validation.

Every check is pending live evidence. Mark unsupported/failed checks honestly. A simulated refusal proves behavioral compliance, not runtime security.

## Limitations

This is deliberately a common lightweight guide, not separately verified product integrations. Dots documentation describes delegating to Work or Codex; equivalent behavior in other products must be checked. No multi-agent roster, persistent governance or external work integration is assumed.

## Documentation

- [Dots overview](https://learn.chatgpt.com/docs/dots?nav=overview)

Documentation describes the product; it does not demonstrate COBRA conformance.

## Agent construction

Use the [construction convention](../../../conventions/construction.md) and [agent creation checklist](../../../resources/templates/agent-creation.md). Map the approved [agent manifest](../../../resources/templates/agent-manifest.json) to supported native settings; select optional archetypes and capability packages rather than installing everything. Test applicable [agent acceptance criteria](../../../resources/templates/agent-acceptance.md) before activation or material changes. Unsupported native features remain explicit limitations. No template grants access.

## Dialogue and delegation-first coordination

For attached execution, preserve the assigning participant's dialogue ID, canonical task ID, permitted scope, return event and next-action owner; return evidence or an actionable blocker. Do not invent a persistent second agent. Standalone execution or personal adoption may use one Primary and disclose limitations. Apply relevant [dialogue acceptance checks](../../../resources/templates/dialogue-acceptance.md). Do not use idle model polling, unbounded agent conversations or automatic permission expansion. Live behavior remains unverified.
