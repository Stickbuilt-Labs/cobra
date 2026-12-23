# Validated agent manifests v1

An agent manifest is the structured record of an individual agent’s identity, responsibilities, configuration and declared authority. It lets another harness inspect the agent’s requirements before preparing an implementation.

COBRA’s optional [v1 schema](../resources/manifest/agent.schema.json) makes the existing [manifest template](../resources/templates/agent-manifest.json) checkable. The [worked example](../resources/manifest/README.md) exports an Analyst definition through Oracle Agent Spec. The [construction](construction.md) and [lifecycle](agent-lifecycle.md) conventions continue to govern approval, verification and activation.

## Scope and validation

The v1 schema covers persistent agents. A bounded worker continues to use its [assignment](../resources/templates/execution-assignment.md) and [receipt](../resources/templates/execution-receipt.md). Implementations can use native records or other formats with an explicit mapping.

The validated form includes every field in the existing template. Use null or an empty array where the schema permits pending or inapplicable information. Archetypes and reusable templates remain optional selections. This makes omissions visible while keeping drafts usable. Custom role names are permitted. Model preferences have harness-defined keys whose meaning needs a separate mapping.

| Record | Validation and interpretation |
| --- | --- |
| Identity and workspace | Stable, nonblank identifiers. A display-name change preserves the agent ID. |
| Domains and roles | Explicit domain assignments, governing references and revisions. Reject duplicate domain IDs and conflicting Primary/Secondary assignments for the same agent. Verify the organization’s full roster and scheduling separately. |
| Capabilities | Separate requested packages, approved capabilities and permission references. These lists describe different objects and need no one-to-one correspondence. |
| Configuration | Preserve the native configuration reference, revision, model preferences, budget and routine references. Check actual bindings at the destination. |
| Work and knowledge | Keep the canonical work and knowledge references. Resolve relative references against their original base location and verify access after transfer. |
| Lifecycle and evidence | Check required reference presence for the declared lifecycle state. Confirm current authority and evidence through trusted records before use. |

The [validator](../resources/manifest/validate.py) accepts an incomplete proposed draft and reports pending references. Configured, verified and active records require declared authority, escalation, configuration, approval and governance revisions. Verified and active records also require an acceptance receipt reference. Suspended and retired records can retain incomplete historical information.

Unknown fields, unsupported versions, malformed values and contradictory assignments produce explicit issues. Preserve unrecognized local fields for migration review. A valid record still needs independent checks of its references, scope, permissions and [acceptance evidence](../resources/templates/agent-acceptance.md). The checker does not retrieve references or establish whether their claims are true.

## Export a reviewed configuration

A runtime mapping MUST identify its source manifest, configuration revision, target specification version and supported features. Preserve the source record and its reference base alongside the generated definition. Account for every source field through an explicit mapping or a retained field with a documented external control.

Before enabling exported work, resolve current governance and actual permissions for the target identity. Map only approved capabilities that the destination can enforce. A requested package, exported field or installed tool never supplies that authorization by itself. Unsupported controls must remain visible and affected capabilities stay disabled until their requirements are met.

Keep model instructions scoped to the work. Store organizational references with the manifest and mapping report. Credentials belong in the approved runtime credential mechanism. Sharing an exported bundle requires the same scope review as sharing its constituent records.

## Oracle Agent Spec example

The initial mapping uses the [Agent Spec 26.3.1 definition](https://oracle.github.io/agent-spec/26.3.1/agentspec/language_spec_26_3_1.html) and [official serialization APIs](https://oracle.github.io/agent-spec/26.3.1/api/serialization.html). It constructs one Agent with string inputs and outputs, an Ollama-compatible model configuration and an empty tool list.

| Source | Generated representation |
| --- | --- |
| Stable agent ID and display name | Agent component ID and name |
| Reviewed instructions and input/output fields | System prompt and property definitions |
| Reviewed model binding | Explicit model ID and endpoint |
| Requested packages and granted-scope references | Retained manifest fields. No automatic tool installation. |
| Governance, ownership, budget, dialogue, recovery and acceptance | Retained records and reported requirements for the destination |
| Source revisions and export contents | Digests in the mapping report for detecting changed inputs or output |

The official generated Agent schema checks fields before the official deserializer loads them. Reserializing with the pinned version must preserve the definition. The example also compares saved exports against their reviewed source snapshots so an edited model, endpoint or prompt cannot reuse the old report.

This demonstrates configuration compatibility. Model behavior, runtime access controls, reliable continuation and organizational acceptance require deployment evidence. The Agent Spec flag `human_in_the_loop` allows requests for user input. Its presence provides no evidence of COBRA approval enforcement.

[Standard Agent Specification 0.2.0](https://standardagentspec.org/0.2.0/specification/agents/) offers another construction format with explicit conversation sides and executable components. Its conversation sides require their own mapping to organizational roles. This first example uses Oracle’s format. The optional [discovery projection](agent-discovery.md) prepares reviewed public descriptions separately from this private export bundle. Capability packaging remains a separate [improvement](../references/improvement-candidates.md).

## Changes and adoption

Use the comparison command to identify changed fields. It flags changes beyond the display name and schema locator for review under local governance. A changed agent ID identifies a different agent. Keep approved records and the source configuration intact while reviewing a replacement.

For material changes, re-evaluate affected permission, model, role, instruction, routine and acceptance requirements before activation. Preserve canonical work and knowledge references. Rebuild the export from current reviewed sources and rerun applicable checks. See [migration](../MIGRATION.md#optional-validated-agent-manifests) and [conformance checks](conformance.md#optional-agent-manifest-validation).
