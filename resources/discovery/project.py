"""Prepare reviewed public discovery documents locally. Never publish or activate."""

import argparse
from copy import deepcopy
from datetime import datetime, timezone
from hashlib import sha256
import importlib.util
import json
from pathlib import Path
import re
from urllib.parse import urlsplit

from jsonschema import Draft202012Validator

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location(
    "cobra_discovery_manifest", HERE.parent / "manifest" / "validate.py")
manifest_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(manifest_module)
load = manifest_module.load
InputError = manifest_module.InputError
DESCRIPTOR = Draft202012Validator(load(HERE / "descriptor.schema.json"))
REVIEW = Draft202012Validator(load(HERE / "review.schema.json"))

# Deliberately small, reviewed vocabulary from OASF schema 1.1.0. Adding a code
# needs a source check and a reviewed mapping, not a guess from a domain name.
SKILLS = {10302: "language_processing/language_generation/summarization"}
DOMAINS = {2002: "retail_and_ecommerce/inventory_management"}
FORMATS = {"agent_card", "oasf_record"}
TIME = re.compile(
    r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:Z|[+-](?:[01]\d|2[0-3]):[0-5]\d)$")


class DiscoveryError(ValueError):
    """A controlled diagnostic code that contains no supplied values."""


def require(condition, code):
    if not condition:
        raise DiscoveryError(code)


def digest(value):
    try:
        encoded = json.dumps(value, sort_keys=True, separators=(",", ":"),
                             allow_nan=False).encode("utf-8")
    except (ValueError, TypeError, OverflowError, RecursionError, UnicodeError):
        raise DiscoveryError("invalid_json_value") from None
    return sha256(encoded).hexdigest()


def _schema(validator, value, code):
    digest(value)
    require(validator.is_valid(value), code)


def _time(value):
    require(isinstance(value, str) and TIME.fullmatch(value) is not None,
            "invalid_time")
    try:
        result = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        raise DiscoveryError("invalid_time") from None
    require(result.tzinfo is not None and result.utcoffset() is not None, "invalid_time")
    return result


def _https(value):
    """Reject credential-bearing or ambiguous URLs without resolving any host."""
    require(isinstance(value, str) and not any(ch.isspace() or ord(ch) < 32 for ch in value),
            "invalid_public_url")
    try:
        parsed = urlsplit(value)
        port = parsed.port
    except ValueError:
        raise DiscoveryError("invalid_public_url") from None
    require(parsed.scheme == "https" and bool(parsed.hostname)
            and parsed.username is None and parsed.password is None
            and not parsed.query and not parsed.fragment and "\\" not in value
            and port in (None, 443), "invalid_public_url")


def _taxonomy(value, vocabulary):
    require(vocabulary.get(value["id"]) == value["name"], "unsupported_taxonomy")


def render(descriptor):
    """Build an unapproved candidate for inspection. This function grants nothing."""
    _schema(DESCRIPTOR, descriptor, "invalid_descriptor")
    _https(descriptor["endpoint"])
    _https(descriptor["oasf_name"])
    _time(descriptor["created_at"])
    ids = [skill["id"] for skill in descriptor["skills"]]
    require(len(ids) == len(set(ids)), "duplicate_skill_id")
    for skill in descriptor["skills"]:
        _taxonomy(skill["oasf_skill"], SKILLS)
    for domain in descriptor["domains"]:
        _taxonomy(domain, DOMAINS)
    card = {
        "name": descriptor["public_name"],
        "description": descriptor["description"],
        "version": descriptor["version"],
        "supportedInterfaces": [{"url": descriptor["endpoint"],
                                 "protocolBinding": "JSONRPC", "protocolVersion": "1.0"}],
        "capabilities": {},
        "defaultInputModes": deepcopy(descriptor["input_modes"]),
        "defaultOutputModes": deepcopy(descriptor["output_modes"]),
        "securitySchemes": {"bearer": {"httpAuthSecurityScheme": {"scheme": "Bearer"}}},
        "securityRequirements": [{"schemes": {"bearer": {"list": []}}}],
        "skills": [{key: deepcopy(skill[key]) for key in ("id", "name", "description", "tags")}
                   for skill in descriptor["skills"]],
    }
    # Several public abilities may use one taxonomy code. Preserve order while
    # avoiding duplicate taxonomy entries in the discovery record.
    oasf_skills = {skill["oasf_skill"]["id"]: deepcopy(skill["oasf_skill"])
                   for skill in descriptor["skills"]}
    record = {
        "name": descriptor["oasf_name"], "version": descriptor["version"],
        "schema_version": "1.1.0", "description": descriptor["description"],
        "authors": deepcopy(descriptor["authors"]), "created_at": descriptor["created_at"],
        "skills": list(oasf_skills.values()), "domains": deepcopy(descriptor["domains"]),
    }
    return {"agent_card": card, "oasf_record": record}


def _strings(value):
    if isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        for child in value.values():
            yield from _strings(child)
    elif isinstance(value, list):
        for child in value:
            yield from _strings(child)


