# Implementations

For an existing workflow start with a [read-only audit](../skills/cobra-audit/SKILL.md) or an [individual practice](../resources/practices/README.md). Use the guides below when you want to configure a workspace or attach an executor.

COBRA maps shared conventions to the native capabilities of each platform. Choose an [implementation profile](profiles.md) (organizational, execution or personal), follow the applicable guide, and use the predefined verification criteria. A persistent organizational role is not the same as a temporary execution worker.

| Platform | Profile | Guide | Status |
| --- | --- | --- | --- |
| Grok Bot | Organizational | [Start here](harnesses/grokbot/README.md) | Documentation proposal; live pilot pending |
| OpenClaw | Organizational | [Start here](harnesses/openclaw/README.md) | Documentation proposal; live tests pending |
| Hermes Agent | Organizational | [Start here](harnesses/hermes/README.md) | Documentation proposal; live tests pending |
| Buzz | Organizational | [Start here](harnesses/buzz/README.md) | Documentation proposal; live tests pending |
| DeepSeek Harness | Execution; organizational candidate | [Start here](harnesses/deepseek/README.md) | Documentation proposal; live tests pending |
| Goose | Execution | [Start here](harnesses/goose/README.md) | Documentation proposal; live tests pending |
| Claude Code | Execution | [Start here](harnesses/claude-code/README.md) | Documentation proposal; live tests pending |
| Codex | Execution | [Start here](harnesses/codex/README.md) | Documentation proposal; live tests pending |
| Google Antigravity | Execution | [Start here](harnesses/antigravity/README.md) | Documentation proposal; live tests pending |
| ChatGPT Work | Execution | [Start here](harnesses/chatgpt-work/README.md) | Documentation proposal; live tests pending |
| Personal always-on agents | Personal | [Start here](harnesses/personal-agents/README.md) | Illustrative; product verification pending |
| Other or unknown | Select after discovery | [Start here](harnesses/generic.md) | Illustrative |

Use [COBRA Bootstrap](../SETUP.md) for a standalone workspace; attach an execution worker using the [assignment packet](../resources/templates/execution-assignment.md) and [receipt](../resources/templates/execution-receipt.md). No guide grants authority or bypasses native permission controls.

All implementations follow the [shared requirements and Definition of Done](implementation-requirements.md) and [profile acceptance criteria](profiles.md). See the [validation roadmap](roadmap.md). Status must distinguish documentation from observed and live-tested behavior. No vendor or paid service is required by COBRA.

Full organizational implementations must demonstrate [workspace recoverability](../conventions/recoverability.md). See the [Grok Bot storage example](harnesses/grokbot/storage.md) for one possible mapping and the [offline drill](../resources/recovery/README.md) for synthetic cases.

For supported harnesses the [portable bootstrap skill](../INSTALL.md) is an alternative entry point. All standalone guides inherit the optional [feedback offer](../routines/cobra-feedback.md) in the shared setup; no harness enables collection or sharing merely by adopting COBRA.
