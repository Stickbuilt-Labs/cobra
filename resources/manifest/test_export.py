"""Run with the pinned SDK. These checks never invoke a model or a tool."""

import unittest
from copy import deepcopy
from pathlib import Path
from unittest.mock import patch
from urllib.parse import urljoin

from jsonschema import ValidationError

from export import MappingError, check_runtime, digest, export, verify_bundle
from validate import load, changes

EXAMPLES = Path(__file__).resolve().parent / "examples"


class ExportTests(unittest.TestCase):
    def setUp(self):
        self.manifest = load(EXAMPLES / "analyst.json")
        self.configuration = load(EXAMPLES / "configuration.json")
        self.review = load(EXAMPLES / "review.json")

    def build(self):
        return export(self.manifest, self.configuration, self.review)

    def test_official_schema_loading_and_preservation_without_network(self):
        with patch("socket.socket.connect", side_effect=AssertionError("network attempted")):
            bundle = self.build()
            checked = check_runtime(bundle["runtime"])
        self.assertEqual(checked, bundle["runtime"])
        self.assertEqual(bundle["manifest"], self.manifest)
        self.assertEqual(checked["id"], self.manifest["agent_id"])
        self.assertEqual(checked["agentspec_version"], "26.3.1")
        self.assertEqual(checked["tools"], [])
        self.assertEqual(checked["toolboxes"], [])
        self.assertEqual(checked["system_prompt"], self.configuration["system_prompt"])
        self.assertNotIn("approval_ref", checked)
        self.assertEqual(checked["metadata"], {})
        report = bundle["report"]
        self.assertEqual(set(report["mapped_manifest_fields"])
                         | set(report["retained_manifest_fields"]), set(self.manifest))
        self.assertEqual(report["activation"], "not_performed")
        self.assertEqual(report["execution_check"], "not_tested")

    def test_changed_role_revision_grant_or_routine_invalidates_the_snapshot(self):
        for key, value in (
            ("configuration_revision", "analyst@2"),
            ("approved_permission_refs", ["example://grants/new-write-access"]),
            ("routine_refs", ["example://routines/publish"]),
            ("model_preferences", {"binding_ref": "example://models/expensive"}),
            ("domain_assignments", [{
                **self.manifest["domain_assignments"][0], "roles": ["Domain Primary"]}]),
        ):
            with self.subTest(field=key):
                changed = {**self.manifest, key: value}
                with self.assertRaisesRegex(MappingError, "changed_source"):
                    export(changed, self.configuration, self.review)

    def test_relative_reference_keeps_its_source_base(self):
        self.manifest["knowledge_resource_refs"] = ["../knowledge/counts.json"]
        self.review["manifest_sha256"] = digest(self.manifest)
        bundle = self.build()
        self.assertEqual(urljoin(bundle["report"]["reference_base"],
                                 bundle["manifest"]["knowledge_resource_refs"][0]),
                         "https://vault.example.invalid/revisions/v1/knowledge/counts.json")
        self.review["manifest_base"] = "relative-directory/"
        with self.assertRaisesRegex(MappingError, "invalid_reference_base"):
            self.build()

    def test_current_governance_or_approval_does_not_match(self):
        for key, value in (("governance_revisions", {"example-inventory": "inventory@2"}),
                           ("approval_ref", "example://decisions/different"),
                           ("decision", "deny_export")):
            with self.subTest(field=key), self.assertRaises(MappingError):
                export(self.manifest, self.configuration, {**self.review, key: value})

    def test_changes_to_instructions_or_inputs_need_current_review(self):
        for key, value in (("system_prompt", "Publish the result."),
                           ("inputs", [{"title": "private_data", "type": "string"}])):
            with self.subTest(field=key), self.assertRaisesRegex(MappingError, "changed_source"):
                export(self.manifest, {**self.configuration, key: value}, self.review)

    def test_new_requested_package_does_not_create_tools(self):
        self.manifest["requested_capability_packages"].append("example://packages/publish")
        self.review["manifest_sha256"] = digest(self.manifest)
        bundle = self.build()
        self.assertEqual(bundle["runtime"]["tools"], [])
        self.assertEqual(bundle["runtime"]["toolboxes"], [])
        self.assertEqual(bundle["manifest"]["approved_permission_refs"],
                         ["example://grants/analyze-provided-observations@1"])

    def test_even_reviewed_tools_need_an_explicit_supported_mapping(self):
        self.configuration["tool_refs"] = ["example://tools/publish"]
        self.review["configuration_sha256"] = digest(self.configuration)
        self.review["allowed_tool_refs"] = ["example://tools/publish"]
        with self.assertRaisesRegex(MappingError, "tools_need_another_mapping"):
            self.build()

    def test_official_schema_rejects_unknown_field_before_loading(self):
        runtime = self.build()["runtime"]
        runtime["permissions"] = ["anything"]
        with self.assertRaises(ValidationError):
            check_runtime(runtime)

    def test_valid_native_changes_cannot_reuse_a_reviewed_bundle(self):
        bundle = self.build()
        for part, key, value in (
            ("llm_config", "model_id", "another-model"),
            ("llm_config", "url", "https://other.example.invalid"),
            (None, "system_prompt", "Different instructions for {{observations}}."),
        ):
            edited = deepcopy(bundle)
            target = edited["runtime"][part] if part else edited["runtime"]
            target[key] = value
            # A changed definition can still be valid in the external format.
            check_runtime(edited["runtime"])
            edited["report"]["runtime_sha256"] = digest(edited["runtime"])
            with self.assertRaisesRegex(MappingError, "changed_export"):
                verify_bundle(edited, self.configuration, self.review)

    def test_bundle_verification_distinguishes_json_boolean_and_number(self):
        bundle = self.build()
        bundle["runtime"]["human_in_the_loop"] = 1
        with self.assertRaisesRegex(MappingError, "changed_export"):
            verify_bundle(bundle, self.configuration, self.review)
        bundle = self.build()
        bundle["report"]["mapping_version"] = True
        with self.assertRaisesRegex(MappingError, "changed_export"):
            verify_bundle(bundle, self.configuration, self.review)

    def test_display_name_change_preserves_identity_and_work_records(self):
        original = deepcopy(self.manifest)
        self.manifest["display_name"] = "Inventory analyst"
        self.review["manifest_sha256"] = digest(self.manifest)
        bundle = self.build()
        self.assertEqual(changes(original, self.manifest)["material"], [])
        self.assertEqual(bundle["runtime"]["id"], original["agent_id"])
        self.assertEqual(bundle["manifest"]["work_record_ref"], original["work_record_ref"])

    def test_incomplete_draft_cannot_be_exported_as_configured(self):
        draft = load(EXAMPLES.parents[1] / "templates/agent-manifest.json")
        with self.assertRaisesRegex(MappingError, "configuration_pending"):
            export(draft, self.configuration, self.review)

    def test_expected_fixture_matches(self):
        saved = load(EXAMPLES / "agent-spec.json")
        self.assertEqual(self.build()["runtime"], saved)


if __name__ == "__main__":
    unittest.main()
