# Architecture

## Workspace and domain graph

A conforming workspace MUST identify exactly one root domain. The root has no parent. All other domains MUST have exactly one parent in that workspace and a path to its root. Cycles, multiple parents and orphan domains are invalid. A domain is a recursive organizational object: the same entity at every depth, with no distinct subdomain type.

Every domain MUST have a stable identifier, a name, one designated Domain Primary, one authoritative charter, at least one [knowledge base](context.md#external-knowledge-bases) and a recorded parent relationship (null only for the root). Under the organizational profile each domain MUST also have exactly one designated Domain Secondary, a different agent with independently schedulable execution capacity, and a working [dialogue](dialogue.md) mechanism. Personal and standalone execution profiles may operate with a Primary alone; they MUST disclose the limitation and MUST NOT claim organizational conformance. Policies and other optional resources MAY be absent. Identity is independent of storage placement or display name.

A project, company, team or event MAY be represented as a domain when independent governance or accountability is useful; not every project or task needs a domain.

## Three storage layers

Every organizational domain MUST distinguish three storage responsibilities. They can share a service or live in different systems. Designate one authoritative location for each fact.

| Layer | Question it answers | Typical contents |
| --- | --- | --- |
| Operational state | What happens next? | Canonical tasks, owners, dialogue state, approvals, open obligations, checkpoints and evidence references |
| Durable knowledge | What have we learned or produced? | Specifications, decisions, research, versioned outputs and reusable procedures |
| Working storage | What can the current worker rebuild? | Temporary drafts, local checkouts, intermediate calculations and caches |

Operational state and required knowledge MUST survive loss of the execution environment. Working storage is disposable. A local checkout may be convenient for editing, but its unshared changes are unavailable to a replacement. Keep live status in the [work record](work.md#authoritative-work-record) and link the specific knowledge revision used. An index or copy must never compete with the authoritative record.

A small workspace can use one independently recoverable store with separate records for state and knowledge. [Workspace recoverability](recoverability.md) defines when to save progress and how to prove recovery. [Context management](context.md#progressive-disclosure) governs how much of each record enters a model call.

## Domain leadership and dialogue

| Role | Responsibility |
| --- | --- |
| Domain Primary | Primary human interface; accountable for authorized outcomes, priorities, decisions, delegation, availability, oversight and acceptance within delegated authority. |
| Domain Secondary | Delivery coordination, planning, execution or onward delegation, progress tracking, evidence gathering, procedural checks, blocker escalation and follow-through. |
| Specialist | Bounded or enduring work responsibilities as authorized; optional. |

The Primary MUST prioritize delegation for substantive organizational work rather than doing all execution inline. It initiates dialogue with the Secondary or directly with an appropriate authorized specialist and retains accountability; the Secondary keeps delivery moving and returns evidence for review. Both roles MUST respect the domain's approved governance. Neither can silently grant the other new authority or assume human approval. The accountable human remains the authority for authorization and required acceptance.

The root uses the same architecture as every other domain: Root Domain Primary and Root Domain Secondary are the corresponding roles at the root. The two agent instances may share a model, but must not share a blocking execution slot that prevents independent scheduling. A single agent acting as two personas is not an organizational pair. Additional agents are optional. See [dialogue](dialogue.md) for persistent state, recursive direct-report relationships, event-driven reactivation, budgets and verification.

## Agents and accountability

An agent MUST have a stable identity, a role or assigned responsibility, an authorized execution scope and a defined escalation path. Build or materially modify agents using [construction](construction.md) and [agent lifecycle](agent-lifecycle.md). Roles are distinct from archetypes, models and concrete instances. One agent MAY hold authorized roles in multiple domains if scope, access and independent capacity are preserved; the Primary and Secondary of any one organizational domain MUST be distinct. Do not allow shared agents to become bottlenecks; verify availability for each assigned domain.

## Recommended workspace responsibilities

Workspaces SHOULD assign Workspace Manager and Knowledge Manager responsibilities. These functions may be held by the Primary, Secondary or separate agents where appropriate, without compromising independent coordination or review.

| Role | Scope and responsibility |
| --- | --- |
| Workspace Manager | Agent inventory, infrastructure, permissions drift, routine health, efficiency, incident escalation and operational improvement. |
| Knowledge Manager | Durable knowledge, canonical sources, indexing, provenance, documentation quality, discovery and context hygiene. |

These responsibilities do not imply unrestricted data or governance access. A small organizational domain needs two independently schedulable agents, not a mandatory roster of specialists. A personal domain may combine roles in one Primary; it cannot claim independent agent review where absent.

## Boundaries

A domain is a governance boundary, not automatically a sandbox, filesystem boundary or security principal. The harness or external control layer MUST enforce corresponding access restrictions. A parent Primary does not automatically have child credentials. An agent acting in multiple domains MUST resolve active domain and applicable governance for each action. Child creation, reparenting, retirement and Primary/Secondary changes require authorization, impact review and re-resolution. Workspaces can collaborate without sharing a root or copying private context; see [collaboration](collaboration.md).

The former Domain Lead role maps to Domain Primary for migration; see [migration](../MIGRATION.md).

## Shared changes

For work that modifies shared artifacts, apply [change integrity](change-integrity.md) to record lineage, review impact, verify integration and recover safely.
