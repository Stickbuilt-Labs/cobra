# Agent construction

COBRA defines a portable process for constructing an agent from an approved organizational need. It does not prescribe a model, vendor, prompt format, programming language or executable agent specification.

## Construction objects

| Object | Purpose |
| --- | --- |
| Organizational role | Accountable responsibilities and authorized scope; can be held by one or more authorized agents where the role permits it. Each organizational domain has exactly one Primary and one distinct Secondary; other profiles may operate with a Primary alone. |
| Agent archetype | Optional reusable design pattern for a kind of work or responsibility. |
| Agent template | Versioned reusable construction instructions and proposed configuration; derived from an archetype or created for a particular need. |
| Capability package | Versioned bundle or reference collection of complementary skills, tool requirements, resources and routines. |
| Agent manifest | Instance-specific identity, assignments, configuration references, approved scope and lifecycle state. |
| Native mapping | Translation of the manifest into a specific harness's configuration, with unsupported features and limits recorded. |

A manifest is declarative organizational intent. It is not itself an executable configuration or an authorization token. Templates and packages MAY propose capabilities, but MUST NOT authorize access, invoke tools, enable routines or create agents without the appropriate approval.

## Construction process

1. Identify a real organizational or execution need, owner, scope and intended outcome. Prefer assigning an existing suitable agent over unnecessary provisioning.
2. Select or adapt an [archetype](../archetypes/README.md), if useful. Compose a [template](../resources/templates/agent-template.md) and select only relevant [capability packages](../capabilities/README.md).
3. Draft an [agent manifest](../resources/templates/agent-manifest.json) with a stable identity, assigned role(s), authorized domain or bounded execution assignment, intended persistence, governance references, requested capabilities and escalation path.
4. Separate proposed capabilities from actual granted permissions. Review the manifest against the active charter, inherited governance, accountable human's authority and actual platform controls. Obtain approval for new identities, access, persistent configuration, spend and routines as applicable.
5. Map approved construction choices to the supported native harness. Preserve existing restrictions, use least privilege and declare any unsupported controls. Reference secrets through approved credential mechanisms; never place them in manifests, templates or prompts.
6. Verify applicable [agent acceptance criteria](../resources/templates/agent-acceptance.md) and store evidence in the authorized record. Activate only the approved, verified scope. If an essential control cannot be verified, leave that capability disabled or use an explicitly approved human gate consistent with governance.

## Minimum agent definition

Every persistent agent MUST have a stable identity, an accountable authority or delegated coordinator, role or responsibility, authorized scope and escalation path. A bounded temporary execution worker MUST have an attributable execution identity, verified assignment, scope and completion evidence; it need not receive a permanent manifest or role. A single agent may hold multiple authorized roles across domains when scope, access and capacity are preserved; it MUST NOT occupy both leadership roles in the same organizational domain. Verify [dialogue acceptance](../resources/templates/dialogue-acceptance.md) for an organizational pair.

A domain is not an agent. A role is not a persona or model. An archetype is not a required organizational position. An agent's display name or model may change without changing its stable identity. Agent instructions and tools must remain subject to effective governance.

## Configuration categories

Document only what is relevant and supported:

- Identity, description and responsibilities; role and domain assignment.
- Authoritative governance references and revisions; native instruction entry points and precedence mapping.
- Model selection or routing preference, if needed; budget, execution limits and fallback behavior.
- Capability packages, individual skills, resource pointers, connector/tool requirements and actual authorized scopes.
- Persistence, memory/context policy, scheduling, review and escalation; provenance and limitations.
- Approval and verification evidence; lifecycle state and configuration revision.

Prefer references to authoritative documents over duplicated charter text or wholesale context injection. Portable templates SHOULD be free of personal data, private endpoints and credentials. Use existing standards such as Agent Skills and supported native agent definitions where useful. An organizational manifest MAY map to a portable runtime specification, but COBRA does not replace it.

## Optional manifest validation

[Validated manifests v1](agent-manifests.md) provides a schema and local checks for the existing template. It distinguishes an incomplete draft from a contradictory lifecycle declaration. The [worked example](../resources/manifest/README.md) preserves the source record alongside an Agent Spec definition and reports controls the receiving harness still needs. Validation does not resolve authority or activate an agent.

## Optional versioned capability packages

Use the [package review convention](capability-packages.md) when a selected executable capability needs provenance, dependency compatibility, native prerequisites and bounded execution checks. The [worked example](../resources/packages/README.md) verifies a reviewed native package before a deterministic assignment. It preserves the existing Agent Skills format and keeps package installation, authority and final acceptance separate.

## Reuse and change

Use a [lifecycle record](agent-lifecycle.md) for approval, activation, changes, suspension and retirement. A template update is a proposal, not a remote change to deployed agents. Re-review changed access and instructions; re-run affected acceptance tests. Preserve canonical work and knowledge records across replacement or retirement.

See [architecture](architecture.md), [governance](governance.md), [context](context.md), [operations](operations.md) and [conformance](conformance.md).
