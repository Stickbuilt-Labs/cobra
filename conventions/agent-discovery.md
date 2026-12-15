# Agent capability discovery v1

A coordinator needs to find an agent that can analyze supplied observations. A public description can advertise that ability without exposing the agent's private workspace, governance or access records. The coordinator still has to establish identity and authorize a bounded assignment before exchanging work.

This optional convention projects reviewed descriptive information into existing discovery formats. The [offline example](../resources/discovery/README.md) uses an A2A Agent Card and an OASF record. It builds on [validated manifests](agent-manifests.md) and the [A2A handoff mapping](a2a.md). Existing implementations can retain their discovery mechanisms; no public listing is required for COBRA adoption.

## Select what can be disclosed

Treat the organizational manifest and its references as private inputs. Construct a small public descriptor with explicitly selected names, descriptions, interfaces and advertised skills. Keep the internal mapping from each advertised skill to its approved capability reference outside the public output. Requested capability packages MUST NOT become advertised skills or granted access automatically. Manifest entries remain declarations; verify actual capability approval through trusted records before relying on them.

Review every outgoing field, including free text, tags, URLs and optional metadata. A field allowlist prevents accidental copying but cannot determine whether a description contains confidential information. Use public aliases where needed. Never embed credentials, private identifiers, charter text, grant records, internal endpoints or work and knowledge references in the public record. Schema validation and pattern checks do not replace disclosure review.

| Information | Treatment |
| --- | --- |
| Public identity and description | Deliberately approved values, independent of private agent and workspace identifiers |
| Advertised skills | Explicit mapping from approved capabilities to reviewed public descriptions and taxonomy codes |
| Service interfaces and protocol features | Reviewed declarations for the intended service; verify their actual behavior separately |
| Governance, grants, configuration and acceptance records | Retain in authorized private storage; do not serialize into discovery output |
| Source revisions and review evidence | Retain with the private preparation record so changed inputs can be detected |

Keep the descriptor scoped to discovery. It does not need the full agent manifest, model instructions or capability package contents. Retrieval of a card MUST NOT install packages, invoke advertised work, grant access or activate an agent.

## Bind the review to the release

An implementation of this mapping MUST identify the source manifest revision, descriptor revision, selected external schema versions and exact output being reviewed. The trusted projection review must cover the intended audience, capability mapping and validity period. Local preparation can proceed without requesting publication. A separate publication decision must authorize the exact output and destination before release. Approval to run an agent or export its runtime configuration does not by itself approve public disclosure.

Before release, check the current source, capability mapping, output integrity and publication scope against those decisions. Reject missing or expired review, absent publication authorization, an unexpected destination, unsupported fields or versions and material changes to the reviewed input or output. Keep the private source and review records separate from publishable files. Recheck actual authority and revocation through the host's trusted records; a supplied approval reference or a matching digest cannot authenticate a decision.

The [reference example](../resources/discovery/README.md) checks synthetic records locally. It makes no network request and does not publish. A live publisher must enforce its authorization checks at the point of disclosure, including when serving a card or updating a directory. Record the actual published revision and any unresolved failure before claiming success.

## Preserve the external formats' meanings

| Format | Meaning in this mapping |
| --- | --- |
| A2A Agent Card | Describes the public service, supported interfaces, advertised skills and protocol features. It does not establish COBRA governance or permission to send work. |
| OASF skill | An ability identified through a pinned taxonomy. It is distinct from an installable Agent Skills package or an access grant. |
| OASF domain | An expertise category. It is distinct from a COBRA organizational domain and carries no inherited authority. |

The A2A mapping uses the [v1.0.1 protocol definition](https://github.com/a2aproject/A2A/blob/v1.0.1/specification/a2a.proto) and its [generated schema](https://github.com/a2aproject/A2A/blob/6a92aad107f7536027f1ffedf625a7a8e9023702/v1.0.1/spec/a2a.json). In that definition, an Agent Card declares `supportedInterfaces` and the negotiated protocol version is `1.0`. Keep the specification release, wire protocol version and advertised service version distinct.

The initial OASF mapping targets the [1.1.0 record schema](https://schema.oasf.outshift.com/1.1.0/schema/objects/record) from [source tag v1.1.3](https://github.com/agntcy/oasf/tree/243e9dd1562529fdf59e3eb06db442d69330b14b). Pin the schema and taxonomy together. Validate each selected taxonomy identifier and name against that version rather than guessing from a local role or copying a code from another release. The [example guide](../resources/discovery/README.md) records the exact sources, validation procedure and supported subset. Schema upgrades require a new mapping review and applicable checks.

A successful parser or schema check establishes configuration compatibility only. A published card, taxonomy entry or signature cannot prove that an agent performs the advertised work correctly, has access to a particular account or meets COBRA acceptance criteria. Authenticate peers and resolve current permissions through the [handoff process](a2a.md#agree-before-exchanging-work).

## Maintain and adopt

When capability scope, disclosure content, endpoints or authority changes, stop reusing the affected review. Regenerate from current reviewed sources. For a live deployment, withdraw or replace stale advertisements through its authorized maintenance procedure and account for cached copies. Receiving systems must continue to check authority before work even when a listing remains visible.

Start with the synthetic example and [discovery checks](conformance.md#optional-agent-capability-discovery). A live pilot additionally needs evidence of identity, destination controls, publication and withdrawal behavior and permitted execution. Keep limitations visible. See [migration](../MIGRATION.md#optional-agent-capability-discovery); capability packaging and dependency review remain a separate [improvement](../references/improvement-candidates.md).
