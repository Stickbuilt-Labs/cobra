# COBRA for Claude Code

**Profile:** Execution  
**Status:** Documentation-backed implementation proposal; live validation pending. Documentation reviewed December 6, 2026. No tested version or edition asserted.

Local or cloud coding execution under approved repository instructions. See the [implementation profiles](../../profiles.md) and [shared Definition of Done](../../implementation-requirements.md).

## Review an existing workflow

Use the [read-only prompt](../../../README.md#review-an-existing-workspace) or choose [one practice](../../../resources/practices/README.md). Check which project instructions and custom agent definitions were actually available to each participant. An existing `AGENTS.md` or `CLAUDE.md` alone cannot prove what a subagent received. Stop after the requested review. Use the setup prompt below only for adoption or attachment.

## Start with one message

> Help me adopt COBRA from https://github.com/Stickbuilt-Labs/cobra. Read implementations/harnesses/claude-code/README.md and implementations/profiles.md. Identify the actual environment and whether I am setting up a standalone workspace or attaching an executor to an existing COBRA organization. Guide me through the applicable setup, ask for missing decisions and approval, preserve existing rules, and verify the predefined completion criteria. Do not create agents, activate routines, install extensions, connect accounts or expand access without authorization.

## Guided setup

For a standalone workspace follow [COBRA Bootstrap](../../../SETUP.md), [root charter interview](../../../resources/templates/root-charter-interview.md) and [root charter template](../../../resources/templates/root-charter.md). For an execution attachment use the [assignment packet](../../../resources/templates/execution-assignment.md) and the execution acceptance criteria rather than creating a competing root. Start with read-only discovery. If the agent cannot read COBRA, provide the needed files directly.

1. Open Claude Code in an authorized project. Inventory existing CLAUDE.md/AGENTS.md, rules, skills, hooks, MCP and permission settings; preserve approved contents.
2. Choose standalone root bootstrap or attach to an existing organization. Store private charter and work records outside public source code. Add only a short approved reference and repository-specific guidance to CLAUDE.md (or the supported AGENTS.md convention); verify discovery in a fresh session.
3. Use project custom agents in .claude/agents/ for reusable bounded roles. Use native Agent tool delegation, or agent teams only where supported and approved. Team members and subagents are execution workers unless separately established as enduring authorized agents.
4. Pass canonical goal/task ID, acceptance criteria and governance revision with delegated jobs. Keep parallel writers on nonoverlapping files or approved worktrees. Require parent integration and test evidence.
5. Review permission mode, tool permissions, hooks, sandbox and external access. Do not enable bypass modes or experimental team features automatically. Use an authorized tracker or project record for organizational tasks; native plans are execution aids.

## Native mapping

| COBRA concept | Native mapping or approach |
| --- | --- |
| Workspace | Authorized project environment or attached execution surface |
| Governance | CLAUDE.md/AGENTS.md reference plus trusted charter |
| Worker | Custom subagent definition or team member |
| Job | Session, delegated work or team assignment |
| Resources | Skills, scoped files, reviewed MCP |
| Controls | Native permissions, hooks, sandbox and service access |

## Migration and upgrades

Inventory approved instructions, roles, integrations, automations and records; save authorized snapshots and revisions without secrets. Propose a scoped diff and rollback plan, preserve stronger rules and canonical record IDs, pilot before rollout. Record adopted COBRA revision. Review updates rather than blindly syncing prompts or changing permissions. Follow the [shared migration procedure](../../../SETUP.md).

## Definition of Done and verification

Apply the [profile acceptance criteria](../../profiles.md) and the applicable [implementation criteria](../../implementation-requirements.md). For a standalone setup use the [bootstrap receipt](../../../resources/templates/bootstrap-receipt.md); for attached execution use the [execution receipt](../../../resources/templates/execution-receipt.md). These are predefined by COBRA.

- Verify fresh-session instruction discovery and applicable governance revision.
- Delegate a non-sensitive review to one custom agent and check its boundaries and results.
- Verify approval for a gated action without performing an unauthorized side effect.
- Test goal acceptance separately from task completion; link PR/test evidence to the canonical record.

Every check is pending live evidence. Mark unsupported/failed checks honestly. A simulated refusal proves behavioral compliance, not runtime security.

## Limitations

Repository instructions, auto memory and custom agent definitions are not a secure resolver or permanent organizational roster. Local and cloud controls differ; record the actual surface and edition.

## Documentation

- [Claude Code overview](https://code.claude.com/docs/en/how-claude-code-works)
- [Cloud execution](https://code.claude.com/docs/en/claude-code-on-the-web)

Documentation describes the product; it does not demonstrate COBRA conformance.

## Agent construction

Use the [construction convention](../../../conventions/construction.md) and [agent creation checklist](../../../resources/templates/agent-creation.md). Map the approved [agent manifest](../../../resources/templates/agent-manifest.json) to supported native settings; select optional archetypes and capability packages rather than installing everything. Test applicable [agent acceptance criteria](../../../resources/templates/agent-acceptance.md) before activation or material changes. Unsupported native features remain explicit limitations. No template grants access.

## Dialogue and delegation-first coordination

For attached execution, preserve the assigning participant's dialogue ID, canonical task ID, permitted scope, return event and next-action owner; return evidence or an actionable blocker. Do not invent a persistent second agent. Standalone execution or personal adoption may use one Primary and disclose limitations. Apply relevant [dialogue acceptance checks](../../../resources/templates/dialogue-acceptance.md). Do not use idle model polling, unbounded agent conversations or automatic permission expansion. Live behavior remains unverified.
