# Prepare reviewed agent discovery metadata

This optional example turns a reviewed public descriptor into an A2A Agent Card and an OASF record. A private mapping connects each advertised skill to a declared approved capability in the existing [Analyst manifest](../manifest/examples/analyst.json). Start with the [discovery convention](../../conventions/agent-discovery.md).

The example prepares files locally. It does not contact an endpoint, publish a listing, install a capability or activate an agent. Its synthetic review is a test input supplied in place of a trusted host decision. It cannot authenticate a real approval or establish current permissions.

## Run the example

Use Python 3.10 or later with the same pinned JSON Schema dependency as the other reference examples. Install it in a virtual environment if needed.

```sh
python -m pip install -r resources/discovery/requirements.txt
python -B resources/discovery/project.py --at 2026-12-14T12:00:00Z
python -B -m unittest discover -s resources/discovery -v
```

`--at` selects a fixed clock for this synthetic test. The sample review covers December 14, 2026 UTC and expires at the start of December 15. Omitting `--at` checks the actual current UTC time. A production host must supply a trusted clock and current authority records; backdating a check cannot make an expired approval usable.

The default command prints a public bundle containing `agent_card` and `oasf_record`. Use `--format agent_card` or `--format oasf_record` to select one document. The reproducible outputs are also checked in as [agent-card.json](examples/agent-card.json) and [oasf-record.json](examples/oasf-record.json).

| Input or output | Purpose and disclosure scope |
| --- | --- |
| [Source manifest](../manifest/examples/analyst.json) | Private organizational declaration from improvement 4. It is read for validation and capability mapping. |
| [Public descriptor](examples/descriptor.json) | Deliberately selected public text, endpoint, authors, modes and taxonomy entries. It follows the small [descriptor schema](descriptor.schema.json). |
| [Review snapshot](examples/review.json) | Private source/output hashes, capability bindings, audience, validity and separate publication decision. It follows the [review schema](review.schema.json). |
| Agent Card and OASF record | Only the selected public values in the external formats. Neither contains the source manifest, review snapshot or private mapping. |

The fake service uses an `.invalid` endpoint. The Agent Card declares a JSON-RPC interface with bearer authentication but contains no token. These are synthetic protocol declarations; no service, identity or authentication enforcement has been tested. No streaming, push notification or extended-card support is advertised.

## What is mapped

The public name and record identifier are explicit aliases. They are not copied from the private agent ID or workspace. The descriptor's one advertised ability summarizes supplied observations. Its private binding must identify an entry in `approved_capability_refs`. A requested package or permission reference cannot substitute for that capability mapping.

| Public selection | A2A representation | OASF representation |
| --- | --- | --- |
| Name, description and service version | `name`, `description`, `version` | Public record `name`, `description`, `version` |
| HTTPS endpoint, text modes and bearer scheme | `supportedInterfaces`, default modes and security descriptors | Omitted; this example does not map connection locators |
| Advertised ability | Skill ID, name, description and tags | Skill taxonomy pair |
| Expertise | Omitted from this minimal card | Explicit domain taxonomy pair |
| Authors and record creation time | Omitted from this minimal card | `authors` and `created_at` |

The reviewed vocabulary is deliberately small:

- Skill `10302`: `language_processing/language_generation/summarization`.
- Expertise domain `2002`: `retail_and_ecommerce/inventory_management`.

