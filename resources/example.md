# Example: nested domain governance

Illustrative only, not real deployment authorization.

Root domain: mandate personal and authorized company work; charter R-1 forbids disclosure of credentials; policy R-2 requires approval for spending above 100; policy R-3 defaults to Python and explicitly permits local overrides.

Company domain: charter C-1 limits work to company business; policy C-2 requires approval above 50; policy C-3 sets TypeScript for software work.

Project domain: charter P-1 restricts work to the product; policy P-2 requires the release playbook before a deployment.

Effective governance for project software work: R-1, R-2 and C-2 (approval above 50), C-1, C-3 (TypeScript replaces R-3 in scope), P-1 and P-2. The release playbook is fetched only for deployment work. The parent knowledge base and credentials are not automatically inherited. A child policy permitting unapproved spending up to 500 is invalid.

For example, the root declares `["personal-index"]` in `knowledge_base_refs`. The company declares `["company-handbook"]` and the project declares `["company-handbook", "release-notes"]`. Each identifier resolves within the approved storage system. The project can read shared procedures and its own release notes without gaining access to personal records.

A resolver should retain rule provenance, reject conflicts and enforce permissions at the action boundary. This example demonstrates intended semantics, not an implemented resolver.
