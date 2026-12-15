# Industry terminology and interoperability

COBRA provides organizational semantics above existing harness and protocol formats. It does not replace those formats or claim industry-wide adoption of its domain terminology.

| Existing convention | COBRA mapping |
| --- | --- |
| Agent Skills | A skill is an on-demand domain resource; use the established SKILL.md packaging rather than inventing a competing format. |
| AGENTS.md | Repository instructions for coding agents; may carry or point to applicable effective governance and repository procedures. Not necessarily the domain charter. |
| CLAUDE.md / harness instructions | Native instruction entrypoints. Map approved governance into them with appropriate precedence and scope. |
| MCP tools | Callable operations exposed through MCP. Govern their invocation separately from discovery. |
| MCP resources | Data exposed by an MCP server for context. A subset of possible domain resources, not a synonym for all resources. |
| MCP prompts | Reusable prompt templates, distinct from governing instructions. |
| Plugin | Harness-dependent extension distribution format. It may bundle skills, tools, connectors, hooks or agent definitions. |
| Connector | Integration and authorization path to external services; distinguish account, tool and agent identity. |
| Subagent | A harness-native delegated agent execution or configuration. Not a child domain; an agent can work within an existing domain. |
| Session / conversation / thread | Runtime interaction state; not an organizational domain. |
| Mission / vision / initiative | Strategic planning concepts; optional organizational layers, not agent runtime primitives. |
| Project / program / operations | Distinct management concepts; programs can coordinate projects and activities, while operations sustain ongoing functions. |
| Workstream / sprint | Outcome- or subject-based grouping versus time-boxed iteration. |
| Goal / milestone / Definition of Done | Desired outcome, achieved checkpoint and acceptance conditions respectively. |
| Step / action | A step is a planned part of a task; an action is an execution operation. Workflow engines may independently use step or action for their native objects. |
| Job / task / run | Runtime terms vary across schedulers and agent libraries. Map native execution objects separately from organizational task records. |
| Workspace | Vendor usage varies (sandbox, repo, tenant, project). Here it means a configured harness instance, which can map to several native objects. |

The open Agent Skills specification defines a named directory, SKILL.md with YAML name and description, and optional scripts, references and assets. Its progressive disclosure approach aligns with this standard's context model. A playbook is a procedure; a skill is one way to package a procedure and capability for agent discovery and activation.

An implementation claiming conformance MUST document how native instruction hierarchy, context limits, tool permissions, identity, sessions and delegation map to this standard. Native system and safety restrictions cannot be overridden by domain files. Disclose unsupported controls rather than assuming files enforce them. Integration mappings SHOULD support portable identifiers, explicit status mappings and authorized access to external work and knowledge records.

A native conversation, thread or remote protocol Task may carry a dialogue but is not equivalent to its durable coordination state. Map events, participant identity, ownership, review, retry and terminal status explicitly. See [dialogue](dialogue.md).

## Cross-harness execution

The optional [A2A mapping](a2a.md) links a COBRA assignment to a remote task and verified outputs to a receipt. The [example](../resources/a2a/README.md) shows how a coordinator can recover a lost reply without repeating the job. Use existing native handoffs where they already meet the same organizational needs.

## Agent construction interoperability

A COBRA agent manifest declares organizational semantics and authorized construction intent. It is not an executable runtime definition. Map it to a native harness or an existing portable specification when supported; retain native semantics and disclose gaps. See [construction](construction.md).

- [Open Agent Specification](https://oracle.github.io/agent-spec/) supports portable agent and workflow definitions. The optional [manifest mapping](agent-manifests.md) checks a synthetic Analyst against the 26.3.1 schema and SDK. Execution and enforcement require a live pilot.
- [Agent Skills](https://agentskills.io/specification): existing portable skill packaging; do not redefine it.

## Agent discovery interoperability

The optional [discovery projection](agent-discovery.md) maps reviewed public descriptors to an A2A Agent Card and an OASF record. It keeps private manifests and review evidence outside the public output. Advertised capabilities do not grant access or authorize a handoff.

An OASF skill describes an ability; an Agent Skills package distributes instructions and supporting files. An OASF domain classifies expertise; a COBRA domain establishes an organizational boundary. Map these meanings explicitly and pin the external schema and taxonomy. See the [synthetic example](../resources/discovery/README.md) for its supported subset and validation limits.

## Capability package interoperability

The optional [package review mapping](capability-packages.md) uses native package metadata and dependency resolution. Agent Skills distribute on-demand instructions and supporting files. Standard Agent packages describe executable agents and composition behavior. A package name, installed dependency or native hook does not establish a COBRA role, permission or acceptance decision.

The [bounded example](../resources/packages/README.md) validates one Standard Agent definition and an existing Agent Skills directory with their official tooling. Its exact SDK and runtime requirements apply only to that adapter. Other harnesses can keep their supported native formats while recording provenance, compatibility, authority and execution limits.

## Further research and proposed mappings

The [external standards catalog](../references/README.md) distinguishes organizational models, runtime specifications, metadata schemas, protocols and implementation guidance. The [comparative review](../references/comparison.md) identifies possible mappings and limitations. The [tracker](../references/improvement-candidates.md) distinguishes optional reference implementations from open proposals. An A2A remote task, OASF expertise domain or native execution component must not be treated as equivalent to a COBRA organizational task, governance domain or authorized agent without an explicit mapping.

## External references

- [Agent Skills specification](https://agentskills.io/specification)
- [AGENTS.md](https://agents.md/)
- [Model Context Protocol server concepts](https://modelcontextprotocol.io/docs/learn/server-concepts)
- [OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)
- [OpenAI agent runtimes](https://developers.openai.com/api/docs/guides/agents)
- [Anthropic Agent Skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview)

- [PMI: Understanding Programs and Projects](https://www.pmi.org/learning/library/understanding-difference-programs-versus-projects-6896)
- [Scrum.org: What is a Sprint?](https://www.scrum.org/resources/what-is-a-sprint-in-scrum)
- [OpenAI: Running agents](https://developers.openai.com/api/docs/guides/agents/running-agents)

These specifications evolve. Check the deployed harness's current documentation rather than assuming every feature is portable.
