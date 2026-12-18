# COBRA for Grok Bot

Profile: [Organizational](../../profiles.md).

Status: documentation-backed implementation proposal, checked December 6, 2026. No end-to-end Grok Bot workspace has been tested from this repository yet.

This guide is for the Grok Bot desktop/mobile agent product, not ordinary Grok chat or Grok Build. Follow [COBRA Bootstrap](../../../SETUP.md).

## Start here

1. Open Grok Bot and create or select your primary Bot. If you already have an established workspace, use migration mode.
2. Send your primary Bot the following message:

> Adopt COBRA from https://github.com/Stickbuilt-Labs/cobra. Read SETUP.md and implementations/harnesses/grokbot/README.md. You are my proposed Root Domain Primary. Guide me through the root charter interview, draft my charter and domain manifest, ask me to approve them, and verify the setup. Keep existing rules intact until I approve changes. Do not create extra Bots, enable routines, connect accounts or change permissions without authorization.

3. Answer its questions and approve the proposed charter and configuration. Follow the native manual steps the Bot cannot perform.
4. Ask for a [bootstrap receipt](../../../resources/templates/bootstrap-receipt.md).

## Implementation guides

- [Setup and migration](setup.md): fresh workspace, persistent role and governance, existing workspace audit.
- [Operating model](operations.md): domains, agents, goals, tasks, jobs, routines and records.
- [Storage and retrieval example](storage.md) using PostgreSQL, a private GitHub knowledge base and disposable local files.
- [Verification and rollout](verification.md): tests, limitations and reference deployment plan.
- [Tool efficiency pilot](verification.md#tool-efficiency-pilot) for controlled read comparisons and capability checks.

## Native mapping

| COBRA | Grok Bot |
| --- | --- |
| Workspace | The configured personal Bot environment |
| Root Domain Primary | The designated primary Bot |
| Root Domain Secondary | A distinct independently schedulable Bot; verify before organizational activation |
| Dialogue | Durable scoped record plus verified event delivery and review; Bot messages alone are insufficient |
| Domain | Logical scope represented by an approved charter, manifest and records; sidebar sections can aid navigation |
| Agent | Named Bot with persistent role and conversation |
| Workspace Manager / Knowledge Manager | Responsibilities assigned to the primary Bot initially or to authorized specialist Bots |
| Persistent governance | Approved charter/policies plus native remembered instructions and explicit retrieval/verification |
| On-demand resources | Scoped files, knowledge stores and selected skills |
| Handoff | Bot-to-Bot messages or shared records, subject to access and approval |
| Routine | Native scheduled/event-triggered routine or approved external mechanism |
| Work record | Independent tracker, database or files; chat and memory are not the canonical record |
| Approval | Native approval mechanisms and user-approved boundaries; verify actual enforcement |

Personal Bots on the same account share files, sign-ins and compute. Treat domain separation within that account as logical unless independently enforced. Do not put information or credentials on the shared host that another Bot must not be able to reach. Use separate authorized accounts or independently isolated services for sensitive boundaries. Team Bots require a separate review of their sharing, access and compute behavior before adoption.

## Official references

- [Create and manage Bots](https://docs.grok.com/grok-bot/bots)
- [Computer and apps](https://docs.grok.com/grok-bot/computer-and-apps)
- [Approvals and privacy](https://docs.grok.com/grok-bot/approvals-security-and-privacy)
- [Skills and routines](https://docs.grok.com/grok-bot/skills-routines-and-automations)
- [Teams and enterprises](https://docs.grok.com/grok-bot/teams-and-enterprises)
- [FAQ](https://docs.grok.com/grok-bot/faq)

These sources describe platform capabilities, not verified COBRA conformance. Features and plan restrictions may change.

## Agent construction

Use the [construction convention](../../../conventions/construction.md) and [agent creation checklist](../../../resources/templates/agent-creation.md). Map the approved [agent manifest](../../../resources/templates/agent-manifest.json) to supported native settings; select optional archetypes and capability packages rather than installing everything. Test applicable [agent acceptance criteria](../../../resources/templates/agent-acceptance.md) before activation or material changes. Unsupported native features remain explicit limitations. No template grants access.

## Dialogue and delegation-first coordination

For organizational adoption, follow the [dialogue convention](../../../conventions/dialogue.md) and designate one distinct Primary and Secondary per domain. Verify independent scheduling, durable state, meaningful completion/failure callbacks or an approved deterministic queue/timer and independent review. Do not infer these capabilities from the existence of multiple agents or chat messages. If unavailable, report partial adoption. Apply relevant [dialogue acceptance checks](../../../resources/templates/dialogue-acceptance.md). Do not use idle model polling, unbounded agent conversations or automatic permission expansion. Live behavior remains unverified.
