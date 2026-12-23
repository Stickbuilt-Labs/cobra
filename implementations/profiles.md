# Implementation profiles

COBRA separates organizational governance from coordination and execution. A harness can serve several roles, and no new product type is required for a single-agent workspace. Profiles describe declared adoption scope, not different permission rules or automatic certification.

## Choose an adoption path

An [audit](../skills/cobra-audit/SKILL.md) can precede any path or end with a report alone. The path describes what you want to do. The profile determines which checks apply if you claim an implementation.

| Path | Minimum useful result | Evidence and limits |
| --- | --- | --- |
| Individual practices | Adapt one [practice](../resources/practices/README.md) to an existing workflow. No bootstrap, charter or new roles are required. | Name the practice and the exact behavior tested. A useful change can stand alone indefinitely. It establishes no profile status. |
| Workspace adoption | One accountable human, a designated Primary, approved governing instructions and a durable work record. Start with one workflow. | Select personal or standalone execution below and follow [setup](../SETUP.md). Preserve equivalent native records and show unresolved checks. A single lead cannot provide independent agent review. |
| Organizational adoption | Give each domain a charter, distinct independently schedulable leads and persistent dialogue. | Apply the organizational profile, including independent review, recovery drills and the full implementation requirements. |

For example, a creator can add a “Ready when” field to a board and test one handoff. The creator can later designate a lead and adopt workspace governance without replacing the board. A project folder or additional temporary worker alone never requires a child domain.

An executor joining a governed organization uses the [existing assignment](../resources/templates/execution-assignment.md) and attached execution checks. It keeps the parent’s authority and work IDs. Selecting fewer practices cannot relax existing obligations or turn a failed profile check into a pass.

```mermaid
flowchart TD
    O["Organization: domains, charter, goals"] --> C["Coordination: persistent roles, handoffs"]
    C --> E["Execution: jobs, runs, temporary workers"]
    E --> M["Models and tools"]
    E -. "Evidence and status" .-> O
    P["Personal assistant"] --> O
```

## Select a profile

| Profile | Intended use | Required setup |
| --- | --- | --- |
| Organizational | Persistent agents coordinating domains and accountable work | Full workspace bootstrap; distinct Primary and Secondary for every domain, independently schedulable; mandatory dialogue and organizational Definition of Done |
| Execution | General-purpose or coding jobs, including temporary subagents | Standalone root bootstrap OR attach to an existing organization using an approved assignment |
| Personal | Lightweight single-agent adoption | Root charter and applicable standalone bootstrap checks; one Primary permitted; disclose missing independent coordination and controls |

A temporary worker is not automatically a domain Primary. A profile, chat, team, filesystem directory or native workspace is not automatically a COBRA domain. Multiple harnesses can contribute to one organization without duplicating root governance or canonical records.

## Predefined acceptance criteria

The user decides local purpose, boundaries and optional integrations. COBRA defines acceptance. Use the [implementation Definition of Done](implementation-requirements.md) (I-01 to I-13) and the shared [bootstrap receipt](../resources/templates/bootstrap-receipt.md) for organizational implementations.

I-13 requires [workspace recoverability](../conventions/recoverability.md) and a passing [recovery drill WR-01 through WR-06](../resources/templates/recovery-receipt.md) for full organizational adoption. Personal and standalone execution profiles should follow the same practices and disclose limitations. An attached executor follows the assigning organization's checkpoint rules and returns durable evidence through the authorized coordinator. The organization owns the drill. The assignment grants no additional access.

For execution-only guides, apply the same criteria to their declared execution scope as follows: I-01 requires a one-message starting point after normal product installation; I-02 requires root bootstrap for standalone mode or verified parent authority and assignment for attached mode; I-03 requires correct role and delegation mapping, not a permanent pair for execution-only scope; I-04 to I-09 still apply, including external work evidence, governance, resource scoping, safe migration and receipt; I-10 applies where a native artifact is promised; I-11 applies to persistent agent construction or material change, while bounded workers use assignment and execution receipt checks. I-12 requires bounded dialogue participation and review with the assigning coordinator when attached; standalone execution applies relevant dialogue checks without claiming full organizational conformance. Record which evidence supports each criterion and which broader organizational capabilities are unsupported. Do not call an execution profile a full organizational implementation.

| ID | Attached execution acceptance | Evidence |
| --- | --- | --- |
| E-01 | Identify active domain, authorized coordinator, assignment, governance revision and permitted scope. | Verified assignment and readable trusted references. |
| E-02 | Preserve approved governing rules in native instructions and delegated contexts. | Fresh invocation/handoff check. |
| E-03 | Enforce available permission boundaries; stop affected actions when approval or scope is uncertain. | Harmless control test or documented verified human gate. |
| E-04 | Distinguish task ownership from jobs, runs, steps and actions. | Canonical task reference, attributable evidence and no duplicate commitments. |
| E-05 | Verify expected outcome and communicate failures/blockers. | Tests, artifacts or other observable evidence; return to the authorized coordinator. |
| E-06 | Produce a scoped execution receipt and retain only authorized records. | Return durable evidence and applicable checkpoint references with the receipt. Include limitations and next action. |

The execution attachment is verified only when applicable E-01 through E-06 pass. Unresolved critical controls block affected execution; failed checks do not become passes by disclosure.

Personal adoption uses the standalone bootstrap receipt. If persistent authority, canonical records or required controls cannot be established, describe it as limited or partial adoption, not verified organizational conformance. Do not simulate capabilities by inventing agent identities, storage or permissions.

Organizational implementations must satisfy [dialogue acceptance D-01 through D-08](../resources/templates/dialogue-acceptance.md). A blocking session with two personas or manual user prompting of every continuation does not qualify. Personal adoption may defer a Secondary; disclose limitations and use human or deterministic review as applicable.

## Mixed-harness example

An OpenClaw or Hermes Domain Primary accepts an authorized software goal, creates tasks in a shared tracker, then delegates a bounded job to Codex or Claude Code. The executor reads the approved assignment packet and repository instructions, works within authorized sandbox and approval limits, and returns a diff and test evidence. The Secondary or assigned coordinator records the returned evidence and the Primary evaluates the goal Definition of Done. Neither harness creates a duplicate goal, charter or root domain.

See [cross-harness assignment](../resources/templates/execution-assignment.md) and [execution receipt](../resources/templates/execution-receipt.md). The templates work independently of the transport. For A2A, use the [optional mapping](../conventions/a2a.md) and [offline exchange](../resources/a2a/README.md). Verify identity, permissions, evidence delivery and recovery on both harnesses before claiming support.
