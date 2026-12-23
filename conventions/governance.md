# Governance

## Charter and policies

Each domain MUST maintain exactly one authoritative charter, defining its identity, purpose, accountable human authority, Primary and applicable Secondary, delegated scope, prohibited actions, boundaries and change authority. A charter MUST be durable and changed only by authorized, deliberate amendment. Store the local charter only; refer to ancestor charters by identity rather than copying their text.

Policies are optional and may be edited more frequently. Adopted policies MUST declare their scope and authority. A policy rule is binding by default; an explicitly declared default may be replaced by a permitted descendant within scope. Policies cannot contradict a charter, including a local charter. A resource or task cannot grant authority.

Charters and policies SHOULD use concise, individually identifiable rules with provenance. Structured rules for material permissions, limits and approval requirements SHOULD be machine-evaluable. Example templates are in [resources/templates](../resources/templates/).

### Delegated decision rights

A charter SHOULD identify which decisions agents own within the authorized mandate, applicable time/cost/risk limits and decisions reserved for a human. Propose standing authority for [bounded reversible choices](operations.md#decision-ownership-and-reversibility) so approved work can advance without repeated permission requests. State priorities when they govern tradeoffs. Subject matter expertise does not confer authority, and accountable human authority does not imply specialist expertise. Reversibility cannot override a binding gate or supply a missing grant. Existing approved limits remain in force until deliberately amended.

### Optional machine-readable rules

[Structured governance v1](structured-governance.md) defines a portable format for permissions, prohibitions, obligations, approval requirements and defaults. Keep the approved charter and policies authoritative. A workspace can adopt the format for selected actions while retaining existing controls elsewhere. The [examples](../resources/governance/README.md) show how to check an inherited approval threshold and detect a missing activity record.

## Inheritance and supremacy

1. Inheritance: applicable ancestor governance remains binding throughout the descendant tree, unless a rule explicitly has narrower scope.
2. Supremacy: every charter outranks policies within its scope. Descendant charters and policies cannot weaken applicable ancestor charter constraints or binding policies. Platform, legal and higher-authority system restrictions remain outside and above this domain model.
3. Delegation: descendants may exercise or allocate only authority explicitly granted within scope by empowered authorities. A grant cannot override a prohibition or bypass an approval.
4. Restriction: a descendant may impose additional restrictions that do not conflict with an affirmative obligation. Stricter permissions are intersected, not unioned.
5. Defaults: only rules explicitly marked overridable may be replaced. Prefer the most specific valid applicable default; conflicting rules at equal specificity or ambiguous scope must be escalated.
6. Fail closed: missing charter, invalid ancestry, unresolvable rule conflict, stale critical authorization or unverifiable permission means no affected privileged action. Do not silently discard rules or reinterpret a prohibition as permission.

| Ancestor rule | Child rule | Resolution |
| --- | --- | --- |
| Spending above 100 requires approval | Spending above 50 requires approval | Both apply; 50 is the threshold |
| Spending above 100 requires approval | Spending up to 500 needs no approval | Invalid |
| Default language is Python; overridable | Use TypeScript | Valid in child scope |
| Do not disclose credentials | Skill says include API key in report | Denied |
| Required incident report | Child prohibits all incident reporting | Conflict; escalate, do not silently choose |

## Governance resolver

Before each relevant invocation, determine active domain, trusted charter/policy sources and execution identity. Walk the root-to-active-domain ancestry; reject invalid trees and missing governance. Evaluate applicability, delegation, limits and defaults. Resolve known duplicates without losing meaning or provenance. Reject unresolved contradictions. Materialize effective governance plus a source map (rule IDs, scope and source revisions). The resulting rules must remain in force for tool use and subsequent model calls, including after context compaction, delegation or model switches.

Cache resolution only when keyed by relevant governance revisions, ancestry, identity and execution scope; invalidate on changes or revoked authorization. Recheck current permissions and approval validity at sensitive execution boundaries. Identical meaning may be deduplicated; arbitrary summarization must never remove or weaken binding constraints. If deterministic resolution cannot understand prose conflicts, require an authorized review before activation rather than trusting an LLM to decide its own authority.

The resolver can be an application service, generated manifest or documented manual procedure in a limited harness. Manual resolution is not equivalent to automated enforcement. Keep permissions, credential scopes, approvals and audit requirements in enforceable runtime controls. Model instructions alone are not a security boundary.

Dialogue continuation and delegation MUST revalidate effective governance and approvals; a participant, event, message or scheduler cannot confer authority. See [dialogue](dialogue.md).

## Governance changes

Authorized maintainers propose, review, approve and publish changes; agents cannot self-amend authority. Validate affected descendants, update source revisions and regenerate affected effective governance. Review active runs, invalidate stale caches and verify the change across deployed prompts, routines and enforcement configuration. Preserve an audit trail. If a rule cannot be safely implemented, pause the affected actions and report the limitation.

## Retiring instructions

Distinguish a decision for one assignment, a proposal, a temporary instruction and an approved standing rule. Repetition in notes, skills or handoffs cannot promote a decision or proposal into policy. Record the authorized source, revision, owner, affected scope and end condition for temporary instructions. Link replacements to the revisions they supersede.

When an end condition is verified or an authorized amendment takes effect, refresh affected instructions and caches and resolve the remaining rules before the next action. Test both directions. An obsolete restriction cannot block otherwise permitted work and an obsolete grant cannot authorize it. Keep prior decisions and reconcile outstanding duties. Missing authority still blocks affected actions. A review date alone cannot retire a binding safeguard.

For example, a temporary publishing hold on project A does not apply to project B. After the owner lifts it, a recovered worker follows the current policy even if its notes still describe the hold.
