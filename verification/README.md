# COBRA verification roadmap

**Status: proposed program; no verification or certification service is currently operating.** This extends the existing workspace conformance conventions to agent construction and cross-workspace collaboration. It is independent of optional feedback collection.

## Recognition

| Recognition | Meaning |
| --- | --- |
| COBRA Adopted | Self-declared adoption with a completed bootstrap receipt and disclosed limitations. |
| COBRA Verified | Evidence-based assessment of a declared workspace or agent scope against a versioned suite. Proposed; not available until the program is implemented and tested. |
| COBRA Certified | Reserved for a future independent assessment program with defined assurance, assessor independence and oversight. Not available. |

Do not use these names or a badge to imply a certification that has not been issued. A template, installed skill or self-reported model answer is not proof of conformance.

## Assessment scope

Use the [implementation requirements](../implementations/implementation-requirements.md), [profiles](../implementations/profiles.md), [conformance scenarios](../conventions/conformance.md), [bootstrap receipt](../resources/templates/bootstrap-receipt.md) and [agent acceptance receipt](../resources/templates/agent-acceptance.md). A verified organizational workspace must cover its declared active scope, including each relevant persistent agent, governance path and independently schedulable Primary/Secondary pair. Use bounded-worker criteria for execution attachments, not persistent-agent criteria indiscriminately.

Distinguish configuration evidence, behavioral tests, actual runtime enforcement and independent human review. Test with synthetic data. Failed or untested required controls block verification of the affected scope; verified human gates and unsupported optional capabilities must be disclosed. Assessors must not rely exclusively on agent-generated claims or permit agents to certify their own privileged changes.

For [structured governance](../conventions/structured-governance.md), assess rule validity, decision accuracy and enforcement separately. The [synthetic examples](../resources/governance/README.md) illustrate expected decisions. A runtime claim requires evidence that the harness or control layer stopped the prohibited action before it took effect.

Organizational verification includes [dialogue acceptance D-01 through D-08](../resources/templates/dialogue-acceptance.md). No credential may claim independent coordination based only on two named personas or self-reported messaging.

For I-13, require [workspace recovery evidence WR-01 through WR-06](../resources/templates/recovery-receipt.md) from an isolated replacement. Verify that fresh authorization and durable checkpoints let it resume interrupted work without repeating completed actions. A backup inventory alone cannot demonstrate [recoverability](../conventions/recoverability.md).

## Running a scoped assessment

The [v1 conformance kit](../conformance/README.md) supplies a versioned catalog, offline examples and a local comparison tool. For a pilot, select the profile, pin the tested revision and use an isolated workspace. Exercise the actual control with harmless inputs. Keep the worksheet and original evidence private.

An independent reviewer checks that records correspond to the tested scope, compares denials with successful authorized controls and inspects missing evidence. Link findings to the relevant receipts. Preserve failed trials, document human intervention and retest after material changes. Record untested paths separately from confirmed failures.

A comparison can match fabricated observations. Verify the underlying records independently before relying on them. Neither the runner nor its report grants a credential.

## Proposed credential

A signed credential should bind an issuer, workspace public identifier/key, optional verified agent scope, COBRA revision, implementation profile, test-suite revision, results, material limitations, assessment scope, issue and expiry dates and revocation status. Keep private charter contents, task records and credentials out of public verification artifacts. Verify possession of the bound workspace key; a copied badge or credential is not authentication.

Consider established [W3C Verifiable Credentials](https://www.w3.org/TR/vc-data-model/) rather than inventing cryptography. Define threat model, issuer trust, signing/key management, verification, revocation, re-assessment after material changes and consent for published information before launch.

## Collaboration

Verify authenticity, freshness and compatible scope before relying on a credential. Then establish accountable authorities, a shared charter or agreement, canonical records, explicit access and approval boundaries, conflict handling, assignment and receipt conventions. Verification does not grant permissions, establish blanket trust or guarantee future behavior. See [cross-workspace collaboration](../conventions/collaboration.md).

## Delivery gates

1. Implement repeatable test fixtures, deterministic configuration checks and independent review procedures.
2. Pilot a fresh workspace and an existing migrated workspace; assess individual agents, including construction, lifecycle changes, permissions and delegation.
3. Test signed credential issuance, proof of possession, expiry and revocation; perform a controlled cross-workspace collaboration.
4. Review security, privacy, false-positive risks, scope limitations and operating rules before public issuance.

Keep the service separate from the public conventions. No mandatory account, feedback enrollment or proprietary runtime dependency is required to use COBRA.
