"""Check public examples against local, pinned upstream schemas without networking.

The A2A generated schema does not encode its proto's required-field annotations.
The additional checks below cover the canonical camelCase discovery objects.
These checks establish payload shape, not capability, approval or live service.
"""

import argparse
import json
import math
from hashlib import sha256
from pathlib import Path

from jsonschema import Draft7Validator, Draft202012Validator, FormatChecker
from jsonschema.exceptions import ValidationError
from referencing import Registry, Resource


HERE = Path(__file__).resolve().parent
A2A_DIGEST = "ba4b702b5edbdcbfe972c272484eb38e1fcd72af3c0b7eaa114b50e97455d8dd"
OASF_DIGEST = "d2dfb40d12e0e71c2aed250cd0114ec003c63cc4a977ca4e015d186d83e27c2a"


class SchemaCheckError(ValueError):
    """A fixed diagnostic which does not include record content."""


def _object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise SchemaCheckError("JSON must not contain duplicate keys.")
        result[key] = value
    return result


def _constant(_value):
    raise SchemaCheckError("JSON must not contain non-finite numbers.")


def _number(value):
    result = float(value)
    if not math.isfinite(result):
        raise SchemaCheckError("JSON must not contain non-finite numbers.")
    return result


def _json_value(value):
    """Require JSON values for direct callers as well as file inputs."""
    if isinstance(value, dict):
        if not all(isinstance(key, str) for key in value):
            raise SchemaCheckError("JSON object keys must be strings.")
        for child in value.values():
            _json_value(child)
    elif isinstance(value, list):
        for child in value:
            _json_value(child)
    elif isinstance(value, float):
        if not math.isfinite(value):
            raise SchemaCheckError("JSON must not contain non-finite numbers.")
    elif value is not None and not isinstance(value, (str, int, bool)):
        raise SchemaCheckError("A public record contains a non-JSON value.")


def load_json(data):
    """Load one JSON object without displaying malformed input on failure."""
    try:
        result = json.loads(data, object_pairs_hook=_object,
                            parse_constant=_constant, parse_float=_number)
    except SchemaCheckError:
        raise
    except (UnicodeDecodeError, ValueError, RecursionError):
        raise SchemaCheckError("A local file is not valid JSON.") from None
    if not isinstance(result, dict):
        raise SchemaCheckError("Each local file must contain a JSON object.")
    return result


def _require(record, fields):
    for field in fields:
        if field not in record:
            raise SchemaCheckError("An A2A discovery object lacks a required field.")
        value = record[field]
        if value is None or isinstance(value, str) and not value.strip():
            raise SchemaCheckError("An A2A required field is empty.")
        if isinstance(value, list) and not value:
            raise SchemaCheckError("An A2A required list is empty.")


def _a2a_required(card):
    _require(card, (
        "name", "description", "version", "supportedInterfaces", "capabilities",
        "defaultInputModes", "defaultOutputModes", "skills",
    ))
    for interface in card["supportedInterfaces"]:
        _require(interface, ("url", "protocolBinding", "protocolVersion"))
    for skill in card["skills"]:
        _require(skill, ("id", "name", "description", "tags"))
    if "provider" in card:
        _require(card["provider"], ("url", "organization"))
    for signature in card.get("signatures", []):
        _require(signature, ("protected", "signature"))

    # These are protocol descriptors only. They contain no credentials.
    security_fields = {
        "apiKeySecurityScheme": ("location", "name"),
        "httpAuthSecurityScheme": ("scheme",),
        "oauth2SecurityScheme": ("flows",),
        "openIdConnectSecurityScheme": ("openIdConnectUrl",),
        "mtlsSecurityScheme": (),
    }
    flow_fields = {
        "authorizationCode": ("authorizationUrl", "tokenUrl", "scopes"),
        "clientCredentials": ("tokenUrl", "scopes"),
        "deviceCode": ("deviceAuthorizationUrl", "tokenUrl", "scopes"),
        "implicit": (),
        "password": (),
    }
    for security in card.get("securitySchemes", {}).values():
        selected = security_fields.keys() & security.keys()
        if len(selected) != 1:
            raise SchemaCheckError("An A2A security scheme must select one scheme.")
        kind = selected.pop()
        _require(security[kind], security_fields[kind])
        if kind == "oauth2SecurityScheme":
            flows = security[kind]["flows"]
            selected_flow = flow_fields.keys() & flows.keys()
            if len(selected_flow) != 1:
                raise SchemaCheckError("An A2A OAuth descriptor must select one flow.")
            flow = selected_flow.pop()
            _require(flows[flow], flow_fields[flow])


def check(a2a_bundle, oasf_schema, agent_card, oasf_record):
    """Validate public objects using exact upstream bytes and local references."""
    try:
        _json_value(agent_card)
        _json_value(oasf_record)
    except RecursionError:
        raise SchemaCheckError("A public record has unsupported JSON nesting.") from None
    if sha256(a2a_bundle).hexdigest() != A2A_DIGEST:
        raise SchemaCheckError("Use the pinned, unmodified A2A v1.0.1 schema bundle.")
    if sha256(oasf_schema).hexdigest() != OASF_DIGEST:
        raise SchemaCheckError("Use the pinned, unmodified OASF 1.1.0 record schema.")
    definitions = load_json(a2a_bundle)["definitions"]
    registry = Registry()
    for title, schema in definitions.items():
        namespace = "google.protobuf" if title in ("Struct", "Value", "Timestamp") else "lf.a2a.v1"
        uri = f"{namespace}.{title.replace(' ', '')}.jsonschema.json"
        registry = registry.with_resource(uri, Resource.from_contents(schema))
    try:
        Draft202012Validator(definitions["Agent Card"], registry=registry).validate(agent_card)
    except ValidationError:
        raise SchemaCheckError("The public Agent Card failed the pinned A2A schema check.") from None
    _a2a_required(agent_card)

    oasf = load_json(oasf_schema)
    try:
        # The official record schema is self-contained. Registry has no retriever.
        Draft7Validator(oasf, registry=Registry(), format_checker=FormatChecker()).validate(oasf_record)
    except ValidationError:
        raise SchemaCheckError("The public OASF record failed the pinned schema check.") from None
    if oasf_record["schema_version"] != "1.1.0":
        raise SchemaCheckError("The public OASF record must declare schema_version 1.1.0.")


class _Parser(argparse.ArgumentParser):
    def error(self, _message):
        raise SchemaCheckError("Invalid command-line arguments.")


def main():
    parser = _Parser(description=__doc__)
    parser.add_argument("a2a_schema", type=Path)
    parser.add_argument("oasf_schema", type=Path)
    parser.add_argument("--agent-card", type=Path, default=HERE / "examples" / "agent-card.json")
    parser.add_argument("--oasf-record", type=Path, default=HERE / "examples" / "oasf-record.json")
    try:
        args = parser.parse_args()
        check(
            args.a2a_schema.read_bytes(),
            args.oasf_schema.read_bytes(),
            load_json(args.agent_card.read_bytes()),
            load_json(args.oasf_record.read_bytes()),
        )
    except OSError:
        parser.exit(1, "Could not read a local schema or public example file.\n")
    except SchemaCheckError as exc:
        parser.exit(1, f"{exc}\n")
    print("Public Agent Card matched the A2A v1.0.1 generated schema and required discovery fields.")
    print("Public OASF record matched the OASF 1.1.0 record schema and declared version.")


if __name__ == "__main__":
    main()
