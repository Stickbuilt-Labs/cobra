<p align="center"><img src="assets/cobra-mark.svg" width="96" alt="COBRA mark"></p>

# COBRA

**Conventions for Organizing, Building and Running Agents**

Open, harness-independent conventions for agentic systems.

COBRA is a practical reference for people and agents organizing work and constructing agents across different models, harnesses and tools. It defines a common vocabulary, a governance architecture, agent construction conventions and operating practices without requiring a particular vendor, model, task tracker or software stack.

## Get started

Use the [installation guide](INSTALL.md) to choose prompt-only onboarding, a portable skill or a local reference checkout.

For compatible Agent Skills harnesses, install the bootstrap skill:

```sh
npx skills add Stickbuilt-Labs/cobra --skill cobra-bootstrap
```

Then ask your agent to use the cobra-bootstrap skill. This installs an onboarding reference, not a runtime or permissions. It does not enable COBRA feedback. Review the [installer requirements and limitations](INSTALL.md).

### Get started with one message

Open your primary agent (or the agent you want to lead your workspace) and paste:

> Help me adopt COBRA (https://github.com/Stickbuilt-Labs/cobra). Read README.md and SETUP.md, identify my harness, and follow its implementation in implementations/README.md. Determine whether I am establishing a root domain or attaching an executor to an existing organization, then guide me through the applicable setup. Ask me for missing decisions, propose changes for approval, and verify what was actually configured. Do not create extra agents, enable automations or expand permissions without authorization.

You do not need a GitHub account just to read the public conventions. If the agent cannot access GitHub, provide the relevant files directly. Existing workspaces should use migration mode rather than overwrite their rules.

| Platform | Adoption profile | Guide |
| --- | --- | --- |
| Grok Bot | Organizational | [Start](implementations/harnesses/grokbot/README.md) |
| OpenClaw | Organizational | [Start](implementations/harnesses/openclaw/README.md) |
| Hermes Agent | Organizational | [Start](implementations/harnesses/hermes/README.md) |
| Buzz | Organizational / coordination | [Start](implementations/harnesses/buzz/README.md) |
| DeepSeek Harness | Execution; organizational candidate | [Start](implementations/harnesses/deepseek/README.md) |
| Goose | Execution | [Start](implementations/harnesses/goose/README.md) |
| Claude Code | Execution | [Start](implementations/harnesses/claude-code/README.md) |
| Codex | Execution | [Start](implementations/harnesses/codex/README.md) |
| Google Antigravity | Execution | [Start](implementations/harnesses/antigravity/README.md) |
| ChatGPT Work | Execution | [Start](implementations/harnesses/chatgpt-work/README.md) |
| Personal agents | Lightweight | [Start](implementations/harnesses/personal-agents/README.md) |
| Other harness | Select after discovery | [Start](implementations/harnesses/generic.md) |

These guides are documentation-backed proposals or illustrative mappings, not live-validated support. See [profiles and acceptance criteria](implementations/profiles.md), the [implementation directory](implementations/README.md) and [roadmap](implementations/roadmap.md). An execution worker can attach to an existing COBRA domain without creating its own root.

The agent guides the setup. You approve your charter and any changes to permissions, agents or automations.

### Where does a domain keep its knowledge?

Every root and child domain names **at least one [knowledge base](conventions/context.md#external-knowledge-bases)**. Several domains can use the same collection. A domain can also use multiple sources with distinct purposes.

Already have a wiki, database or repository? Point `knowledge_base_refs` at its approved entry point. For a starter or a read-only review, use [ARK, Architecture for Reusable Knowledge](https://github.com/Stickbuilt-Labs/ARK). ARK offers personal and team layouts. You can use COBRA with any layout.

## Start here

| Reference | Purpose |
| --- | --- |
| [Concepts](CONCEPTS.md) | Canonical vocabulary |
| [Setup](SETUP.md) | Guided bootstrap and migration |
| [Architecture](conventions/architecture.md) | Workspaces, recursive domains and dual leadership |
| [Dialogue](conventions/dialogue.md) | Event-driven coordination, recursive delegation and review |
| [Governance](conventions/governance.md) | Charters, policies, authority and inheritance |
| [Structured governance v1](conventions/structured-governance.md) | Optional machine-readable rules, evidence checks and [worked examples](resources/governance/README.md) |
| [Construction](conventions/construction.md) | Agent manifests, templates, capabilities and initialization |
| [Validated agent manifests](conventions/agent-manifests.md) | Optional schema, change review and a [portable runtime example](resources/manifest/README.md) |
| [Agent lifecycle](conventions/agent-lifecycle.md) | Activation, change, suspension and retirement |
| [Context and resources](conventions/context.md) | Progressive disclosure, scoped retrieval and token efficiency |
| [Workspace recoverability](conventions/recoverability.md) | Durable checkpoints, safe resumption and a [recovery drill](resources/recovery/README.md) |
| [Work management](conventions/work.md) | Goals, tasks, steps and execution |
| [Operations](conventions/operations.md) | Approvals, verification, logging and routines |
| [Collaboration](conventions/collaboration.md) | Independent workspaces and shared work |
| [Interoperability](conventions/interoperability.md) | Existing industry formats and terminology |
| [Cross-harness handoffs with A2A](conventions/a2a.md) | Optional mapping and an [offline exchange](resources/a2a/README.md) that recovers a lost reply without repeating work |
| [External standards and comparisons](references/README.md) | Related specifications, academic prior art and improvement candidates |
| [Conformance](conventions/conformance.md) | Acceptance scenarios and implementation limitations |
| [Conformance kit v1](conformance/README.md) | Run offline examples, check a workspace snapshot and compare harness evidence |

## Three pillars

| Pillar | Scope |
| --- | --- |
| Organizing | Domains, governance, leadership, work and accountability |
| Building | Agent archetypes, templates, manifests, capability packages and initialization |
| Running | Execution, delegation, routines, verification and continuous improvement |

Start with the [agent construction convention](conventions/construction.md), [agent lifecycle](conventions/agent-lifecycle.md), [archetypes](archetypes/README.md) and [capability packages](capabilities/README.md) when creating or modifying agents. COBRA builds on the original CORA conventions; all existing governance and work semantics are retained.

## Core architecture

A workspace contains one root domain. Every domain has one designated Primary, one authoritative charter and at least one knowledge base. Organizational domains also have a distinct Secondary and a persistent dialogue mechanism. Domains can contain other domains, agents, policies and resources.

Resolve applicable governance before execution, retrieve resources as needed and retain durable organizational records independently of the harness. Humans establish authorized goals; Primaries direct and delegate, Secondaries coordinate delivery and specialists execute work. Completed tasks are not proof that the goal has been achieved.


### Recursive domains

A domain can contain other domains, regardless of depth. Each organizational domain has its own charter, Primary and independently schedulable Secondary. Specialists and additional management roles are optional. Personal and standalone execution profiles may have a single Primary. Binding governance is inherited, but access to data and tools is not automatically inherited.

```mermaid
flowchart TD
    W["Workspace"] --> R["Root domain"]
    R --> RC["Charter and policies"]
    R --> RP["Root Primary"]
    R --> RS["Root Secondary"]
    RP <-->|Dialogue| RS
    R --> A["Company domain"]
    R --> B["Personal projects domain"]
    A --> AP["Primary"]
    A --> AS["Secondary"]
    AP <-->|Dialogue| AS
    A --> C["Project domain"]
    C --> CP["Primary"]
    C --> CS["Secondary"]
    CP <-->|Dialogue| CS
    AS --> SP["Optional specialists"]
    B --> BP["Primary"]
    B --> BS["Secondary"]
    BP <-->|Dialogue| BS
```

This example illustrates one possible roster. Each domain declares its own knowledge sources and uses only authorized records. See [architecture](conventions/architecture.md) and [governance](conventions/governance.md).

### Dialogue-driven work

```mermaid
flowchart TD
    H["Human goal"] --> P["Domain Primary"]
    P -->|Delegate| S["Domain Secondary"]
    S -->|Bounded assignment| X["Specialist or execution worker"]
    X -->|Evidence or blocker| S
    S -->|Results for review| P
    P --> D{"Acceptance criteria met?"}
    D -->|No: bounded correction| S
    D -->|Yes| A["Required acceptance and close"]
    S -. "Waiting: no inference" .-> E["Event or checkpoint"]
    E --> S
```

A [dialogue](conventions/dialogue.md) persists independently of chat. Meaningful events reactivate the next participant; review includes evidence and procedural obligations. The Primary remains available while delegated work runs. Idle dialogues do not consume model calls, and budgets and stop conditions prevent uncontrolled loops.

### Recovering work on a new computer

If a worker disappears halfway through a report, its replacement should be able to find the assignment, open the last saved draft and check which actions already happened.

COBRA separates [three storage layers](conventions/architecture.md#three-storage-layers). **Operational state** says what happens next. **Durable knowledge** holds the decisions and outputs. **Working storage** holds files the worker can rebuild. Agents [load only what they need](conventions/context.md#progressive-disclosure) for each step.

Full organizational adoption requires a [recovery drill](resources/templates/recovery-receipt.md) from a clean environment. The [Grok Bot example](implementations/harnesses/grokbot/storage.md) uses PostgreSQL and GitHub. Other stores can meet the same requirements.

### Making governance checkable

Suppose a worker delivers a report but misses a required log entry. With [structured governance](conventions/structured-governance.md), a harness can identify the assignee, block acceptance and request the missing evidence. The reviewer checks again before closing the task.

Keep writing charters and policies in Markdown. An approved translation lets software evaluate specific rules. The harness enforces the decision. Try the [offline examples](resources/governance/README.md) for logging and inherited spending limits.

### Organizational work and agent execution

Organizational work describes intended outcomes and accountable plans. Agent execution describes the jobs, runs and actions that realize them.

```mermaid
flowchart TD
    subgraph Strategy["Organizational work"]
        M["Mission"] --> V["Vision"]
        V --> I["Initiatives"]
        I --> P["Programs"]
        P --> PJ["Projects"]
        PJ --> WS["Workstreams"]
        WS --> T["Tasks"]
        T --> S["Steps"]
        G["Goals"] -. "Outcome" .-> PJ
        G -. "Outcome" .-> T
        G --> D["Definition of Done"]
    end
    subgraph Execution["Agent execution"]
        J["Jobs"] --> U["Runs"]
        U --> A["Actions"]
    end
    T -. "Implemented by" .-> J
    S -. "Realized by" .-> A
    A -. "Evidence for acceptance" .-> D
```

The hierarchy is illustrative: intermediate levels may be omitted, and goals can exist independently or link to work at any level. Sprints organize work by time, milestones mark achievements and operations sustain ongoing work. Not every job is an organizational task; a question may require execution without creating a task. A goal is complete only when its Definition of Done is verified.

See [work management](conventions/work.md) for the full vocabulary and relationships.

### Building an agent

```mermaid
flowchart TD
    N["Organizational need"] --> A["Archetype and template"]
    A --> M["Proposed agent manifest"]
    C["Capability packages"] --> M
    G["Approved domain governance"] --> M
    M --> H["Authorized harness configuration"]
    H --> T["Acceptance tests"]
    T --> V["Approved activation"]
```

An archetype suggests a design; a role assigns responsibility; a manifest identifies an actual agent. None grants authority on its own.

## Test the conventions

A model can ask for renewed approval while a tool still completes a write. The [conformance kit](conformance/README.md) separates configuration checks, model responses, runtime outcomes and human review. Try the [deliberately failing example](conformance/examples/expired-approval.json) to see the distinction.

With the [reference dependency](conformance/requirements.txt) installed, run the offline checks from the repository root.

```sh
python -B conformance/run.py
```

The runner identifies untested harness scenarios separately. No account or live agent is required. The [verification program](verification/README.md) remains a proposal.

## Repository structure

- [conventions/](conventions/architecture.md): normative conventions. MUST means required for conformance; SHOULD means recommended unless a justified exception applies; MAY means optional.
- [implementations/](implementations/README.md): illustrative implementation mappings.
- [archetypes/](archetypes/README.md): reusable agent design patterns.
- [capabilities/](capabilities/README.md): composable recommended packages.
- [resources/](resources/README.md): reusable templates and examples.
- [skills/](skills/README.md): optional, domain-agnostic skills.
- [routines/](routines/README.md): recommended recurring workflows.
- [feedback/](feedback/README.md): voluntary zero-token feedback conventions.
- [conformance/](conformance/README.md) contains the optional test catalog, fixtures and local runner.
- [verification/](verification/README.md): proposed evidence-based verification program.
- [references/](references/README.md): external standards, prior art and comparative research.


### How COBRA fits together

```mermaid
flowchart TD
    B["Bootstrap"] --> H["Harness implementation"]
    C["Concepts + conventions"] --> H
    H --> G["Approved local governance"]
    R["Templates + examples"] --> B
    R --> G
    G --> E["Agent operation"]
    S["Selected skills + routines"] --> E
    E --> V["Conformance checks + setup receipt"]
```

COBRA provides shared conventions and implementation guidance. The user's approved local charter and policies govern actual operation; resources support execution without becoming permanent context.

COBRA is a living reference, not a runtime, formal standards body or certification program. Applying instructions alone does not enforce access controls. Implementers must accurately describe the controls they support.

## Help improve COBRA

During setup, your agent can offer an optional [daily local feedback review](routines/cobra-feedback.md). Participation is voluntary and off by default. External sharing requires separate explicit consent and a reviewed receiving service; no receiver or automatic uploader is currently available. See [COBRA Feedback](feedback/README.md) for the proposed privacy-conscious reporting format.

## Migration from CORA

Existing installations retain their approved governance and records. Review the [migration guide](MIGRATION.md) before adopting the new skill or construction conventions.

## External standards and prior art

COBRA is designed to complement existing agent specifications and protocols rather than duplicate them. Explore the [reference catalog](references/README.md), [comparative review](references/comparison.md) and [improvement tracker](references/improvement-candidates.md), including Moise, Oracle Agent Spec, Standard Agent Specification, OASF and A2A. These are research references, not claims of tested integration.

## Related work

[Architecture for Reusable Knowledge (ARK)](https://github.com/Stickbuilt-Labs/ARK) helps an agent create a private knowledge base or review an existing one for use by a COBRA domain.

[Naturally Evolving Work Theory (NEWT)](https://github.com/todobino/newt) explores the broader organizational and work-management concepts that inform COBRA. COBRA remains usable independently.

Created by Brian Kimble. Contributions and constructive criticism are welcome; see [CONTRIBUTING.md](CONTRIBUTING.md).

Licensed under [CC BY 4.0](LICENSE).
