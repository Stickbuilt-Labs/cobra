# Canonical terminology

These definitions are conventions of COBRA, not a claim that every vendor uses identical terminology.

| Term | Meaning |
| --- | --- |
| Model | The underlying AI inference system used for reasoning, generation or other predictions. |
| Harness | The software environment enabling agent capabilities: context assembly, execution loops, tools, state, orchestration and controls. |
| Workspace | A configured instance of a harness for an operating environment. Not necessarily a filesystem directory or vendor workspace object. |
| Adoption path | How much of COBRA the user chooses to apply. [Individual practices, workspace adoption and organizational adoption](implementations/profiles.md#choose-an-adoption-path) have different scopes. |
| Implementation profile | The role being assessed for formal checks. Organizational, execution and personal profiles retain their own acceptance criteria. |
| Workspace audit | A read-only review of selected practices against available evidence. It grants no authority or conformance status. |
| Agentic system | One or more workspaces, agents, humans and services cooperating to accomplish work. |
| Agent | A configured actor using a model, instructions and available capabilities to perform work. Its identity is distinct from its model, session and credentials. |
| Bot | A colloquial term for an agent or its automated interface. Use agent in normative text; preserve vendor-native names. |
| Agent role | A responsibility and scope assigned to an agent; multiple roles may be held by one agent where authorized. |
| Agent archetype | A reusable design pattern for a category of agent, independent of any individual instance or grant of authority. |
| Agent template | A reusable, versioned construction configuration derived from an archetype or specific requirements. |
| Agent manifest | The declared identity, role assignments, domain, requested capabilities, approved scope, references and configuration revision of a specific agent. The optional [validated v1 format](conventions/agent-manifests.md) checks its structure and supports an explicit runtime mapping. |
| Discovery projection | A reviewed description of an agent's public capabilities in an existing discovery format. It excludes private organizational records and grants no authority. See [agent discovery](conventions/agent-discovery.md). |
| Capability package | A versioned collection of complementary skills, tools, resources and routines; installation does not confer authority. |
| Agent lifecycle | Proposal, construction, verification, activation, maintenance, suspension and retirement of an agent. |
| Domain | A recursive organizational object: a defined organizational and governance unit that can contain other domains. It can represent a person, company, project, team or event. |
| Root domain | The highest-level domain in a workspace, with no parent and no permissible parent relationship within that workspace. |
| Parent / child domain | Relative relationships between domains. A non-root domain has one immediate parent; any domain may have children. |
| Ancestor / descendant | Transitive parent / child relationships. |
| Domain Primary | The designated accountable agent for domain direction, delegation, availability, oversight and acceptance within delegated authority. Formerly Domain Lead. |
| Domain Secondary | Distinct independently schedulable delivery coordinator in an organizational domain; performs or delegates work, follows through and returns evidence. |
| Root Domain Primary / Secondary | The corresponding Primary and Secondary roles at the root domain. |
| Dialogue | Durable bidirectional coordination relationship advancing and reviewing authorized work, with participants, state, next action and reactivation trigger. |
| Direct report | An accountable work relationship with an authorized coordinating participant; not necessarily a domain parent-child relationship. |
| Workspace Manager | The role responsible for operational health and administration of the workspace, agents, infrastructure, configuration and efficiency, within delegated authority. |
| Knowledge Manager | The role responsible for the quality, organization, accessibility and maintenance of durable knowledge and context resources. Can be assigned at workspace or domain scope. |
| Charter | A domain's single authoritative, foundational governing document: identity, mandate, authority, boundaries and durable constraints. |
| Policies | Optional, adaptable governing rules of a domain; binding when applicable unless explicitly designated overridable defaults. |
| Governance | Authoritative constraints, decisions and permissions controlling behavior. |
| Local / inherited governance | Rules originating in the active domain / applicable rules originating from its ancestors. |
| Effective governance | The resolved, applicable governance for a domain and execution scope, with provenance. |
| Governance resolver | The mechanism that determines effective governance and rejects invalid or ambiguous configurations. |
| Structured governance | An optional [machine-readable representation](conventions/structured-governance.md) of approved charter and policy clauses, linked to their source revisions. |
| Obligation | A duty owed by a responsible party under a rule. Each triggering occurrence creates a distinct record with a checkpoint, evidence requirements and status. |
| Conformance fixture | A controlled test input with an expected outcome linked to a convention or acceptance criterion. |
| Observation | An actual result recorded for a particular test scope and revision, with a reference to the supporting evidence. |
| Enforcement | A control that applies a decision where an action or state change would take effect. |
| Resource / domain resource | On-demand information or reusable procedural material available to a domain. An MCP Resource is a narrower protocol-specific term. |
| Operational state | Current work, ownership, approvals, open duties, continuation triggers and references needed to decide the next action. |
| Durable knowledge | Decisions, specifications, research and outputs retained independently of the current worker or session. |
| Working storage | Disposable scratch files, rebuildable caches and local copies used during execution. |
| Durable checkpoint | A saved, verifiable record of progress from which another authorized participant can safely resume. |
| Workspace recoverability | The ability to continue authorized work after loss of the originating execution environment. |
| Progressive disclosure | Retrieving relevant context in stages while keeping binding governance in force. |
| Knowledge base | An organized collection of durable information. Every domain designates at least one. Multiple domains can share a collection with scoped access. See [knowledge bases](conventions/context.md#external-knowledge-bases). |
| Skill | A reusable package of instructions and optional supporting files for a particular capability or workflow; use Agent Skills format when portable. |
| Playbook | A documented procedure or decision guide for an operational scenario; may be a standalone resource or packaged in a skill. |
| Workflow | A coordinated sequence or graph of work steps; may be performed by people, agents or deterministic software. |
| Tool | A callable operation exposed to an agent, such as a function or API action. |
| Connector | An integration providing authorized access to an external service, data source or account; may expose tools and resources. |
| Plugin | An installable extension package; depending on the harness it may bundle skills, tools, connectors, hooks or agent definitions. |
| Account / principal | An identity in a service or authorization system, distinct from the agent using it. |
| Session | A particular interaction or execution state; not a domain. |
| Run | A particular execution instance of an agent or workflow, potentially spanning multiple model calls. |
| Context | Information supplied to a model for inference. Persistent context is required across relevant invocations; on-demand context is retrieved as needed. |
| Memory | Retained information across interactions; not inherently authoritative governance or an organizational record. |
| Work | Activity performed toward an intended outcome. |
| Organizational work | Accountable work undertaken for a domain's objectives, commitments, projects or operations. May be assigned to humans or agents. |
| Job | A unit of execution performed by an agent or automated system, whether or not associated with an organizational task. May require multiple runs or be retried. |
| Mission | Enduring purpose or problem a domain or organization exists to address. |
| Vision | Desired future state that fulfilling the mission would help realize. |
| Initiative | Strategic direction or coordinated effort advancing a vision. |
| Program | A higher-order coordinated collection of related projects and activities pursued for shared benefits; may be time-bounded or ongoing. |
| Project | Temporary undertaking with a defined outcome, scope, timeline and resource budget. |
| Operations | Ongoing or indefinitely recurring activities sustaining a domain's functions; may include recurring projects and routines. |
| Goal | An authorized desired outcome with verifiable completion criteria; may stand alone or belong to larger work. |
| Workstream | Related group of work contributing to a larger outcome; not necessarily time-boxed. |
| Sprint | A fixed-length iteration of work; in Scrum, one month or less. |
| Milestone | Significant achievement or checkpoint with verifiable attainment criteria. |
| Definition of Done | Explicit conditions that must be met for work to be considered complete. |
| Deliverable | An identifiable output produced through work. |
| Task | A discrete accountable unit of organizational work with an owner and a verifiable outcome. |
| Step | A discrete planned action or checkpoint within a task; not necessarily an independently tracked task. |
| Action | A discrete execution operation performed by an agent, human or automated system, such as a tool call, command or write; may realize a planned step. |
| Work record | The authoritative record of organizational goals, tasks, ownership, status and outcomes; preferably external to the workspace and harness. |
| Activity log | A chronological record of actions and events; not itself a task tracker unless explicitly structured as the authoritative work record. |
| Handoff | Explicit transfer of responsibility or bounded delegation with scope, constraints and expected outcome. |
| Execution assignment | A bounded delegation linked to a canonical task, its owning domain and a return path. |
| Remote task | An execution record maintained by another service, identified within that service and linked to an assignment. See the optional [A2A mapping](conventions/a2a.md). |
| Execution receipt | Attributed evidence or a blocker returned to the coordinator for review. Goal acceptance is recorded separately. |
| Routine | A recurring or event-triggered workflow. |
| Approval | Authorization by an empowered human for a specific action or explicitly bounded class of actions. |
| Reversible decision | A choice whose effects can be acceptably undone within authorized time, cost and risk limits; also called a two-way door. |
| Hard-to-reverse decision | A choice with meaningful lasting consequences or effects that cannot be acceptably undone; also called a one-way door. |

See [industry mappings](conventions/interoperability.md) for terminology collisions.

## Shared work

A **shared allowance** limits combined consumption of a resource across assignments. A **source-first review** records a finding from original evidence before exposing other reviewers’ conclusions. See [dialogue](conventions/dialogue.md#when-several-workers-share-an-outcome) and [instruction retirement](conventions/governance.md#retiring-instructions).
