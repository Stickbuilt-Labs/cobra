"""Focused checks for declaration shape, lifecycle evidence and change review."""

from copy import deepcopy
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from validate import InputError, SCHEMA, changes, load, validate
from jsonschema import Draft202012Validator


HERE = Path(__file__).resolve().parent
TEMPLATE = HERE.parent / "templates" / "agent-manifest.json"


def configured(state="configured"):
    manifest = load(TEMPLATE)
    manifest["lifecycle_state"] = state
    for field in ("accountable_authority_ref", "escalation_ref", "native_configuration_ref",
                  "configuration_revision", "approval_ref"):
        manifest[field] = "synthetic-" + field
    manifest["domain_assignments"][0]["governance_revision"] = "charter@4"
    if state in ("verified", "active"):
        manifest["acceptance_receipt_ref"] = "receipt@2"
    return manifest


class ManifestValidationTests(unittest.TestCase):
    def test_existing_template_and_schema(self):
        Draft202012Validator.check_schema(SCHEMA)
        manifest = load(TEMPLATE)
        original = deepcopy(manifest)
        result = validate(manifest)
        self.assertTrue(result["valid"])
        self.assertEqual(result["authorization"], "not_checked")
        self.assertEqual({row["path"] for row in result["pending"]}, {
            "/accountable_authority_ref", "/escalation_ref", "/native_configuration_ref",
            "/configuration_revision", "/approval_ref", "/acceptance_receipt_ref",
            "/domain_assignments/0/governance_revision"
        })
        self.assertEqual(manifest, original)

    def test_unknown_fields_versions_and_types(self):
        for field, value in (("unexpected", "private-value"), ("schema_version", 2),
                             ("schema_version", True), ("agent_id", " \n\t"),
                             ("persistence", "temporary"), ("model_preferences", []),
                             ("requested_capability_packages", "package"),
                             ("lifecycle_state", "approved")):
            with self.subTest(field=field, value=value):
                manifest = load(TEMPLATE)
                manifest[field] = value
                result = validate(manifest)
                self.assertFalse(result["valid"])
                self.assertNotIn("private-value", json.dumps(result))
                self.assertTrue(all(set(row) == {"code", "path"} for row in result["issues"]))

    def test_no_implicit_fields_or_empty_assignments(self):
        manifest = load(TEMPLATE)
        del manifest["approval_ref"]
        self.assertIn({"code": "schema.required", "path": "/approval_ref"}, validate(manifest)["issues"])
        for assignments in ([], [{"domain_id": "domain"}], None):
            manifest = load(TEMPLATE)
            manifest["domain_assignments"] = assignments
            self.assertFalse(validate(manifest)["valid"])

    def test_domain_fields_are_checked(self):
        for field, value in (("roles", []), ("roles", ["Reviewer", "Reviewer"]),
                             ("governance_refs", []), ("governance_revision", "  "),
                             ("unchecked", "private-value")):
            with self.subTest(field=field):
                manifest = load(TEMPLATE)
                manifest["domain_assignments"][0][field] = value
                self.assertFalse(validate(manifest)["valid"])

    def test_duplicate_domains_and_separate_domains(self):
        manifest = load(TEMPLATE)
        second = deepcopy(manifest["domain_assignments"][0])
        second["roles"] = ["Domain Secondary"]
        manifest["domain_assignments"].append(second)
        result = validate(manifest)
        self.assertIn({"code": "duplicate_domain", "path": "/domain_assignments/1/domain_id"}, result["issues"])
        self.assertFalse(result["valid"])
        second["domain_id"] = "another-domain"
        self.assertTrue(validate(manifest)["valid"])

    def test_leadership_roles_include_root_variants(self):
        for primary in ("Domain Primary", "Root Domain Primary", "Root Primary"):
            for secondary in ("Domain Secondary", "Root Domain Secondary", "Root Secondary"):
                with self.subTest(primary=primary, secondary=secondary):
                    manifest = load(TEMPLATE)
                    manifest["domain_assignments"][0]["roles"] = [primary, secondary]
                    self.assertIn({"code": "leadership_conflict", "path": "/domain_assignments/0/roles"}, validate(manifest)["issues"])
        manifest["domain_assignments"][0]["roles"] = [" domain  PRIMARY ", "root domain secondary"]
        self.assertFalse(validate(manifest)["valid"])
        manifest["domain_assignments"][0]["roles"] = ["Inventory reviewer", "Purchasing specialist"]
        self.assertTrue(validate(manifest)["valid"])

    def test_lifecycle_requires_references_in_schema(self):
        fields = ("accountable_authority_ref", "escalation_ref", "native_configuration_ref",
                  "configuration_revision", "approval_ref")
        for state in ("configured", "verified", "active"):
            with self.subTest(state=state):
                manifest = configured(state)
                self.assertTrue(validate(manifest)["valid"])
                for field in fields:
                    missing = deepcopy(manifest)
                    missing[field] = None
                    self.assertFalse(validate(missing)["valid"])
                    self.assertTrue(list(Draft202012Validator(SCHEMA).iter_errors(missing)))
                manifest["domain_assignments"][0]["governance_revision"] = None
                self.assertFalse(validate(manifest)["valid"])
        for state in ("verified", "active"):
            manifest = configured(state)
            manifest["acceptance_receipt_ref"] = None
            self.assertFalse(validate(manifest)["valid"])
        result = validate(configured())
        self.assertEqual(result["pending"], [{"code": "pending_reference", "path": "/acceptance_receipt_ref"}])

    def test_archetype_and_template_selection_are_optional(self):
        for state in ("proposed", "configured", "verified", "active"):
            with self.subTest(state=state):
                manifest = load(TEMPLATE) if state == "proposed" else configured(state)
                manifest["archetype_ref"] = None
                manifest["template_ref"] = None
                result = validate(manifest)
                self.assertTrue(result["valid"])
                self.assertNotIn("/archetype_ref", {row["path"] for row in result["pending"]})
                self.assertNotIn("/template_ref", {row["path"] for row in result["pending"]})

    def test_suspension_and_retirement_preserve_incomplete_history(self):
        for state in ("suspended", "retired"):
            manifest = load(TEMPLATE)
            manifest["lifecycle_state"] = state
            result = validate(manifest)
            self.assertTrue(result["valid"])
            self.assertEqual(result["pending"], [])

    def test_requests_and_grants_have_independent_shapes(self):
        manifest = configured("active")
        manifest["requested_capability_packages"] = ["package@3"]
        manifest["approved_capability_refs"] = ["individual-skill@7"]
        manifest["approved_permission_refs"] = ["scope:read-only"]
        manifest["model_preferences"] = {"harness": {"model": "synthetic", "fallback": False}}
        result = validate(manifest)
        self.assertTrue(result["valid"])
        self.assertEqual(result["authorization"], "not_checked")
        manifest["approved_capability_refs"] = []
        manifest["approved_permission_refs"] = []
        self.assertTrue(validate(manifest)["valid"])

    def test_changes_preserve_identity_and_flag_material_review(self):
        old = configured("active")
        new = deepcopy(old)
        new["display_name"] = "Renamed"
        new["$schema"] = "opaque-schema-reference"
        self.assertEqual(changes(old, new), {
            "fields": ["$schema", "display_name"], "material": [], "identity_changed": False
        })
        new["model_preferences"] = {"model": "replacement"}
        new["approval_ref"] = "new-review-reference"
        self.assertEqual(changes(old, new)["material"], ["approval_ref", "model_preferences"])
        self.assertFalse(changes(old, new)["identity_changed"])
        new["agent_id"] = "another-agent"
        self.assertTrue(changes(old, new)["identity_changed"])
        self.assertEqual(old["lifecycle_state"], "active")
        self.assertEqual(new["lifecycle_state"], "active")
        old["model_preferences"], new["model_preferences"] = {"value": True}, {"value": 1}
        self.assertIn("model_preferences", changes(old, new)["material"])
        self.assertEqual(changes(old, dict(reversed(list(old.items()))))["fields"], [])

    def test_strict_loader(self):
        bad = ('{"x":1,"x":2}', '{"nested":{"x":1,"x":2}}',
               '{"x":NaN}', '{"x":Infinity}', '{"x":-Infinity}', '{"x":1e400}',
               '[]', '{', '{"x":1} {}')
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "input.json"
            for raw in bad:
                with self.subTest(raw=raw):
                    path.write_text(raw, encoding="utf-8")
                    with self.assertRaises(InputError):
                        load(path)
            path.write_text('{"x":1.25}', encoding="utf-8")
            self.assertEqual(load(path), {"x": 1.25})
        manifest = load(TEMPLATE)
        manifest["model_preferences"] = {"value": float("nan")}
        self.assertFalse(validate(manifest)["valid"])

    def test_cli_reports_comparison_and_safe_errors(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "manifest.json"
            old_path = Path(directory) / "old.json"
            old = configured("active")
            old_path.write_text(json.dumps(old), encoding="utf-8")
            new = deepcopy(old)
            new["display_name"] = "Changed display"
            path.write_text(json.dumps(new), encoding="utf-8")
            def invoke(*extra):
                completed = subprocess.run([sys.executable, "-B", str(HERE / "validate.py"), str(path), *extra],
                                           text=True, capture_output=True, check=False)
                self.assertEqual(completed.stderr, "")
                return completed.returncode, json.loads(completed.stdout)
            code, report = invoke("--compare", str(old_path))
            self.assertEqual(code, 0)
            self.assertEqual(report["comparison"]["fields"], ["display_name"])
            self.assertFalse(report["comparison"]["identity_changed"])
            new["approval_ref"] = None
            path.write_text(json.dumps(new), encoding="utf-8")
            code, report = invoke()
            self.assertEqual(code, 1)
            self.assertFalse(report["valid"])
            path.write_text('{"private":"sensitive-value","private":0}', encoding="utf-8")
            code, report = invoke()
            self.assertEqual(code, 2)
            self.assertNotIn("sensitive-value", json.dumps(report))
            self.assertEqual(report["issues"], [{"code": "input_error", "path": ""}])


if __name__ == "__main__":
    unittest.main()
