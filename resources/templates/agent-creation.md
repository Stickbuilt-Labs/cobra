# Agent creation checklist

Use for a new persistent agent or a material change. For a short-lived worker use [execution assignment](execution-assignment.md) and [receipt](execution-receipt.md), with applicable scope and permission checks.

1. Confirm the need, accountable human or delegated coordinator, domain and intended role. Check whether an existing agent can satisfy the need.
2. Choose an optional [archetype](../../archetypes/README.md) and relevant [capability packages](../../capabilities/README.md). Customize a versioned [template](agent-template.md).
3. Draft the [manifest](agent-manifest.json); distinguish requested from approved capabilities, references from secrets and roles from identities.
4. Resolve applicable charter and policies. Obtain explicit approvals where needed, including native access, scheduling and cost. Do not enable optional tools simply because a package lists them.
For an organizational domain, assign distinct Primary and Secondary instances and validate their independent scheduling and dialogue capability. Do not treat a persona or blocking session as a second agent.

5. Map the approved configuration to the chosen [harness](../../implementations/README.md). Document native limits; test with non-sensitive fixtures.
6. Complete the [agent acceptance receipt](agent-acceptance.md). Activate the verified scope with the appropriate approval, record the configuration revision and register the agent in the authorized workspace inventory.
7. Review material changes and retirement under the [lifecycle convention](../../conventions/agent-lifecycle.md).

Use read-only discovery when migrating existing agents. Do not overwrite approved prompts or erase identity, records or stronger restrictions. Do not create a second domain or root just to instantiate a worker.

For the optional [validated v1 format](../../conventions/agent-manifests.md), run the manifest checks and compare material changes before preparing the native mapping. Keep the source record, reference base and unresolved destination controls with any exported definition.
