# External standards and prior art

Reviewed December 9, 2026. This catalog supports ongoing comparison and improvement of COBRA. Inclusion is not endorsement, dependency, formal standards status or a claim of interoperability. The five primary references are selected for conceptual relevance, not popularity or market share.

## Primary references

| Reference | Kind | Scope and relevance |
| --- | --- | --- |
| [Moise](https://moise-lang.github.io/) | Academic organizational model and programming framework | Explicit organization structure, collective goals and normative rules. Closest organizational prior art in this review. [Research on the organizational model](https://www.cambridge.org/core/journals/knowledge-engineering-review/article/exception-handling-in-multiagent-oriented-programming/0CE4A9AC0DE4EDDF2B818B8315AE2CF8). |
| [Oracle Open Agent Specification](https://github.com/oracle/agent-spec) | Portable declarative runtime specification | Models, agent components, flows and multi-agent execution. [Reviewed language specification 26.1.0](https://oracle.github.io/agent-spec/26.1.2/agentspec/language_spec_26_1_0.html). |
| [Standard Agent Specification](https://standardagentspec.org/) | Open agent construction and runtime specification | TypeScript definitions, packaging, composition and runtime contracts. [Agent definitions v0.2.0](https://standardagentspec.org/0.2.0/specification/agents/) and [runtime v0.2.0](https://standardagentspec.org/0.2.0/infrastructure/runtime/). |
| [Open Agentic Schema Framework (OASF)](https://docs.agntcy.org/oasf/open-agentic-schema-framework/) | AGNTCY metadata and discovery schema | Standard descriptions of agent capabilities, expertise and artifact locators. [Schema repository](https://github.com/agntcy/oasf), [record guide](https://docs.agntcy.org/oasf/agent-record-guide/), [discovery extension](https://docs.agntcy.org/oasf/discovery-extension/) and [Agent Directory](https://docs.agntcy.org/dir/overview/). |
| [Agent2Agent (A2A)](https://a2a-protocol.org/latest/specification/) | Open inter-agent communication protocol | Discovery, requests, asynchronous work status, authentication requirements and result artifacts. [Agent Card](https://a2a-protocol.org/latest/specification/agent-card/); reviewed the current 1.0-era specification, not a live implementation. |

See the [comparative analysis](comparison.md) for differences, conflicts, possible mappings and limitations. See [improvement candidates](improvement-candidates.md) for prioritized follow-up work. These documents are non-normative.

## How the Moise review affected COBRA

Design follow-up on December 11, 2026. The [Moise overview](https://moise-lang.github.io/) and [Normative Programming Language documentation](https://github.com/moise-lang/npl#norms) describe organizational roles and commitments with activation, fulfillment, expiry and deactivation. This comparison uses the published conceptual model and NPL documentation. It targets no binary release or interchange format.

[Structured governance v1](../conventions/structured-governance.md) adopts the separation of structure, work and norms. COBRA defines its own five rule types and links a missed duty to a bounded dialogue correction. It preserves earlier failures after correction. An assignment never supplies permission merely because a duty exists. See the [report example](../resources/governance/README.md).

An implementation could use [Open Policy Agent](https://www.openpolicyagent.org/docs) for decisions over structured inputs. The harness would still need to verify the inputs, maintain obligations and enforce each decision. Neither an OPA adapter nor a JaCaMo integration has been validated. The examples run locally without either dependency.

## Foundational complementary standards

| Reference | Purpose | Relationship to COBRA |
| --- | --- | --- |
| [AGENTS.md](https://agents.md/) | Project-specific agent instructions, originated with OpenAI and collaborators | Use as an instruction entrypoint; local file precedence does not override binding governance. |
| [Agent Skills](https://agentskills.io/specification) | Portable capability packages centered on SKILL.md, originated at Anthropic | Already used by the COBRA Bootstrap skill and catalog; distinguish a skill from authorization to use its tools. |
| [Model Context Protocol (MCP)](https://modelcontextprotocol.io/docs/learn/server-concepts) | Standard interfaces for exposing tools, resources and prompts, originated at Anthropic | Adopt for tool and resource integration where supported; enforce scoped permissions separately. |

These standards and A2A are hosted by the Agentic AI Foundation under the Linux Foundation, according to its [December 2025 founding announcement](https://www.linuxfoundation.org/press/linux-foundation-announces-the-formation-of-the-agentic-ai-foundation) and [October 2026 project announcement](https://www.linuxfoundation.org/press/agentic-ai-foundation-announces-four-new-projects-agent-skills-open-responses-openenv-and-opensandbox). The foundation stewards multiple specifications and projects; it is not itself a single agent definition standard.

## Vendor engineering guidance

Useful for implementation design, but not equivalent to a harness-neutral organizational standard:

- [OpenAI: Building agents](https://developers.openai.com/tracks/building-agents) and [Agents SDK](https://openai.github.io/openai-agents-python/): instructions, tools, guardrails, orchestration, evaluation and runtime support.
- [Anthropic: Building effective agents](https://www.anthropic.com/research/building-effective-agents): distinguish predefined workflows from autonomous model-directed execution and favor simple composable designs. Originally published in December 2024; the page notes that its tooling examples have evolved.
- [Vercel agent stack](https://vercel.com/agents): agent construction and deployment using its open-source eve framework and supporting infrastructure. This is an implementation stack, not an independent organizational specification.

Continue to use existing interoperable formats where they fit. Do not automatically implement every listed protocol or replace working native integrations. Review actual supported versions, schemas, permissions and test evidence before claiming compatibility.

## A2A follow-up

On December 13, 2026 the [handoff example](../resources/a2a/README.md) used the [v1.0.1 specification](https://a2a-protocol.org/v1.0.1/specification/) and [tagged protocol definition](https://github.com/a2aproject/A2A/blob/v1.0.1/specification/a2a.proto) for SendMessage and GetTask. The [mapping](../conventions/a2a.md) preserves the distinction between remote execution and local acceptance. The example exercises operation bodies offline. Live bindings and public discovery remain separate work.

## Agent manifest follow-up

On December 14, 2026 the [manifest example](../resources/manifest/README.md) used [Oracle Agent Spec 26.3.1](https://oracle.github.io/agent-spec/26.3.1/agentspec/language_spec_26_3_1.html) and the pinned PyAgentSpec SDK for schema validation, loading and serialization. It retains COBRA’s organizational fields and reports external controls. Live runtime behavior remains untested. [Standard Agent Specification 0.2.0](https://standardagentspec.org/0.2.0/specification/agents/) remains another candidate for an explicit construction mapping.

## Maintaining the catalog

Record the source, date reviewed, relevant version, exact scope, terminology differences and proposed COBRA impact. Prefer authoritative specifications and primary project documentation; distinguish literature, standards, protocols, libraries and products. Track proposed changes separately from adopted conventions. For the existing normative mappings see [industry interoperability](../conventions/interoperability.md).
