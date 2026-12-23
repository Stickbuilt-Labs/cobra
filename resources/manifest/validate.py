"""Validate a declaration without resolving references or authorizing execution."""

import argparse
import json
import math
from pathlib import Path

from jsonschema import Draft202012Validator


class InputError(ValueError):
    """Unreadable input or a value outside strict JSON. No private values retained."""


def _pairs(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise InputError("invalid_json")
        result[key] = value
    return result


def _constant(_value):
    raise InputError("invalid_json")


def _float(value):
    number = float(value)
    if not math.isfinite(number):
        raise InputError("invalid_json")
    return number


def load(path):
    """Read one JSON object. Reject duplicate keys, nonfinite numbers and bad input."""
    try:
        record = json.loads(Path(path).read_text(encoding="utf-8"),
                            object_pairs_hook=_pairs, parse_constant=_constant,
                            parse_float=_float)
    except (OSError, UnicodeError, ValueError, RecursionError):
        raise InputError("invalid_input") from None
    if not isinstance(record, dict):
        raise InputError("invalid_input")
    return record


SCHEMA = load(Path(__file__).with_name("agent.schema.json"))
VALIDATOR = Draft202012Validator(SCHEMA)
CONFIGURED_REFS = (
    "accountable_authority_ref", "escalation_ref", "native_configuration_ref",
    "configuration_revision", "approval_ref"
)
PRIMARY_ROLES = {"domain primary", "root domain primary", "root primary"}
SECONDARY_ROLES = {"domain secondary", "root domain secondary", "root secondary"}


def _pointer(parts):
    return "".join("/" + str(part).replace("~", "~0").replace("/", "~1") for part in parts)


def _report(issues, pending=()):
    def rows(items):
        return [{"code": code, "path": path} for code, path in sorted(set(items))]
    return {"valid": not issues, "issues": rows(issues), "pending": rows(pending),
            "authorization": "not_checked"}


def validate(manifest):
    """Return valid, issues, pending and authorization. Issue rows contain code/path only."""
    try:
        # Also reject nonfinite values supplied directly by a Python caller.
        json.dumps(manifest, allow_nan=False)
    except (TypeError, ValueError, OverflowError, RecursionError):
        return _report([("json_value", "")])
    issues = []
    for error in VALIDATOR.iter_errors(manifest):
        path = list(error.absolute_path)
        if error.validator == "required" and isinstance(error.instance, dict):
            for field in error.validator_value:
                if field not in error.instance:
                    issues.append(("schema.required", _pointer(path + [field])))
        else:
            # No schema message or instance value is included in a diagnostic.
            issues.append(("schema." + error.validator, _pointer(path)))
    if not isinstance(manifest, dict):
        return _report(issues)

    pending = []
    state = manifest.get("lifecycle_state")
    if state == "proposed":
        for field in CONFIGURED_REFS:
            if field in manifest and manifest[field] is None:
                pending.append(("pending_reference", _pointer([field])))
    if state in ("proposed", "configured") and manifest.get("acceptance_receipt_ref", 0) is None:
        pending.append(("pending_reference", "/acceptance_receipt_ref"))

    domains = manifest.get("domain_assignments", [])
    seen = {}
    for index, domain in enumerate(domains if isinstance(domains, list) else []):
        if not isinstance(domain, dict):
            continue
        path = ["domain_assignments", index]
        if state == "proposed" and domain.get("governance_revision", 0) is None:
            pending.append(("pending_reference", _pointer(path + ["governance_revision"])))
        domain_id, roles = domain.get("domain_id"), domain.get("roles")
        if not isinstance(domain_id, str) or not isinstance(roles, list):
            continue
        if domain_id in seen:
            issues.append(("duplicate_domain", _pointer(path + ["domain_id"])))
        assigned = seen.setdefault(domain_id, set())
        assigned.update(" ".join(role.casefold().split()) for role in roles if isinstance(role, str))
        if assigned & PRIMARY_ROLES and assigned & SECONDARY_ROLES:
            issues.append(("leadership_conflict", _pointer(path + ["roles"])))
    return _report(issues, pending)


def changes(old, new):
    """Compare valid records without deciding authority or changing either lifecycle."""
    def normalized(value):
        return json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False)
    fields = sorted(field for field in old.keys() | new.keys()
                    if field not in old or field not in new
                    or normalized(old[field]) != normalized(new[field]))
    return {"fields": fields,
            "material": [field for field in fields if field not in ("$schema", "display_name")],
            "identity_changed": "agent_id" in fields}


class _Parser(argparse.ArgumentParser):
    def error(self, _message):
        raise InputError("invalid_arguments")


def main(argv=None):
    parser = _Parser(description=__doc__)
    parser.add_argument("path", help="Manifest JSON file")
    parser.add_argument("--compare", metavar="OLD", help="Compare with a previous manifest")
    try:
        args = parser.parse_args(argv)
        manifest = load(args.path)
        report = validate(manifest)
        if args.compare:
            previous = load(args.compare)
            checked = validate(previous)
            if not checked["valid"]:
                report["valid"] = False
                report["issues"].extend({"code": "comparison." + row["code"], "path": row["path"]}
                                        for row in checked["issues"])
            elif report["valid"]:
                report["comparison"] = changes(previous, manifest)
        code = 0 if report["valid"] else 1
    except InputError:
        report, code = _report([("input_error", "")]), 2
    print(json.dumps(report, sort_keys=True))
    return code


if __name__ == "__main__":
    raise SystemExit(main())
