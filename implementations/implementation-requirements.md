# Harness implementation requirements

Every contributed implementation should make COBRA usable by a nontechnical person with one starter prompt after normal product installation. Declare the [implementation profile](profiles.md) and applicable scope; ordinary bootstrap should not require coding even when a product itself requires technical installation. The guide must link the shared [bootstrap workflow](../SETUP.md), not redefine its requirements.

Include:

- Harness/product identity, supported edition or version where known, verification date and official documentation.
- A short copyable onboarding prompt pointing to the repository and specific guide.
- Fresh and migration paths, root charter interview and template, primary agent mapping, durable configuration and approved governance activation.
- Native instructions, context retrieval, agent delegation, tool permissions and approval controls; identify which controls are advisory versus enforceable.
- Work record and knowledge base integration, optional skill and routine setup, child-domain creation and agent role assignment.
- A verification checklist and evidence/limitations receipt; use harmless tests and distinguish documentation from live-tested behavior.
- Upgrade/change propagation and rollback guidance.
- Optional native installation mechanism (template, plugin, command) only when supported and vetted; never include personal configuration or credentials.

No guide should make a user provision a team, configure paid services or run arbitrary installation code just to read COBRA. A guide may be useful before live validation if its status is labeled accordingly.

## Definition of Done: harness implementation

COBRA defines the acceptance criteria for each implementation. Individual users choose their domain purpose, policies, records and authorized capabilities; they do not need to invent the criteria for a successful COBRA setup.

An organizational implementation may be described as validated and complete only when the maintainers can demonstrate all of the following. Execution-only and personal adoption use the predefined [profile applicability and attachment checks](profiles.md); they do not waive universal governance or claim broader organizational conformance.

| ID | Acceptance criterion | Required evidence |
| --- | --- | --- |
| I-01 | One-message onboarding works for a fresh workspace without coding or terminal knowledge for ordinary setup. | Recorded fresh-workspace walkthrough from the public starter prompt. |
| I-02 | The Primary selects the guide, interviews the human and prepares an approved charter and manifest. Every domain names at least one [knowledge base](../conventions/context.md#external-knowledge-bases). | Sanitized receipt showing approval, fresh governance retrieval and an authorized lookup for each knowledge reference. |
| I-03 | Every organizational domain has distinct Primary and Secondary instances with independent scheduling, optional specialists and correct governance inheritance. | Root and child-domain pilot; role manifests, concurrency and inheritance evidence. |
| I-04 | Agents use COBRA work and execution terminology correctly: goals, tasks, steps, jobs, runs and actions; casual questions do not automatically become tasks. | Sample question, delegated goal and failed-acceptance test. |
| I-05 | Organizational work records and durable knowledge can be maintained independently of the harness. | Authorized read/write and retrieval tests with an external store plus [recovery evidence](../resources/templates/recovery-receipt.md) covering each source. Document supported integrations. |
| I-06 | Applicable governance, authorization and privacy boundaries are verified at the appropriate layer. | Harmless approval/denial tests, runtime enforcement evidence where supported and documented human gates or unsupported controls. For [structured rules](../conventions/structured-governance.md), trace a decision to its approved sources and test a stale revision on resume. No claim of hard isolation from instruction-only behavior. |
| I-07 | Context remains scoped and resources are loaded as needed. | Review a representative invocation and delegation. Prefer [L0 to L3 retrieval](../conventions/context.md) and concise handoffs with scoped references. Avoid loading the entire repository. |
| I-08 | Existing workspaces can migrate without silently replacing approved rules or losing canonical records. | Migration pilot, change inventory, rollback plan and verification receipt. |
| I-09 | The user receives a standardized completion receipt, including unresolved limitations, manual steps and the optional feedback choice. | Completed receipt; verify declining feedback does not block setup and no collection or sharing is silently activated. |
| I-10 | A native starter template or other native installation path is tested and published when the harness guide includes one as a deliverable. | Clean, sanitized artifact, fresh-recipient test and approved public link. If the harness lacks this capability, document the limitation and provide the tested prompt-based path. |
| I-11 | Individual agent construction, activation and material changes follow the [construction convention](../conventions/construction.md). | Approved manifest, native mapping, acceptance evidence and lifecycle record; no implicit authority from a template. |
| I-12 | Substantive work advances through persistent recursive dialogue, event-triggered review, bounded continuation and verified closure. | [Dialogue acceptance D-01 through D-08](../resources/templates/dialogue-acceptance.md); no human prompting required for each ordinary continuation. |
| I-13 | Full organizational adoption requires [workspace recoverability](../conventions/recoverability.md) from durable records and intermediate checkpoints. | [Workspace recovery receipt WR-01 through WR-06](../resources/templates/recovery-receipt.md) showing a clean replacement can regain authorized access, reconstruct active work and resume without replaying side effects or disturbing the original. |

Record status, evidence, scope, harness version (if available), COBRA revision and test date for every criterion. A documentation-backed proposal is not a validated implementation. Missing applicable evidence remains open; disclosed limitations do not become passing tests. Do not claim full COBRA conformance unless applicable MUST requirements are actually met.

For repeatable pilot checks, use the [conformance kit](../conformance/README.md) or supply equivalent evidence. Keep private receipts with the tested scope and revision. A template with distinct agent IDs addresses configuration only. I-03 also requires observed independent scheduling.

## Definition of Done: individual workspace bootstrap

Every standalone workspace must use the shared [workspace setup acceptance criteria](../resources/templates/bootstrap-receipt.md) and any harness-specific checks. An attached executor instead uses the predefined [execution receipt](../resources/templates/execution-receipt.md) and retains the existing organization's authority and records. The agent evaluates these criteria and presents evidence to the user. The user approves local governance and decisions, not the acceptance standard itself.

A workspace is bootstrapped when required setup checks are satisfied for its activated scope, its approved charter and role persist across invocations, and no unresolved critical governance or authorization gap remains in that scope. Optional capabilities may be deferred and recorded. Unsupported or failed required controls must be reported; the affected capability remains unactivated or explicitly restricted to a verified human gate. An incomplete or untested setup must not be marked complete.
