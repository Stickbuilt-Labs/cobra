# Six improvements from the external standards review

The [December 9 comparison](comparison.md) identified six improvements. This tracker distinguishes adopted conventions from proposals and live implementation evidence.

**Six of six improvements have working examples in this revision.** [Structured governance](../conventions/structured-governance.md) includes a [rule schema](../resources/governance/rules.schema.json) and [offline examples](../resources/governance/README.md). The [conformance kit](../conformance/README.md) adds repeatable checks. The [A2A example](../resources/a2a/README.md) carries a bounded assignment across two implementations. The [manifest example](../resources/manifest/README.md) validates an organizational record and exports a reviewed runtime definition. The [discovery example](../resources/discovery/README.md) produces reviewed public capability descriptions in external formats without publishing them. The [package example](../resources/packages/README.md) checks reviewed source and dependencies before a bounded deterministic assignment. Changes on review branches await maintainer approval. Live pilots, credentials and local activation remain separate decisions.

| # | Priority | Improvement and status | Why it matters | Definition of Done |
| --- | --- | --- | --- | --- |
| 1 | P1 | **Machine-readable governance rules** (optional v1 adopted) | Moise shows how software can track duties and check them against evidence. | Keep Markdown authoring. Define versioned rule IDs, scope, permissions, prohibitions, obligations, approvals, defaults, delegated authority and source revisions. Demonstrate inheritance, conflicting duties, stale authority, denial and re-resolution. |
| 2 | P1 | **Executable conformance fixtures** (v1 kit adopted) | The broader acceptance receipts still need repeatable checks. | Publish a versioned catalog, synthetic fixtures and expected results. Distinguish configuration, model behavior, runtime enforcement and human gates. Reserve certification claims for a real assessment process. |
| 3 | P1 | **[Cross-harness A2A mapping](../conventions/a2a.md)** (optional v1 reference) | A coordinator can recover execution evidence without repeating work or closing the goal. | Demonstrate a synthetic authorized exchange between independent implementations. Preserve canonical and remote task IDs, verify scope and approval, handle failures and artifacts and prove that goal acceptance remains separate. |
| 4 | P2 | **[Manifest schema and portable runtime mapping](../conventions/agent-manifests.md)** (optional v1 reference) | Oracle Agent Spec describes runtime components and Standard Agents packages executable definitions. | Validate a minimal COBRA manifest and map one synthetic archetype to a reviewed external runtime format. Distinguish requested and granted access, document mapping loss and test material changes. Keep runtime choice open. |
| 5 | P2 | **[Public discovery projection](../conventions/agent-discovery.md)** (optional v1 reference) | OASF and A2A Agent Cards describe capabilities for discovery. | Map approved public descriptors and skill or expertise codes to pinned external schemas. Validate with official tooling where available. Test redaction and prevent unauthorized publication or privilege inference. |
| 6 | P2 | **[Versioned capability and dependency review](../conventions/capability-packages.md)** (optional v1 reference) | Agent Skills and Standard Agents offer complementary packaging patterns. | Define optional package provenance, version compatibility, dependency checks, native prerequisites and bounded termination. Test rejection of unsafe or unauthorized capabilities. Preserve existing Agent Skills installation. |

## Review gates

1. Assign a human owner and establish the actual need using evidence from reference implementations.
2. Choose the smallest useful change; document external source/version, tradeoffs and non-goals.
3. Review effects on existing users, permissions, context costs, migration and privacy. No new model usage for automatic feedback.
4. Implement in an isolated branch or supporting test environment, use synthetic data and test negative cases.
5. Obtain authorized maintainer review, then update the relevant conventions, implementation guides and migration notes.

Start with one validated workspace and a minimal governance/acceptance fixture before expanding to full adapters. The public reference framework must remain usable without optional hosted services or a specific model, protocol or runtime.