def _check_disclosure(projection, manifest, review):
    # This catches copied known identifiers and references. It is not a general
    # secret detector; authorized review must inspect every public text field.
    protected = [value for key, value in manifest.items()
                 if key.endswith(("_ref", "_refs")) or key in (
                     "agent_id", "requested_capability_packages", "model_preferences")]
    protected += [domain["domain_id"] for domain in manifest["domain_assignments"]]
    protected += [domain["governance_refs"] for domain in manifest["domain_assignments"]]
    protected += [domain["governance_revision"] for domain in manifest["domain_assignments"]]
    protected += [review["reviewer_ref"], review["approval_ref"],
                  review["publication"]["approval_ref"]]
    public = list(_strings(projection))
    for private in _strings(protected):
        require(not any(private == value or (len(private) >= 8 and private in value)
                        for value in public), "private_reference_in_projection")


def project(manifest, descriptor, review, *, now=None):
    """Check a host-supplied review snapshot and return only public documents."""
    require(manifest_module.validate(manifest)["valid"], "invalid_manifest")
    require(manifest["lifecycle_state"] in ("configured", "verified", "active"),
            "agent_not_available_for_projection")
    _schema(REVIEW, review, "invalid_review")
    require(review["decision"] == "allow_projection" and review["audience"] == "public",
            "projection_not_approved")
    current = datetime.now(timezone.utc) if now is None else now
    require(isinstance(current, datetime) and current.tzinfo is not None
            and current.utcoffset() is not None, "invalid_clock")
    start, end = _time(review["valid_from"]), _time(review["expires_at"])
    require(start < end, "invalid_review_interval")
    require(start <= current < end, "review_not_current")
    require(review["manifest_sha256"] == digest(manifest)
            and review["descriptor_sha256"] == digest(descriptor), "changed_source")
    require(review["governance_revisions"] == {
        domain["domain_id"]: domain["governance_revision"]
        for domain in manifest["domain_assignments"]}, "changed_governance")
    projection = render(descriptor)
    bindings = review["capability_bindings"]
    ids = [binding["skill_id"] for binding in bindings]
    require(len(ids) == len(set(ids))
            and set(ids) == {skill["id"] for skill in descriptor["skills"]},
            "incomplete_capability_mapping")
    require(all(binding["capability_ref"] in manifest["approved_capability_refs"]
                for binding in bindings), "capability_not_approved")
    require(review["output_sha256"] == {key: digest(value) for key, value in projection.items()},
            "changed_projection")
    _check_disclosure(projection, manifest, review)
    publication = review["publication"]
    if publication["decision"] == "not_requested":
        require(publication["approval_ref"] is None and not publication["targets"],
                "inconsistent_publication_review")
    else:
        require(bool(publication["approval_ref"]) and bool(publication["targets"]),
                "incomplete_publication_review")
        for target in publication["targets"]:
            _https(target["url"])
    return projection


def verify_projection(projection, manifest, descriptor, review, *, now=None):
    expected = project(manifest, descriptor, review, now=now)
    require(digest(projection) == digest(expected), "changed_projection")
    return {"projection_check": "matched_reviewed_sources", "publication": "not_performed",
            "activation": "not_performed", "authority_authentication": "requires_trusted_host"}


def check_publication(projection, manifest, descriptor, review, *, target, now=None):
    """Check exact publication scope locally, without making a publication request."""
    result = verify_projection(projection, manifest, descriptor, review, now=now)
    require(isinstance(target, dict) and set(target) == {"format", "url"}
            and isinstance(target["format"], str)
            and target["format"] in FORMATS, "invalid_publication_target")
    _https(target["url"])
    publication = review["publication"]
    require(publication["decision"] == "allow_publication"
            and publication["approval_ref"] is not None, "publication_not_approved")
    require(target in publication["targets"], "publication_target_not_approved")
    result["publication_check"] = "matched_reviewed_target"
    return result


class _Parser(argparse.ArgumentParser):
    def error(self, _message):
        raise InputError("invalid_arguments")


def main(argv=None):
    parser = _Parser(description=__doc__)
    parser.add_argument("manifest", nargs="?", type=Path,
                        default=HERE.parent / "manifest/examples/analyst.json")
    parser.add_argument("descriptor", nargs="?", type=Path, default=HERE / "examples/descriptor.json")
    parser.add_argument("review", nargs="?", type=Path, default=HERE / "examples/review.json")
    parser.add_argument("--at", help="Explicit RFC3339 clock for a reproducible synthetic check")
    parser.add_argument("--format", choices=("bundle", "agent_card", "oasf_record"), default="bundle")
    checks = parser.add_mutually_exclusive_group()
    checks.add_argument("--check-projection", type=Path, help="Verify a saved public bundle")
    checks.add_argument("--check-publication", nargs=2, metavar=("FORMAT", "URL"),
                        help="Check publication scope locally; does not publish")
    try:
        args = parser.parse_args(argv)
        manifest, descriptor, review = load(args.manifest), load(args.descriptor), load(args.review)
        now = _time(args.at) if args.at else None
        projection = project(manifest, descriptor, review, now=now)
        if args.check_projection:
            result = verify_projection(load(args.check_projection), manifest, descriptor, review, now=now)
        elif args.check_publication:
            result = check_publication(projection, manifest, descriptor, review,
                                       target={"format": args.check_publication[0],
                                               "url": args.check_publication[1]}, now=now)
        else:
            result = projection if args.format == "bundle" else projection[args.format]
    except DiscoveryError as error:
        print(json.dumps({"error": str(error), "publication": "not_performed", "activation": "not_performed"}))
        return 1
    except (InputError, OSError, ValueError, TypeError, KeyError, RecursionError):
        print(json.dumps({"error": "invalid_input", "publication": "not_performed", "activation": "not_performed"}))
        return 2
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
