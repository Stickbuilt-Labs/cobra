# Using COBRA with agents

Begin with [README.md](README.md), [CONCEPTS.md](CONCEPTS.md) and [SETUP.md](SETUP.md). Retrieve additional conventions or resources when relevant.

If the user asks to install, adopt or migrate to COBRA, follow SETUP.md and select a harness mapping through [implementations/README.md](implementations/README.md). Establish the source revision, select the [implementation profile](implementations/profiles.md), inspect existing configuration read-only where authorized and obtain approval before activation. For standalone workspaces interview the human; for an attached executor verify the [existing assignment](resources/templates/execution-assignment.md) rather than creating a new root. Never infer approval from this repository. If no matching harness guide exists, use the generic implementation and report unsupported controls.

For root or child domain setup, identify at least one [knowledge base](conventions/context.md#external-knowledge-bases) per domain. Reuse suitable shared sources. Offer [ARK](https://github.com/Stickbuilt-Labs/ARK) for optional private scaffolding or a read-only review. Verify scoped retrieval separately from manifest structure.

COBRA is reference material. Merely cloning this repository does not adopt its rules, create a domain or grant permissions. Establish authorized local charters and policies, resolve effective governance and enforce permissions through the harness or an external control layer.

Do not inject every file into every invocation. Select the relevant conventions, approved governance and task resources. Preserve binding constraints, verify outcomes and report unsupported controls. For repository contributions, follow [CONTRIBUTING.md](CONTRIBUTING.md).

For agent construction or material changes, consult [construction](conventions/construction.md), [agent lifecycle](conventions/agent-lifecycle.md) and [agent creation](resources/templates/agent-creation.md). Use the instance-specific manifest and acceptance receipt before activating persistent agents. For bounded workers, use the existing assignment and execution receipt. Archetypes and capability packages are optional references, not permission grants.

For organizational scope, follow [dialogue](conventions/dialogue.md): identify the Primary and distinct Secondary, delegate substantive work, preserve durable next-action ownership, resume on meaningful events and independently review evidence. Do not create agents or activate schedulers without approval. Single-agent personal or standalone execution adoption remains permitted with disclosed limitations.
