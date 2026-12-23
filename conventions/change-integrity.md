# Change integrity

Apply this profile to work that modifies a shared artifact. The Primary records required gates and approval authorities before dispatch. Local policy may tighten any gate. This profile grants no authority.

## Identity and lineage

Assign one stable change ID per intended outcome. Each attempt MUST append an immutable record of task, actor, target, parent revision, proposed revision or patch digest, scope, evidence references and prior attempt. Attach publication, approval, integration and recovery events by attempt ID. A branch or ticket can move. Replaying an event MUST be idempotent. Reject a reused event ID with different content. Recheck target and scope before effects. Changed inputs invalidate affected checks and approvals.

## Review the intent

An independent reviewer MUST compare the request with observable behavior, architecture decisions, authority changes, simpler options, tests and reversibility. Record each blocking finding with an affected requirement and evidence or a reproducible failure. Label hypotheses separately. Escalate unresolved material risk to the owner. Avoid adding speculative defenses without a concrete failure mode.

## Approval by impact

Use the highest applicable tier across direct and downstream effects. Classify behavior, including executable directives in comments. Unknown impact requires human triage. Reclassify on revision changes. These minima preserve any existing human merge requirement.

| Tier | Impact | Minimum review |
| --- | --- | --- |
| R0 | Inert formatting or comments | Deterministic equivalence check |
| R1 | Isolated documentation or tests | Independent review |
| R2 | Ordinary behavior change | Independent verification and human approval |
| R3 | Identity, financial logic or migration | Specialist review and explicit human approval |
| R4 | Destructive action or expanded access | Explicit scoped human approval and tested recovery evidence |

## Verification after integration

Track implementation, independent verification, approval, integration, integration checks, deployment checks and operational confirmation separately. Bind each result to actual revision, target, time and check policy. Where applicable record artifact, environment and observation interval. A consumer MUST declare its required stage. Pending, stale, missing or failed evidence cannot satisfy that stage. Record why a stage is inapplicable. An observed merge alone satisfies only integration.

## Recovery

Before consequential effects identify the last healthy baseline, reversibility, stop conditions and authorized decision maker. On failure pause affected dependents, preserve observations and compare candidate revisions under bounded time and cost. Report uncertainty for intermittent failures. Propose a tested repair or revert with residual risks. Obtain separate execution authority. Confirm recovery against the affected target and append the incident outcome.

## Rebuildable views

Keep scoped decisions, grants, change events, receipts, approvals and evidence as authoritative records under local retention rules. Derive dashboards, indexes, caches and summaries from authorized records. Version derivations and bind them to input revisions. Recheck access on read. A projection MUST NOT authorize an action. Rebuild after invalidation and mark gaps unknown when evidence expires.

## Acceptance walkthrough

1. Rebase an approved change. Preserve its ID and prior record, invalidate approval and require new evidence.
2. Put an access expansion in a documentation example consumed by automation. Require R4 review. Record an unrelated speculative concern as advisory.
3. Combine two passing changes that fail together. Keep both merge receipts, block integration-dependent work and prepare a recovery proposal without acting.
4. Delete the dashboard and replay events twice. Recover the same incident and decisions without repeating effects. Revoked readers see no cached evidence.

See [recoverability](recoverability.md) and [Anthropic’s source control case study](https://www.anthropic.com/research/redesigning-source-control).
