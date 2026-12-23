"""Export a reviewed, tool-free configuration using the pinned Agent Spec SDK."""

import argparse
from copy import deepcopy
from hashlib import sha256
from importlib.metadata import version
import json
from pathlib import Path
from urllib.parse import urlsplit

from jsonschema.exceptions import ValidationError as SchemaValidationError

from validate import load, validate

HERE = Path(__file__).resolve().parent
PIN = "26.3.1"
TARGET = "oracle-agent-spec/26.3.1"


class MappingError(ValueError):
    """A controlled error code without source values."""


def require(condition, code):
    if not condition:
        raise MappingError(code)


def digest(value):
    # This normalization rule is local to the reproducible example.
    data = json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False)
    return sha256(data.encode("utf-8")).hexdigest()


def text(value):
    return isinstance(value, str) and bool(value.strip())


def check_sources(manifest, configuration, review):
    require(validate(manifest)["valid"], "invalid_manifest")
    require(manifest["lifecycle_state"] in ("configured", "verified", "active"),
            "configuration_pending")
    require(isinstance(configuration, dict) and set(configuration) == {
        "configuration_ref", "configuration_revision", "system_prompt",
        "inputs", "outputs", "tool_refs"}, "unsupported_configuration")
    require(isinstance(review, dict) and set(review) == {
        "mapping_version", "decision", "reviewer_ref", "approval_ref",
        "manifest_sha256", "configuration_sha256", "governance_revisions",
        "model_binding", "allowed_tool_refs", "manifest_base"}, "unsupported_review")
    require(type(review["mapping_version"]) is int and review["mapping_version"] == 1
            and review["decision"] == "allow_export" and text(review["reviewer_ref"]),
            "export_not_reviewed")
    require(text(review["manifest_base"]), "missing_reference_base")
    origin = urlsplit(review["manifest_base"])
    require(bool(origin.scheme and origin.netloc) and origin.path.endswith("/"),
            "invalid_reference_base")
    require(review["manifest_sha256"] == digest(manifest)
            and review["configuration_sha256"] == digest(configuration), "changed_source")
    require(review["approval_ref"] == manifest["approval_ref"], "different_approval")
    require(review["governance_revisions"] == {
        item["domain_id"]: item["governance_revision"]
        for item in manifest["domain_assignments"]}, "changed_governance")
    require(configuration["configuration_ref"] == manifest["native_configuration_ref"]
            and configuration["configuration_revision"] == manifest["configuration_revision"],
            "different_configuration")
    require(configuration["tool_refs"] == [] and review["allowed_tool_refs"] == [],
            "tools_need_another_mapping")
    model = review["model_binding"]
    require(isinstance(model, dict) and set(model) == {"ref", "model_id", "url"}
            and all(text(value) for value in model.values()), "invalid_model_binding")
    require(manifest["model_preferences"] == {"binding_ref": model["ref"]},
            "unsupported_model_preference")
    require(text(configuration["system_prompt"]), "missing_instructions")
    for field in ("inputs", "outputs"):
        properties = configuration[field]
        require(isinstance(properties, list), "invalid_io")
        names = []
        for prop in properties:
            require(isinstance(prop, dict) and set(prop) == {"title", "type"}
                    and text(prop["title"]) and prop["type"] == "string", "unsupported_io")
            names.append(prop["title"])
        require(len(names) == len(set(names)), "duplicate_io")
    return model


def sdk():
    require(version("pyagentspec") == PIN, "unsupported_sdk_version")
    from pyagentspec.agent import Agent
    from pyagentspec.llms import OllamaConfig
    from pyagentspec.serialization import AgentSpecDeserializer, AgentSpecSerializer
    from pyagentspec.versioning import AgentSpecVersionEnum
    return Agent, OllamaConfig, AgentSpecDeserializer, AgentSpecSerializer, AgentSpecVersionEnum


def check_runtime(payload):
    """Check the full external definition before its official loader can omit fields."""
    from jsonschema import Draft202012Validator

    Agent, OllamaConfig, Deserializer, Serializer, Version = sdk()
    require(payload.get("agentspec_version") == PIN, "unsupported_target_version")
    schema = Agent.model_json_schema(mode="serialization", only_core_components=True)
    Draft202012Validator(schema).validate(payload)
    loaded = Deserializer(allowed_components=[Agent, OllamaConfig]).from_dict(payload)
    result = Serializer().to_dict(loaded, agentspec_version=Version.v26_3_1)
    require(digest(result) == digest(payload), "configuration_changed_on_load")
    return result


