<p align="center"><img src="assets/cobra-mark.svg" width="96" alt="COBRA mark"></p>

# COBRA

**Conventions for Organizing, Building and Running Agents**

COBRA is an open collection of practices for agents working across tools. Use it to improve one workflow, set up a workspace or coordinate a team. Keep the models, instructions and task tracker that already work for you.

## Get started

### Review an existing workspace

Paste this into your agent. No installation or migration is required.

> Review one workflow in my workspace using https://github.com/Stickbuilt-Labs/cobra/blob/main/skills/cobra-audit/SKILL.md. Use only authorized read access. Show what already works, where the evidence is incomplete and the smallest useful improvement, if any. Include a safe way to test it. Report here without running anything or changing files, permissions, agents or board records.

The [read-only audit](skills/cobra-audit/SKILL.md) works with supplied materials too. If your agent cannot reach GitHub, provide that file directly. See a [sample report](skills/cobra-audit/references/example.md) about an interrupted upload and an offline board.

### Choose how much to adopt

| Your goal | Where to start | What you need |
| --- | --- | --- |
| Improve one workflow | [Individual practices](resources/practices/README.md) | Choose one instruction, adapt it to your existing tools and check it locally. |
| Set up a personal or small workspace | [Workspace adoption](implementations/profiles.md#choose-an-adoption-path) | One lead can use approved rules and a durable work record. Keep existing roles and IDs where they fit. |
| Coordinate persistent teams | [Organizational adoption](SETUP.md) | Each domain has a charter, independently schedulable Primary and Secondary, persistent dialogue and recovery checks. |

For example, if a draft might be sent twice after a crash, go straight to [safe retries](resources/practices/safe-retries.md). If two agents disagree about what “done” means, start with [handoffs](resources/practices/handoffs.md). You can stop after one practice. Keep claims about what you tested [scoped to the evidence](conventions/conformance.md#review-and-selective-adoption).

### Get started with one message

For workspace or organizational setup, paste this into the agent you want to lead the work.

> Help me set up COBRA from https://github.com/Stickbuilt-Labs/cobra. Read SETUP.md and implementations/profiles.md. Identify my harness and the smallest scope that fits my goal. Use the matching guide. Preserve my existing instructions and work IDs. If I'm attaching a worker, verify the assignment instead of creating a new root. Propose changes for approval and verify the result. Do not create agents, enable automations or expand permissions without authorization.

See the [installation options](INSTALL.md) for optional portable skills and a local checkout. Installing a skill alone grants no authority and leaves feedback off by default.

### Harness guides

Start with [Claude Code](implementations/harnesses/claude-code/README.md), [Codex](implementations/harnesses/codex/README.md) or the [full directory](implementations/README.md). The guides describe proposed mappings. [Live validation](implementations/roadmap.md) is pending.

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
| [Agent capability discovery](conventions/agent-discovery.md) | Optional public descriptors with reviewed A2A and OASF [projections](resources/discovery/README.md) |
| [Agent lifecycle](conventions/agent-lifecycle.md) | Activation, change, suspension and retirement |
| [Context and resources](conventions/context.md) | Progressive disclosure, scoped retrieval and token efficiency |
| [Workspace recoverability](conventions/recoverability.md) | Durable checkpoints, safe resumption and a [recovery drill](resources/recovery/README.md) |
| [Work management](conventions/work.md) | Goals, tasks, steps and execution |
| [Operations](conventions/operations.md) | Reversible decision ownership, approvals, verification, logging and routines |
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

The following model applies when setting up a governed workspace. You can use individual practices without creating this structure.

A workspace contains one root domain. A domain is a recursive organizational object: every domain has one designated Primary, one authoritative charter and at least one knowledge base. Organizational domains also have a distinct Secondary and a persistent dialogue mechanism. Domains can contain other domains, agents, policies and resources.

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

Try the [tool execution benchmark](resources/efficiency/README.md) to compare independent read strategies using synthetic records.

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
- [resources/](resources/README.md) includes [standalone practices](resources/practices/README.md), templates and examples.
- [skills/](skills/README.md): optional, domain-agnostic skills.
- [routines/](routines/README.md): recommended recurring workflows.
- [feedback/](feedback/README.md): voluntary zero-token feedback conventions.
- [conformance/](conformance/README.md) contains the optional test catalog, fixtures and local runner.
- [verification/](verification/README.md): proposed evidence-based verification program.
- [references/](references/README.md): external standards, prior art and comparative research.


### How COBRA fits together

```mermaid
flowchart TD
    A["Read-only audit"] --> F["Findings"]
    F -. "Optional" .-> P["Selected practices"]
    B["Workspace bootstrap"] --> H["Harness implementation"]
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
