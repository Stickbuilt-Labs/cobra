# From CORA to COBRA

COBRA (Conventions for Organizing, Building and Running Agents) expands the original CORA conventions with agent construction and lifecycle guidance. The organizational, governance, execution, feedback and interoperability semantics remain intact. NEWT (Naturally Evolving Work Theory) is the complementary general work framework formerly called Kimble Work Theory (KWT).

## Dual leadership and dialogue migration

This revision changes the former single-lead organizational profile. Preserve domain IDs, charters, permissions, canonical task and goal records and existing approved agents. Map the former Domain Lead to Domain Primary. For each organizational domain, propose a distinct independently schedulable Secondary, scope its responsibilities and obtain approval before provisioning or activating it. Do not automatically grant access or create duplicates.

Introduce durable dialogue records for active substantive work, preserving original goals and task IDs. Establish event delivery, a named next action, a finite budget, review and closure. Pilot at root, then one child domain, then expand after [dialogue acceptance](resources/templates/dialogue-acceptance.md). Reconcile pending jobs to avoid replaying side effects. Keep old approved configuration and rollback references.

If dual scheduling or reliable continuation is unsupported, retain the current safe operating scope and report partial organizational adoption, or explicitly select a personal/standalone execution profile. No automatic model-spending loop is authorized. Existing feedback consent and zero-token collection requirements remain unchanged.

## Workspace recoverability

For full organizational adoption, inventory operational state, durable knowledge and working storage against the [recoverability convention](conventions/recoverability.md). Identify active work that depends on a single chat, agent or local file. With approval, preserve necessary intermediate results and evidence in durable checkpoints linked to the original work IDs. Keep secrets and disposable files out of those records.

Run the [workspace recovery drill](resources/templates/recovery-receipt.md) in isolation before claiming full adoption. Keep the original and rollback path intact. At any authorized cutover or rollback, confirm a single active owner for each action. Revalidate access and approvals before enabling workers or schedules. Reconcile pending actions and pause any whose outcomes remain uncertain. Report partial adoption until all required checks pass.

## Optional structured governance

Existing Markdown charters and policies remain authoritative. To adopt [structured governance v1](conventions/structured-governance.md), pilot a bounded action in one domain with its inherited rules. Compare the translation against the approved sources, including any clauses that still need human review. Use the [synthetic examples](resources/governance/README.md) to check expected decisions before activation. Obtain explicit approval for the translation and record the source revisions and test evidence.

On changes or rollback, invalidate affected decisions and recheck current authority before resuming work. Preserve pending obligations and their evidence. If rules diverge, stop the affected action until an authorized reviewer resolves the difference. Never restore expired grants or replay completed actions.

## Optional A2A handoffs

Existing handoffs can continue unchanged. To pilot the [A2A mapping](conventions/a2a.md), select one approved pair and a synthetic assignment. Record existing identifiers, return paths, read and write permissions, output locations and recovery owners. Agree on peer identity, binding version, data projection and status handling. Run the [handoff checks](conventions/conformance.md#optional-a2a-handoffs) before enabling a live path.

For cutover or rollback, stop new dispatches on the outgoing route. Reconcile outstanding attempts by their original IDs before changing ownership. Keep receipts and unresolved effects. Never send the same assignment through both routes to see which finishes first.

## Optional validated agent manifests

The original manifest template used schema version 1 as an illustrative shape. The optional [validated v1 format](conventions/agent-manifests.md) now defines explicit fields and lifecycle checks. Compare an existing record with the schema before claiming that format. Preserve its identity, authority, work references, native settings and any local fields pending a reviewed migration. Explicit nulls can represent inapplicable or pending optional selections.

Use the [comparison command](resources/manifest/README.md) and existing governance to decide which changes need review. A valid shape alone cannot verify approvals or acceptance. Keep the original configuration and rollback path while testing a runtime export. Retain the source record, reference base and unresolved controls with the generated definition. Adoption introduces no automatic runtime activation.

## Optional agent capability discovery

The [discovery projection](conventions/agent-discovery.md) is optional. Preserve existing manifests, private identifiers, permissions and discovery routes. Start with one synthetic agent and select public descriptions separately from the organizational record. Map advertised skills to approved capabilities; leave requested packages out of the public projection.

Pin the external schema and taxonomy, review the exact outgoing fields and record the intended audience and validity period. Local preparation can leave publication unrequested. For release, obtain a separate decision covering the exact output and destination. Run the [offline example](resources/discovery/README.md) and [discovery checks](conventions/conformance.md#optional-agent-capability-discovery) before preparing a live publication path. Local generation does not publish a card, register an agent or activate a service.

For an authorized rollout, verify the destination's actual disclosure controls and record the published revision. Recheck current authority before changes or rollback. An earlier record or approval cannot restore revoked capability scope. Withdraw or replace stale advertisements through the approved route and account for cached copies; retain private review evidence separately.

## Optional versioned capability packages

The [package review convention](conventions/capability-packages.md) is optional. Keep existing Agent Skills directories, approved installation routes, manifests and access boundaries. Use native metadata and lockfiles for executable packages; do not convert skills into another format or install the example into an active agent automatically.

Record the selected source, exact dependency graph, supported runtime, prerequisites, permitted effects and execution bounds. Prepare a verified snapshot and check current authority before loading package code. Run the [synthetic example](resources/packages/README.md) and [package scenarios](conventions/conformance.md#optional-versioned-capability-packages) in an isolated test scope. Record schema compatibility, observed execution and actual enforcement separately.

For an authorized rollout or rollback, stop new work on the outgoing package and reconcile unfinished effects before changing ownership. Recheck the replacement's source, dependencies, grants and limits. Retain prior evidence and canonical work IDs; no package version restores revoked authority or accepts the organizational goal.

## Existing installations

### Reversible decision ownership

Review [decision ownership and reversibility](conventions/operations.md#decision-ownership-and-reversibility) against the current charter, handoffs, standing instructions and approval controls. Where existing authority already covers bounded reversible choices, make that decision ownership explicit. Where a local rule requires approval for every configuration change or implementation choice, propose a scoped amendment for the accountable human; do not silently weaken it. The revised root charter is a proposal for new or deliberately amended governance.

Record the adopted scope, limits, reserved decisions and revision. Preserve required final acceptance. Propagate approved wording to the Primary, Secondary and workers, then run the [decision ownership scenarios](conventions/conformance.md#decision-ownership-and-reversibility) with synthetic work. Report live behavior separately from documentation changes; an upstream edit does not configure a workspace.

### General migration steps

1. Review the adopted revision and proposed upstream changes. Preserve all local charter, policy, permissions, work records and consent decisions.
2. Update the reference checkout or selected skill after approval. The current skill name is `cobra-bootstrap`; `cora-bootstrap` remains a legacy compatibility entry point. Do not install both as active entry points.
3. Map existing agents to the construction convention, record instance manifests and verify material changes. Do not provision replacement agents just to adopt the new terminology.
4. Review affected scheduled routines and references. The current feedback routine is [COBRA Feedback](routines/cobra-feedback.md); the old path points to it. No new scheduler, collection or sharing is authorized by the rename.
5. Update any external references when repository names change, review all native integrations, and record the approved revision and acceptance evidence.

Both repositories have been renamed in place, preserving history. Use https://github.com/Stickbuilt-Labs/cobra and https://github.com/todobino/newt for new references, clones and installations. Avoid reusing former repository names because doing so may break redirects.

The name change does not issue verification credentials or establish a live feedback service. See [verification roadmap](verification/README.md).