def export(manifest, configuration, review):
    model = check_sources(manifest, configuration, review)
    Agent, OllamaConfig, _, Serializer, Version = sdk()
    from pyagentspec.property import Property

    agent = Agent(
        id=manifest["agent_id"], name=manifest["display_name"],
        system_prompt=configuration["system_prompt"],
        inputs=[Property(json_schema=prop) for prop in configuration["inputs"]],
        outputs=[Property(json_schema=prop) for prop in configuration["outputs"]],
        llm_config=OllamaConfig(
            id=manifest["agent_id"] + "-model", name="Reviewed model binding",
            model_id=model["model_id"], url=model["url"],
        ),
        tools=[], toolboxes=[], transforms=[], human_in_the_loop=True,
    )
    runtime = Serializer().to_dict(agent, agentspec_version=Version.v26_3_1)
    check_runtime(runtime)
    mapped = {"agent_id": "Agent.id", "display_name": "Agent.name",
              "native_configuration_ref": "reviewed configuration input",
              "configuration_revision": "reviewed configuration input",
              "model_preferences": "reviewed llm_config binding"}
    report = {
        "mapping_version": 1, "target": TARGET,
        "source_manifest_sha256": digest(manifest),
        "reference_base": review["manifest_base"],
        "source_configuration_sha256": digest(configuration),
        "review_sha256": digest(review), "runtime_sha256": digest(runtime),
        "mapped_manifest_fields": mapped,
        "retained_manifest_fields": sorted(set(manifest) - set(mapped)),
        "external_controls": [
            "Resolve current governance, grants and approval validity.",
            "Bind the acting identity and select the approved model endpoint.",
            "Enforce budget and termination limits in the receiving harness.",
            "Preserve domain roles, dialogue, escalation and independent review.",
            "Provide scoped work and knowledge access and durable recovery.",
            "Verify applicable acceptance checks and authorize activation.",
        ],
        "configuration_check": "schema_and_sdk_roundtrip_passed",
        "execution_check": "not_tested",
        "activation": "not_performed",
    }
    # Preserve the source record alongside the runtime definition. Sharing this
    # bundle requires its own approved scope. References are never retrieved here.
    return {"manifest": deepcopy(manifest), "runtime": runtime, "report": report}


def verify_bundle(bundle, configuration, review):
    require(isinstance(bundle, dict) and set(bundle) == {"manifest", "runtime", "report"},
            "invalid_bundle")
    expected = export(bundle["manifest"], configuration, review)
    require(digest(bundle) == digest(expected), "changed_export")
    check_runtime(bundle["runtime"])
    return {"configuration_check": "matched_reviewed_export",
            "execution_check": "not_tested", "activation": "not_performed"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", nargs="?", type=Path, default=HERE / "examples/analyst.json")
    parser.add_argument("configuration", nargs="?", type=Path,
                        default=HERE / "examples/configuration.json")
    parser.add_argument("review", nargs="?", type=Path, default=HERE / "examples/review.json")
    parser.add_argument("--check-bundle", type=Path,
                        help="compare a saved export against the same reviewed sources")
    args = parser.parse_args()
    try:
        configuration, review = load(args.configuration), load(args.review)
        if args.check_bundle:
            bundle = load(args.check_bundle)
            require(digest(bundle.get("manifest")) == digest(load(args.manifest)), "different_manifest")
            result = verify_bundle(bundle, configuration, review)
        else:
            result = export(load(args.manifest), configuration, review)
    except MappingError as error:
        print(json.dumps({"error": str(error), "activation": "not_performed"}))
        return 1
    except ModuleNotFoundError:
        print(json.dumps({"error": "install_sdk_requirements", "activation": "not_performed"}))
        return 2
    except (OSError, ValueError, TypeError, KeyError, SchemaValidationError):
        print(json.dumps({"error": "invalid_input_or_definition", "activation": "not_performed"}))
        return 2
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
