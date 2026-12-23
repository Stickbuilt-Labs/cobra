# Grok Bot setup and migration

## Fresh workspace

The user selects or creates the primary Bot using Grok Bot's native interface. The primary Bot follows the shared [bootstrap](../../../SETUP.md), reads the [root charter interview](../../../resources/templates/root-charter-interview.md) and proposes a completed [root charter](../../../resources/templates/root-charter.md) and [domain manifest](../../../resources/templates/domain.json).

Designate at least one [knowledge base](../../../conventions/context.md#external-knowledge-bases) in each domain’s `knowledge_base_refs`. Prefer a private durable knowledge store. If the user has no external store yet, propose a private workspace file location with an export/migration plan and disclose the limitation. Do not require GitHub or a paid tracker. Never store local charters in the public COBRA repo. Use references rather than secret values.

Once approved, record the canonical files and the source revision. Prepare the primary Bot's [agent manifest](../../../resources/templates/agent-manifest.json), map supported native settings and complete the [agent acceptance receipt](../../../resources/templates/agent-acceptance.md) before activating its verified scope. Ask the primary Bot to retain a short role instruction and source pointers, not the entire repository. Current personal Bot documentation describes lasting role instructions through chat/memory rather than a separate description field. Use the native mechanism actually available to the user; inspect rather than assume a particular settings screen.

### Set up or review a knowledge base

The following prompts use [ARK](https://github.com/Stickbuilt-Labs/ARK) with the shared COBRA bootstrap. Choose the one that fits. Substitute the private destination and domain before sending.

> Follow SETUP.md at https://github.com/Stickbuilt-Labs/ARK for a new [personal or team] knowledge base at [private destination]. Check for a reusable source first. Show me the plan and proposed knowledge_base_refs for [domain]. Apply only approved changes. Verify what a fresh Bot can retrieve.

> Read COMPATIBILITY.md and COBRA.md at https://github.com/Stickbuilt-Labs/ARK. Review [existing knowledge base] and the approved manifest for [domain] read-only. Trace [question] to its source. Report ARK gaps and domain access separately. Make no changes.

Use only available, authorized tools. If the Bot cannot inspect the manifest or start a fresh session, report the missing evidence. A copied starter alone leaves retrieval and independent recovery unverified.

### Proposed primary Bot standing instruction

Customize only after the root charter is approved:

> You are the Root Domain Primary of [domain ID]. Delegate substantive organizational work first to the Secondary or a suitable specialist through durable dialogue; remain available and review evidence and procedures on meaningful return events. Your approved governance is at [private charter/manifest references and revision]. Before relevant work, identify the active domain, resolve applicable approved governance and preserve its constraints across handoffs and runs. Use COBRA vocabulary: goals are outcomes, tasks are accountable organizational work, steps are planned actions, jobs/runs/actions are execution. Use the canonical work record for organizational tasks and retrieve knowledge and skills when relevant. Do not create tasks for casual questions by default. Own bounded reversible choices within approved goals, priorities and limits: choose, verify and adjust without asking the human to select each method. Resolve specialist uncertainty with evidence and proportionate peer review. Apply COBRA's decision ownership and reversibility convention; honor existing gates and required final acceptance. Stop affected actions when permission or governance is uncertain. Escalate reserved or material hard-to-reverse commitments when current authorization does not cover them, with a recommendation, consequences and the specific human judgment or authority needed. Use current applicable authorization without asking again. Report material choices and limitations in normal updates.

The instruction is not a security boundary. For sensitive actions, configure and verify native approval settings and scoped access with the user. Use Settings and the current official approval guidance; do not weaken or override platform review. If access cannot be restricted between personal Bots, do not claim domain isolation. Keep sensitive workloads in separately enforced environments.

### Secondary Bot and dialogue

Propose a distinct Secondary with its own Bot identity, manifest, scoped permissions and execution capacity. Its standing instruction should coordinate delivery, delegate bounded work, maintain dialogue state and return evidence or blockers to the Primary. Test whether Bot messages actually wake the receiving Bot and whether the Primary remains independently reachable. If native delivery is insufficient, propose an authorized durable queue and non-inference scheduler; do not assume a new Bot solves continuation or create an unbounded prompt loop. Apply [dialogue acceptance](../../../resources/templates/dialogue-acceptance.md). No live Grok Bot mechanism has been verified here.

Include the same [decision ownership default](../../../conventions/operations.md#decision-ownership-and-reversibility) in the Secondary's approved instruction and worker assignments. The Secondary exercises its delegated choices and brings material unresolved decisions to the Primary with evidence and a recommendation; it need not seek approval for every implementation detail.

For organizational adoption, designate or create the required Root Secondary Bot after approval. Assign workspace and knowledge management responsibilities without compromising availability.

### Recovery and optional expansion

Identify where a new Bot could recover assignments, governance and outputs if the current computer disappeared. Establish [checkpoint and retrieval practices](storage.md) and test recovery before claiming full organizational adoption. A host-only store with a future export plan leaves recovery unverified.

If the user approves additional persistent roles, create Bots through the native interface or supported agent creation capability. Give each its authorized role, domain ID, governance pointer, scoped work/knowledge sources and escalation route. Use the [agent creation checklist](../../../resources/templates/agent-creation.md), then confirm its access in a separate invocation and verify applicable acceptance criteria. Assign sidebar labels/sections for navigation if useful, but they are not authorization.

## Existing workspace migration

Send the existing primary Bot this read-only request:

> Audit this workspace against COBRA without modifying anything. Read https://github.com/Stickbuilt-Labs/cobra and its Grok Bot implementation. Inventory current Bots and roles, logical domains, charter/policy sources, standing instructions, routines, work and knowledge records, permissions and sync dependencies. Do not disclose secret values. Map existing objects to COBRA terms. Identify contradictions, missing root governance, isolation gaps and obsolete instructions. Return an evidence-linked migration plan, not changes.

Review the audit with the accountable human. Preserve approved rules, task IDs and current records. Map former leads to Primaries; retain approved management responsibilities and propose a distinct Secondary per organizational domain without unnecessarily renaming or replacing existing Bots. Map existing domain rules to charter/policies. Verify parent relationships and effective governance. Propose changes to old synchronization paths and redundant instructions rather than deleting them automatically.

Pilot approved changes in root first, then one child domain. Verify the role and governance in fresh invocations and review any routine behavior. Expand only after successful tests. Record previous instruction revisions and configuration, rollback steps and responsible owners. Do not erase conversations, reset memory, delete Bots or silently replace live rules.

See [verification](verification.md) for the staged rollout.

## Dialogue and delegation-first coordination

For organizational adoption, follow the [dialogue convention](../../../conventions/dialogue.md) and designate one distinct Primary and Secondary per domain. Verify independent scheduling, durable state, meaningful completion/failure callbacks or an approved deterministic queue/timer and independent review. Do not infer these capabilities from the existence of multiple agents or chat messages. If unavailable, report partial adoption. Apply relevant [dialogue acceptance checks](../../../resources/templates/dialogue-acceptance.md). Do not use idle model polling, unbounded agent conversations or automatic permission expansion. Live behavior remains unverified.
