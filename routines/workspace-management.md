# Workspace health and improvement

Recommended owner: Workspace Manager. Independent review is desirable for high-risk findings or where the manager would otherwise audit its own privileged changes.

| Routine | Suggested trigger | Expected outcome |
| --- | --- | --- |
| Operational log review | Regularly, e.g. weekly; sooner after incidents | Detect failed jobs, anomalous actions, missing evidence, repeated retries and unreported blockers without turning every log entry into a task. |
| Governance and access audit | Periodically and after changes | Compare deployed instructions and permission controls with approved governance; identify stale or overbroad access, unresolved conflicts and drift. |
| Workspace and agent health review | Periodically | Review availability, agent responsibilities, infrastructure, routine failures and duplicate or obsolete processes. |
| Efficiency review | Periodically or when budgets are exceeded | [Compare token use per completed task](../conventions/context.md#checking-efficiency) across workers and retries. Check rework, missed obligations, redundant polling and opportunities for deterministic processing. |
| Working-storage review | After run or task state changes, retention expiry or resource pressure | Apply the [bounded cleanup procedure](../conventions/operations.md#working-storage-lifecycle). Check duplicate source copies, active holds, retained diagnostics, reclaimed space and unresolved failures. |
| Recovery drill | At organizational setup and after material changes affecting recovery | [Verify clean replacement](../resources/templates/recovery-receipt.md) in isolation. Check that the old worker cannot repeat effects. |
| Continuous improvement review | Periodically | Collect recurring errors and friction, prioritize proposed changes with owners and evidence, validate approved improvements and monitor results. |

Use scoped metadata and evidence rather than unrestricted private data. Remediation that changes permissions, governance, agents or sensitive infrastructure requires appropriate authorization. Log findings, assign actionable tasks and escalate unresolved material risks. Do not use self-improvement as authorization to modify binding rules.

Offer the optional [COBRA Feedback review](cobra-feedback.md) during standalone bootstrap. It may be combined with the continuous improvement review. Local review does not authorize external sharing; follow the separate consent and data-minimization requirements.

During the existing governance audit, trace repeated approvals and persistent holds to their authorized source. Check for narrowed or retired instructions still applied through copies. Propose corrections with evidence of the affected work. Preserve current protections. During efficiency review, [compare worker counts](../conventions/context.md#choosing-a-team-size) where repeated assignments justify it.