The codes are pinned to OASF data schema `1.1.0`. Its [summarization entry](https://schema.oasf.outshift.com/1.1.0/skills/summarization) and [inventory management entry](https://schema.oasf.outshift.com/1.1.0/domains/inventory_management) define the pairs. An OASF domain is expertise, not a COBRA governance boundary. The mapper never derives it from a private domain ID. Add other codes only after checking their pinned taxonomy and reviewing their meaning for the advertised capability. This is not a general OASF taxonomy mapper.

## Check the external formats

[check_schema.py](check_schema.py) accepts local copies of the official schemas. It makes no download or validation-service request. Obtain these exact public schema artifacts using an authorized download method:

| Artifact | Source and SHA-256 |
| --- | --- |
| A2A generated bundle | [Pinned v1.0.1 bundle](https://raw.githubusercontent.com/a2aproject/A2A/6a92aad107f7536027f1ffedf625a7a8e9023702/v1.0.1/spec/a2a.json), `ba4b702b5edbdcbfe972c272484eb38e1fcd72af3c0b7eaa114b50e97455d8dd` |
| OASF record schema | [Official 1.1.0 generated schema](https://schema.oasf.outshift.com/1.1.0/schema/objects/record), `d2dfb40d12e0e71c2aed250cd0114ec003c63cc4a977ca4e015d186d83e27c2a` |

```sh
python -B resources/discovery/check_schema.py /path/to/a2a-1.0.1.json /path/to/oasf-1.1.0-record.schema.json
```

The checker verifies both hashes before validating the two checked-in outputs. `--agent-card` and `--oasf-record` select other public files. It uses the A2A Draft 2020-12 schema with a local reference registry and the self-contained OASF Draft-07 schema with format checks.

The [A2A v1.0.1 protocol source](https://github.com/a2aproject/A2A/blob/v1.0.1/specification/a2a.proto) defines required fields that its generated bundle does not enforce. The checker supplements those discovery-field requirements. The interface's `protocolVersion` is `1.0`; the protocol release `v1.0.1` and this fictional agent's service version `1.0.0` are different values.

OASF's generated schema only types `schema_version` as a string, so the checker also requires `1.1.0`. The [record source](https://github.com/agntcy/oasf/blob/243e9dd1562529fdf59e3eb06db442d69330b14b/schema/objects/record.json) is pinned to source release `v1.1.3`. A changed schema download fails the hash check and needs a deliberate source review. An offline schema pass establishes payload compatibility, not an operational service or a live directory result.

### Additional upstream validation

The checked-in public examples were also checked with upstream validation tools, separately from the offline commands above.

| Upstream check | Observed result |
| --- | --- |
| A2A Python SDK `1.4.1` with Protobuf `7.37.0` | Strict `ParseDict` into `lf.a2a.v1.AgentCard` and the SDK's required-field validator passed. Removing required `skills` was rejected. Validation ran with socket connections disabled. |
| OASF official schema `1.1.0` validation service | HTTP 200 with zero errors and one warning: the recommended `modules` attribute is omitted from this minimal record. The service reported server `2.0.0` and API `0.6.0`. |

The A2A check used the [official required-field validator at SDK tag v1.4.1](https://github.com/a2aproject/a2a-python/blob/30c76b0d25a1f49bdc548466ebcc42ab9f740c11/src/a2a/utils/proto_utils.py). This SDK compatibility check supplements the exact pinned protocol schema check; the SDK release number does not change the selected A2A protocol version.

The separate OASF check submitted only `examples/oasf-record.json` by POST to `https://schema.oasf.outshift.com/api/1.1.0/validate/object/record?missing_recommended=true`, using the endpoint defined by the [official SDK validator](https://github.com/agntcy/oasf-sdk/blob/0d399bf53757cd2c89559d5fee7a2f11736f2f3b/pkg/validator/validation.go). That service treats zero errors as a valid record and reports missing recommended attributes separately. This was a validation request, not directory publication or registration. Neither upstream tool is a dependency of the local projector.

## Review and publication checks

The [projector](project.py) checks the manifest, explicit capability bindings, public audience, review validity and hashes for both sources and both outputs. It rejects unknown descriptor fields, unsupported taxonomy pairs, duplicate skill IDs, unapproved capability bindings, stale sources and altered output. It detects known private identifiers and reference strings copied into public values. Other confidential free text still requires disclosure review; this check is not a universal secret detector.

The source and output digests use UTF-8 bytes from Python's `json.dumps` with sorted keys, compact separators and nonfinite values rejected. This normalization is local to the example, not a new interchange standard. `render(descriptor)` prepares an unapproved candidate for inspection. `project(...)` applies the supplied review checks. Neither function grants authority, and recomputing hashes is not a substitute for obtaining a trusted decision.

To verify a previously saved public bundle, supply the same current reviewed source files:

```sh
python -B resources/discovery/project.py /path/to/manifest.json /path/to/descriptor.json /path/to/review.json --check-projection /path/to/public-bundle.json
```

Publication is `not_requested` in the sample review. The following synthetic check deliberately exits 1 with `publication_not_approved`:

```sh
python -B resources/discovery/project.py --at 2026-12-14T12:00:00Z --check-publication agent_card https://agents.example.invalid/.well-known/agent-card.json
```

A separate publication decision must name an approval reference and the exact format/URL pair in `publication.targets`. `check_publication(...)` verifies that scope and the reviewed files locally. Even a successful result says `publication: "not_performed"`. A host that actually releases the artifact must authenticate the reviewer, check current authority and revocation, recheck the exact bytes and target at disclosure and record the observed result. Discovery metadata never authorizes executing an advertised capability.

Exit 0 means the requested local check passed. Exit 1 means a controlled review or mapping check failed. Exit 2 means input could not be read or parsed. Projector errors contain fixed codes without source values.

## Evidence and limits

The [tests](test_projection.py) exercise source and output drift, private-data exclusion, review validity, request/grant separation, exact publication targets and malformed input. Socket-disabled checks verify that the local preparation path makes no network call. The official schemas independently check the public examples.

The source manifest is a configured synthetic example with no activation evidence. The mapper does not retrieve its references or prove that its declared grants are authentic. Live publication, withdrawal, peer identity, service behavior, runtime permissions and organizational acceptance remain untested. Use the [discovery conformance scenarios](../../conventions/conformance.md#optional-agent-capability-discovery) and [migration guidance](../../MIGRATION.md#optional-agent-capability-discovery) before making broader claims. Capability package versioning remains improvement 6.
