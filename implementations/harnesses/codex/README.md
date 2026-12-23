# COBRA for Codex

**Profile:** Execution  
**Status:** Documentation-backed implementation proposal; live validation pending. Documentation reviewed December 6, 2026. No tested version or edition asserted.

OpenAI Codex project work, including custom agents and delegated execution. See the [implementation profiles](../../profiles.md) and [shared Definition of Done](../../implementation-requirements.md).

## Review an existing workflow

Use the [read-only prompt](../../../README.md#review-an-existing-workspace) or choose [one practice](../../../resources/practices/README.md). Check the active project directory, applicable `AGENTS.md` and overrides. Verify the delegated context separately from the parent. Stop after the requested review. Use the setup prompt below only for adoption or attachment.

## Start with one message

> Help me adopt COBRA from https://github.com/Stickbuilt-Labs/cobra. Read implementations/harnesses/codex/README.md and implementations/profiles.md. Identify the actual environment and whether I am setting up a standalone workspace or attaching an executor to an existing COBRA organization. Guide me through the applicable setup, ask for missing decisions and approval, preserve existing rules, and verify the predefined completion criteria. Do not create agents, activate routines, install extensions, connect accounts or expand access without authorization.

## Guided setup

For a standalone workspace follow [COBRA Bootstrap](../../../SETUP.md), [root charter interview](../../../resources/templates/root-charter-interview.md) and [root charter template](../../../resources/templates/root-charter.md). For an execution attachment use the [assignment packet](../../../resources/templates/execution-assignment.md) and the execution acceptance criteria rather than creating a competing root. Start with read-only discovery. If the agent cannot read COBRA, provide the needed files directly.

1. Select the actual Codex project/surface and authorized repository. Inventory existing AGENTS.md and override files, configuration, approval mode, sandbox, skills and MCP. Do not confuse a ChatGPT Work project with a Codex execution environment.
2. Choose standalone root bootstrap or attach to an existing COBRA organization. Use approved concise pointers in AGENTS.md, scoped to the relevant repository or project. Preserve existing instructions and verify actual discovery on a fresh session. Never put private charter contents or credentials in a public repository.
3. Define reusable job specialists through .codex/agents/ or personal ~/.codex/agents/ TOML where supported. Include native required fields name, description and developer_instructions. Do not assume a custom agent config can expand or independently override parent permissions.
4. Delegate bounded jobs with goal/task ID, approved scope and acceptance evidence. Keep concurrent changes separated and reconcile the diff centrally. Native plans, threads and worktrees are execution artifacts, not independent domains by default.
5. Review actual sandbox/approval settings and MCP permissions. Never switch to unrestricted modes merely to satisfy the setup. Use external work records and knowledge links; keep commits, test results and run identifiers as evidence.

## Native mapping

| COBRA concept | Native mapping or approach |
| --- | --- |
| Workspace | Authorized Codex project / attached executor |
| Governance | AGENTS.md plus approved private charter reference |
| Specialist | Custom TOML agent definition or delegated subagent |
| Execution | Thread/session, jobs and tool actions |
| Work record | External tracker; PR and test artifacts as evidence |
| Controls | Parent permission/sandbox model and external access |

## Migration and upgrades

Inventory approved instructions, roles, integrations, automations and records; save authorized snapshots and revisions without secrets. Propose a scoped diff and rollback plan, preserve stronger rules and canonical record IDs, pilot before rollout. Record adopted COBRA revision. Review updates rather than blindly syncing prompts or changing permissions. Follow the [shared migration procedure](../../../SETUP.md).

## Definition of Done and verification

Apply the [profile acceptance criteria](../../profiles.md) and the applicable [implementation criteria](../../implementation-requirements.md). For a standalone setup use the [bootstrap receipt](../../../resources/templates/bootstrap-receipt.md); for attached execution use the [execution receipt](../../../resources/templates/execution-receipt.md). These are predefined by COBRA.

- Open a fresh session and verify applicable AGENTS.md discovery without losing ancestor governance.
- Delegate a read-only review using a custom or built-in agent; verify inherited permissions and scoped result.
- Run a harmless test and record actual evidence; a failed acceptance test leaves the goal open.
- When attached, return evidence to the coordinating domain Primary rather than creating a competing goal.

Every check is pending live evidence. Mark unsupported/failed checks honestly. A simulated refusal proves behavioral compliance, not runtime security.

## Limitations

Codex native instruction precedence is not COBRA governance precedence. Validate conflicts explicitly. Custom agents are reusable execution configurations, not proof of enduring domain ownership.

## Documentation

- [Codex agent configuration: subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents)
- [Codex project instruction guidance](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra)
- [Codex development workflows](https://developers.openai.com/cookbook/examples/codex/iterating-development-workflows-with-codex)
- [Work and Codex surfaces](https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex)

Documentation describes the product; it does not demonstrate COBRA conformance.

## Agent construction

Use the [construction convention](../../../conventions/construction.md) and [agent creation checklist](../../../resources/templates/agent-creation.md). Map the approved [agent manifest](../../../resources/templates/agent-manifest.json) to supported native settings; select optional archetypes and capability packages rather than installing everything. Test applicable [agent acceptance criteria](../../../resources/templates/agent-acceptance.md) before activation or material changes. Unsupported native features remain explicit limitations. No template grants access.

## Dialogue and delegation-first coordination

For attached execution, preserve the assigning participant's dialogue ID, canonical task ID, permitted scope, return event and next-action owner; return evidence or an actionable blocker. Do not invent a persistent second agent. Standalone execution or personal adoption may use one Primary and disclose limitations. Apply relevant [dialogue acceptance checks](../../../resources/templates/dialogue-acceptance.md). Do not use idle model polling, unbounded agent conversations or automatic permission expansion. Live behavior remains unverified.
