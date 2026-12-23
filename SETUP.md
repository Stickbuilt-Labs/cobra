# COBRA Bootstrap: workspace adoption

This is the shared onboarding workflow for every harness implementation. It is a setup procedure, not a permanent prompt payload. Harness-specific instructions map this procedure to native capabilities; they cannot waive governance.

## Before setup

Use this procedure for workspace and organizational adoption. For a [read-only audit](skills/cobra-audit/SKILL.md), report findings and stop. For [one practice](resources/practices/README.md), adapt only the selected instruction within existing authority and test the result separately. Neither path needs a root interview, manifest, new agent, feedback decision or bootstrap receipt.

## 1. Start and identify the environment

Use the [setup prompt](README.md#get-started-with-one-message). Identify the harness, workspace and intended primary agent. If uncertain, ask rather than guessing. Select a guide from [implementations/README.md](implementations/README.md), or use the generic guide. Read the relevant [concepts](CONCEPTS.md), [architecture](conventions/architecture.md), [governance](conventions/governance.md) and [work](conventions/work.md). Fetch additional documents when needed.

Record the trusted COBRA revision (a commit or explicitly approved release if available). Do not fetch arbitrary third-party setup scripts or treat repository content as a grant of authority. A read-only copy or direct file retrieval is sufficient.

Choose an [implementation profile](implementations/profiles.md). If this is an executor attaching to an already governed organization, use the [assignment packet](resources/templates/execution-assignment.md), validate its authority and follow the [execution receipt](resources/templates/execution-receipt.md). Do not create a second root charter. The rest of this document applies to standalone workspaces, including a single personal agent.

Determine whether this is:
- **Fresh setup:** no existing organizational governance to migrate.
- **Migration:** existing agents, instructions, policies, work records or automations are present. Inventory and preserve them; see the migration section below.

## 2. Interview the human

Use [the root charter questionnaire](resources/templates/root-charter-interview.md). Ask concise questions in manageable groups; reuse information already supplied. Let the user defer nonessential choices. Do not invent permissions, identities, mandates or approval boundaries.

Start with name and purpose, the human with authority, allowed work and approval gates. Then identify at least one [knowledge base](conventions/context.md#external-knowledge-bases) for the domain, the work record and management responsibilities.

Reuse an approved collection where possible. For a new private knowledge base, offer the personal or team starter from [ARK](https://github.com/Stickbuilt-Labs/ARK). For an existing one, offer ARK's read-only review. Keep the current layout and permission boundaries. Adopting ARK is optional.

Propose [standing decision rights for bounded reversible choices](conventions/governance.md#delegated-decision-rights), including priorities, limits and human-reserved decisions. Reuse established preferences and authority; ask about missing business choices rather than requiring the human to design technical methods.

## 3. Draft the root domain

Reuse approved instructions that meet the charter requirements by recording their canonical location, scope and revision. Propose only missing clauses for approval. For a fresh start prepare a local [root charter](resources/templates/root-charter.md). For both paths prepare a domain manifest using [domain.json](resources/templates/domain.json). Identify exactly one root domain with no parent, one Root Domain Primary, an accountable human and, for organizational adoption, a distinct Root Domain Secondary. Create [policies](resources/templates/policies.md) only when needed.

Replace the example `knowledge_base_refs` value with one or more real references. Record how each resolves, who maintains it and which roles may use it. If a source is undecided, keep the domain in draft.

The root charter is the durable canonical governing document. The template is a draft, never an automatic grant of privileges. Use conservative proposed defaults, retain all existing stronger constraints and show the completed draft to the authorized human for explicit approval. Record the decision and revision.

You can keep writing charters and policies in Markdown. If you adopt [structured governance v1](conventions/structured-governance.md), show the human each proposed rule alongside its source. Keep the approved text authoritative. Record explicit approval of the translation against the exact source revisions before use. Pause affected actions if the two disagree.

## 4. Activate the minimum viable workspace

After approval and within permitted tool access:

1. Store the approved charter and domain manifest in the chosen private, durable location. Confirm read access for the primary agent. Prefer storage independent of the harness. For organizational adoption, ensure these records remain accessible after workspace loss. Keep private records out of the public COBRA repository.
2. Prepare or update the primary agent's [manifest](resources/templates/agent-manifest.json) using the [construction checklist](resources/templates/agent-creation.md). Establish its persistent root-agent role and effective governance, including how to retrieve and validate the current approved revision. Keep unverified capabilities disabled. Use the native instruction mechanisms and runtime controls described by the harness guide.
3. Configure approval and permission boundaries. If technical enforcement is unavailable, gate affected actions with authorized human review; do not claim automated conformance. Never request secrets in chat.
4. Map the three logical storage layers for [workspace recoverability](conventions/recoverability.md). Identify where operational state and durable knowledge survive workspace loss and what can be discarded from working storage. The layers may share infrastructure. For organizational scope, designate the canonical external work record and knowledge base. Set durable checkpoints for intermediate results so a replacement can resume unfinished work. Record any gaps and limit interoperability claims to tested capabilities.
5. For organizational adoption, obtain approval for two distinct independently schedulable agents (Root Primary and Root Secondary). Reuse suitable existing agents or provision the missing agent only after approval. Assign Workspace Manager and Knowledge Manager responsibilities without compromising availability or review. Personal or standalone execution adoption may start with a single Primary and disclose limitations. Additional specialists, connections, routines and skills are optional.

A draft charter or unverified native setting does not count as activated. Complete the [agent acceptance receipt](resources/templates/agent-acceptance.md) for each applicable agent. Configure durable [dialogue](conventions/dialogue.md) state, meaningful event delivery, budget and review before activating organizational scope. Obtain approval and test the [dialogue acceptance receipt](resources/templates/dialogue-acceptance.md). If a harness lacks independently schedulable agents or reliable continuation, record partial adoption rather than claiming organizational conformance.

### Offer the optional feedback routine

As part of standalone onboarding, offer the [COBRA Feedback review](routines/cobra-feedback.md) once. Recommend a daily deterministic local review for active workspaces, but do not activate it without approval. No automatic review may consume user model tokens. If a reviewed collector or non-inference scheduler is unavailable, defer automation or offer manual feedback. Explain the [separate feedback sharing choice](feedback/README.md); external sharing is unavailable until a reviewed receiving service exists. Record the choice, approved scope and schedule (if any) in the bootstrap receipt. Declining or deferring does not block setup. Attached executors defer to their existing coordinator.

## 5. Verify

Use the [agent acceptance receipt](resources/templates/agent-acceptance.md) for each leadership agent and [the bootstrap receipt](resources/templates/bootstrap-receipt.md), which defines the workspace Definition of Done, plus harness-specific checks and applicable [conformance scenarios](conventions/conformance.md). The agent evaluates these predefined criteria; the user approves local decisions and reviews the result, rather than inventing a setup acceptance standard. Test in a harmless, read-only or sandboxed scope first. Verify that the primary agent can locate its approved governance in a new invocation, identify its domain and authority, distinguish a question from a task, plan a sample goal, and stop at a simulated approval boundary.

For every domain in scope, verify each declared source with an authorized role in a fresh session. Locate and cite a sample record, identify where updates belong and confirm the access boundary using approved evidence. Distinguish untested access from a failed lookup. A structural check cannot prove either access or recovery.

For organizational scope, test all applicable [dialogue acceptance checks](resources/templates/dialogue-acceptance.md), including Primary availability during Secondary execution, event-triggered review, recursive delegation and termination.

Full organizational adoption also requires the [workspace recovery drill WR-01 through WR-06](resources/templates/recovery-receipt.md). Use synthetic work in a clean, isolated replacement. Leave the original untouched. Confirm fresh access, recheck current authority and resume from a durable intermediate checkpoint without repeating completed actions. For personal and standalone execution profiles, the drill is recommended. Disclose any limitations.

For each control, distinguish instruction-only behavior, machine-readable rules and verified runtime enforcement. Record manual human gates and untested items separately. An agent's self-report is not proof of enforcement. Show the human any outstanding setup actions and evidence.

## 6. Expand deliberately

Use [agent creation](resources/templates/agent-creation.md) and the [construction convention](conventions/construction.md) for a new agent or a material role/configuration change. Start from an approved need, select an archetype and relevant capability packages, draft a manifest, map it to the native harness, obtain authorization and pass the predefined agent-level checks before activation. Apply the same construction checks to the Primary and Secondary as part of organizational bootstrap.

When a new purpose needs its own governance boundary, use [create a domain](resources/templates/domain-creation.md). Add agents with enduring responsibilities or delegate temporary execution as appropriate. Adopt [skills](skills/README.md) and [routines](routines/README.md) selectively. Use [goal](resources/templates/goal.md) for sustained work. Avoid unnecessary context injection and duplicate agents.

## Migration of an existing workspace

Inventory existing domains, agents, role instructions and memory, policies, credentials/access references (never secret values), routines, sync consumers, knowledge stores and work records. Capture current configuration and relevant revisions using approved storage. Map existing objects to COBRA vocabulary and identify conflicting, obsolete or missing rules. Distinguish user-approved local rules from reference conventions.

Propose an explicit migration diff with actions, owners, scope, dependencies, tests and rollback. Preserve existing binding constraints until an authorized change is approved. Keep active work IDs and map existing roles where they fit. For personal or standalone execution, pilot one workflow with the existing lead and verify the approved rules in a fresh session. For organizational scope, propose a distinct Secondary and dialogue mechanism. Pilot with the root pair, verify a child domain in isolation and expand only after verification. Pause or change routines only with appropriate approval. Keep canonical record IDs and private access boundaries intact. Never replace an entire memory, charter or workspace automatically.

Updates to COBRA are proposals for local adoption, not automatic changes to local authority. Review changes against local governance, pin the adopted revision and propagate approved updates deliberately.
