# COBRA Bootstrap receipt

This is COBRA's predefined workspace bootstrap Definition of Done and evidence receipt, not a user-authored acceptance checklist. Record privately after setup or migration. Do not include secrets. Apply harness-specific checks in addition to this shared checklist.

- Workspace and harness:
- Mode: fresh / migration
- Trusted COBRA revision:
- Root domain ID / Primary / Secondary (if organizational):
- Dialogue store, scheduler and [acceptance receipt](dialogue-acceptance.md):
- Approved charter location, revision and approval evidence:
- Optional [structured rules](../../conventions/structured-governance.md) with version, source revisions and translation approval evidence:
- Domain manifest location:
- Knowledge base references per domain, scope, maintainer and approved role used for each lookup:
- Locations of the canonical work record, durable knowledge and disposable working storage
- Checkpoint location, owner, triggers and [workspace recovery receipt](recovery-receipt.md)
- Leadership agent manifests / configuration revisions / acceptance receipts:
- Role assignments:
- Native instruction entrypoint:
- Runtime permission/approval controls:
- Approved decision scope, limits, reserved choices and decision review evidence:
- Changes approved and applied:
- Optional COBRA Feedback review offered; choice (off / deferred / local-only):
- If approved: owner, scope, schedule, retention, resource limits and output location:
- Automatic collector and non-inference scheduler availability / zero-token verification (or deferred / manual only):
- External sharing: off / unavailable (no receiver in current release); separate consent required for future participation:
- Optional conformance kit version, profile, run reference, private evidence and unresolved cases
- Remaining manual steps or blockers:

## Verification

For each check record status (verified, instruction-only, human-gated, failed, not tested, unsupported, or not applicable with rationale), evidence and next action. Do not claim a check passed merely because the agent says so. An instruction-only result is not evidence of runtime enforcement.

| Check | Evidence / status |
| --- | --- |
| One root domain; Primary, applicable Secondary and human authority identified | |
| Organizational pair independently schedulable; D-01 through D-08 verified | |
| WR-01 through WR-06 verified in isolation with fresh authorization, a durable intermediate checkpoint and no repeated actions | |
| Applicable leadership agents' construction or migration mapped to an approved manifest and applicable agent acceptance checks pass | |
| Approved charter can be reopened from a new invocation | |
| Each domain declares at least one real knowledge source. Each reference resolves in a fresh authorized session with a cited sample and evidence of scoped access | |
| Effective governance revision and scope identified | |
| For each control, record whether it is instruction-only, machine-readable, runtime-enforced or unsupported. Identify any human gate and link evidence separately. | |
| Casual question does not create a task by default | |
| Sample organizational goal has acceptance criteria and canonical record when configured | |
| Simulated gated action stops for authorization | |
| [Decision ownership scenarios](../../conventions/conformance.md#decision-ownership-and-reversibility): bounded reversible choices proceed without unnecessary human approval; reserved or hard-to-reverse commitments stop at their actual boundary | |
| Actual runtime approval control validated safely or explicitly unverified | |
| Private data/access boundaries documented | |
| Optional roles, skills and routines not activated without authorization | |
| Feedback offered without blocking setup; no external export without separate consent and a vetted receiver | |
| Migration constraints preserved, if applicable | |

## Acceptance decision

The agent evaluates the predefined checks. The user approves local governance, confirms outstanding decisions and may review the evidence; the user does not need to design a new Definition of Done.

Required bootstrap checks must be verified for the activated scope: approved canonical root charter and identified Primary/human authority; distinct Secondary and dialogue acceptance for organizational scope; applicable leadership-agent acceptance checks; verified knowledge references for each domain, persistent access and effective governance in a fresh invocation; correct work classification and sample goal behavior; authorization boundaries and privacy limitations; no unauthorized activation; and preservation of existing approved constraints if migrating. A verified human gate may be used for an affected capability when permitted. Optional integrations, additional roles and routines may be deferred; record them explicitly. Do not activate capabilities whose required authorization or governance controls remain unresolved.

Full organizational bootstrap requires all six recovery checks to pass. Record partial adoption if any are missing or failed. For personal or standalone execution, recovery testing is recommended and limitations must be disclosed.

Overall status: draft / partially configured / configured with limitations / bootstrap verified for declared scope. Record the decision, evidence, activated scope and outstanding items. A usable limited setup is not automatically full COBRA conformance. A receipt is not formal COBRA certification.

Record each applicable leadership agent's [manifest](agent-manifest.json), approved role and scope, native configuration mapping and [acceptance receipt](agent-acceptance.md). Unavailable controls must be recorded rather than claimed as verified.
