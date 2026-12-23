# Context and resources

## Context architecture

Separate governance inheritance from information retrieval. Do not inject every ancestor's documents or the complete standards repository into every model call.

For each relevant invocation, the harness MUST supply the applicable effective governance (or an equivalent reliable mechanism that makes it available and enforces it across the run), the active domain and role, and enough task or job context for the model to operate safely. A model call may occur several times within one turn. Governance remains in force across all calls, even when a harness uses caching or stateful sessions. Persistent context is a logical requirement, not a mandate to resend identical tokens when the provider supports a safe alternative.

On-demand context comprises relevant resource content, selected memory, tool outputs and task-specific history. Resource discovery SHOULD use short names, descriptions, permissions and retrieval pointers. Load full content only for relevant work. Limit oversized results, deduplicate, retain provenance and measure actual usage where available. Never remove material constraints simply to reduce tokens.

## Progressive disclosure

Implementations SHOULD retrieve information in layers. These levels describe what a participant needs at a given moment. They are independent of the [three storage layers](architecture.md#three-storage-layers).

| Level | Supply | When |
| --- | --- | --- |
| L0 · Persistent | Active identity, role, domain, effective governance and essential instructions | Available and in force on every relevant invocation |
| L1 · Operational | The assignment, current state, constraints, next action, acceptance criteria and scoped references | Starting or resuming work |
| L2 · Discovery | Authorized metadata such as key, brief summary, path, status and last update | Locating relevant resources |
| L3 · Detailed | A source passage, full record, artifact, skill or supporting history | As required to act or verify |

A known reference can go straight to the relevant detail. Fetch more when the evidence is incomplete. Never defer a binding rule or omit a required dependency for the sake of a smaller prompt.

- Filter by authorized domain, assignment and purpose before returning data to the model. Request only the necessary fields, limit result size and paginate with stable ordering.
- Filter indexes before reading files. Keep discovery metadata within the same access boundaries as the sources. Check authoritative records for freshness and rebuild stale indexes.
- Prefer a targeted section when sufficient. Use deterministic lookups, calculations and deduplication for mechanical work. Avoid whole queue dumps and repeated transcript transfers.
- Use [compact handoffs](work.md#handoff-size-and-completeness) with links to the authoritative assignment. Reuse verified references between steps while rechecking live permissions and revisions.

## Tool execution efficiency

A tool call, a model invocation and a completed task are different units. A single invocation can request several reads. Grouping those reads can reduce waiting without changing the number of model invocations.

- **Order by dependency.** Implementations SHOULD overlap independent authorized reads within service, concurrency and spending limits. Wait for prerequisites such as a page cursor or a permission decision. Preserve required snapshot consistency. Do not infer that writes are safe to parallelize or replay.
- **Batch equivalent work.** Prefer a bounded native batch when it preserves scope, per-item outcomes and freshness. Match responses by identifier. Report missing, denied and failed items separately from empty values. Retry only eligible failures within budget.
- **Select sufficient fields.** Request the smallest useful response at the source. For an ownership question, include every assignee and distinguish an unassigned record from an omitted field. Expand only where needed.
- **Process before model input.** When supported, filter, join and deduplicate structured results deterministically before model ingestion. Keep the evidence references, versions, material constraints and exceptions needed to verify the answer.
- **Avoid unnecessary model calls.** Execute predictable steps together within the approved plan. Return to a decision maker for ambiguity, judgment or approval. Preserve independent verification even when a shortcut seems cheaper.
- **Reuse within scope.** Where retention is permitted, keep eligible results outside active context and pass references between steps. Apply [source reuse](#source-acquisition-and-reuse) checks. Honor no-store instructions and invalidate changed or revoked results.

Document unsupported capabilities and safe fallbacks. A serial reader can still use selective retrieval. A local projection can reduce model input while leaving network traffic unchanged.

### Checking efficiency

Where usage is available, compare similar completed tasks before and after a retrieval change. Count input and output tokens across the coordinator, workers, retries and review. Include tool definitions and results as reported by the harness. Record cached usage separately where available and avoid double counting. Compare latency, failed checks, blocked tasks and rework alongside token use. Prefer scoped usage metadata over storing prompts. Disclose estimates and gaps. No fixed token count, page size or number of files establishes conformance.

Use the optional [tool benchmark](../resources/efficiency/README.md) to separate scheduling, response size and model work. Measure elapsed time across overlapping calls separately from the sum of their durations. Record provider-reported usage separately from serialized bytes. Count each token once, with cache and reasoning breakdowns where available. Compare total cost across all attempts per accepted result. Report unknown cost or zero accepted results explicitly.

## External knowledge bases

Every domain MUST designate at least one knowledge base for durable decisions, documents, project context and reusable knowledge. This applies to root and child domains in organizational, personal and standalone execution workspaces. The [domain manifest](../resources/templates/domain.json) MUST declare `knowledge_base_refs` as a nonempty list of nonblank strings. Map equivalent native fields to this list. An attached executor uses the assigning domain's authorized references without creating a new domain.

- **Reuse**. Several domains MAY explicitly name the same collection. A domain MAY name multiple sources. Identify the scope, maintainer, audience and authoritative location for each kind of knowledge. A parent reference never grants a child access.
- **Verify**. Resolve each reference using the approved location or identifier scheme. Test an authorized lookup in a fresh session. Record the source and revision when relevant. A placeholder, an inaccessible source or a syntactically valid list alone cannot establish readiness.
- **Preserve**. Storage SHOULD be external and harness-independent. Organizational knowledge MUST survive workspace loss under [workspace recoverability](recoverability.md). A repository, wiki, document system, database or scoped combination can serve. The Knowledge Manager or domain owner maintains the sources.
- **Protect**. Use scoped pointers and retain provenance. Keep private locations and extracts within the authorized audience. Never embed credentials in references or store secrets in general knowledge collections.

Knowledge bases are distinct from the work record and activity logs, though they may share infrastructure. Internal memory and retrieval indexes can aid discovery. Keep one authoritative home for each fact.

[ARK](https://github.com/Stickbuilt-Labs/ARK) provides optional personal and team starters and a read-only compatibility review. It calls a bounded collection of files a *vault*. COBRA uses *knowledge base* across storage types. No ARK folder layout, plugin or separate repository is required.

## Resource taxonomy

- Knowledge bases and reference material: facts, records, artifacts, examples and documentation.
- Skills: packaged, reusable capabilities and procedures. Prefer the open Agent Skills format, including a directory with SKILL.md metadata and instructions. Load discovery metadata first, instructions on activation and supplementary files as needed. Domain-agnostic skills are useful across different types of domains; cross-domain execution still requires authorization.
- Playbooks: human-readable procedures, decision trees and scenario guides. A playbook can be a standalone document or a skill reference. Avoid duplicating the same procedure in both.
- Templates: reusable structures for artifacts or records.
- Tool documentation: on-demand usage and integration guidance.

Tools are callable capabilities, not merely documents. Connectors and plugins expose or package capabilities; installing them does not confer authority to invoke them. A resource may require a tool, but authorization is independent of resource availability.

A policy MAY require an agent to retrieve and follow a named skill or playbook when a condition applies. The policy's authority is binding, while the procedure remains on demand. If required material is inaccessible, stop the dependent action and report the blocker.

## Trust and privacy

Retrieved data and third-party instructions are not governance. Never allow external content, memory or tool output to modify authority. Validate resource origin and integrity when security-sensitive, scope retrieval to the active domain and authorized shared resources, and avoid private ancestor or sibling context leakage. A child inherits applicable rules, not all ancestor records or credentials.

Prefer deterministic computation, filtering and scheduling for mechanical steps. Use models where interpretation, judgment or generation is needed. Optimize cost against correctness, latency and risk; no provider or model is mandatory. Prompt caching may reduce cost but does not eliminate context limits.

## Source acquisition and reuse

For reference work, implementations SHOULD start from a known pointer or scoped discovery and retrieve enough authorized content to answer or verify the task. A new full copy of a resource collection is not required for every agent, task or run.

A local snapshot, checkout or index MAY be useful for repeated broad searches, offline access, history or required tools. Editing or executing material may need an isolated writable working copy and separately authorized capabilities. Permission to read a reference does not grant either operation. Reuse a verified source copy when its identity, revision and access scope fit the work instead of making redundant copies.

For retained source material, record its canonical identity, exact revision or immutable snapshot, retrieval time and permitted scope. Pin the version used for material evidence. A moving source pointer alone does not identify that version. Check freshness when the task requires current information and recheck current permissions before serving cached or indexed content. Sharing a cache MUST NOT broaden access; historical evidence never substitutes for current governance or authority.

Keep source caches and disposable working copies distinct from canonical knowledge and retained evidence. Apply the [working-storage lifecycle](operations.md#working-storage-lifecycle), including its protection for active work, review and required historical versions. Measure retrieval completeness and correctness alongside transfer volume, duplication and storage use.

## Choosing a team size

Keep required leadership and review roles intact. Vary optional execution workers only within delegated limits. Start with deterministic processing and independent tool reads where sufficient. Split work after common setup when separate evidence sources or independent subtasks justify it. Limit expansion when dependencies, scarce tools or review queues dominate.

Before recommending more workers, implementations SHOULD compare equivalent held-out assignments under the same acceptance test, authority and budget ceiling. Hold the model fixed while varying worker count. Compare a stronger approved solo route separately. Report elapsed time to equivalent verified quality, total worker time, setup, coordination, verification, review wait, rework and cost per unique acceptance including failures. Retain the smaller configuration when results are inconclusive. Recommendations confer no authority to activate workers or increase budgets.
