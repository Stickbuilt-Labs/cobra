"""Synthetic checks for public disclosure, review drift and publication boundaries."""

from copy import deepcopy
from datetime import datetime, timezone
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from project import (
    DiscoveryError,
    check_publication,
    digest,
    load,
    project,
    render,
    verify_projection,
)


HERE = Path(__file__).resolve().parent
EXAMPLES = HERE / "examples"
MANIFEST = HERE.parent / "manifest" / "examples" / "analyst.json"
NOW = datetime(2026, 12, 14, 12, tzinfo=timezone.utc)
TARGET = {"format": "agent_card", "url": "https://agents.example.invalid/.well-known/agent-card.json"}


class DiscoveryTests(unittest.TestCase):
    def setUp(self):
        self.manifest = load(MANIFEST)
        self.descriptor = load(EXAMPLES / "descriptor.json")
        self.review = load(EXAMPLES / "review.json")

    def build(self):
        return project(self.manifest, self.descriptor, self.review, now=NOW)

    def reviewed_sources(self):
        """Model new trusted review inputs for a synthetic positive or negative case."""
        self.review["manifest_sha256"] = digest(self.manifest)
        self.review["descriptor_sha256"] = digest(self.descriptor)
        self.review["output_sha256"] = {
            key: digest(value) for key, value in render(self.descriptor).items()
        }

    def allow_publication(self):
        self.review["publication"] = {
            "decision": "allow_publication",
            "approval_ref": "example://decisions/publish-synthetic@1",
            "targets": [deepcopy(TARGET)],
        }

    def invoke(self, *arguments):
        completed = subprocess.run(
            [sys.executable, "-B", str(HERE / "project.py"), *map(str, arguments),
             "--at", "2026-12-14T12:00:00Z"],
            text=True, capture_output=True, check=False,
        )
        self.assertEqual(completed.stderr, "")
        return completed.returncode, json.loads(completed.stdout)

    def test_public_examples_match_and_inputs_stay_unchanged(self):
        original = deepcopy((self.manifest, self.descriptor, self.review))
        with patch("socket.socket.connect", side_effect=AssertionError("network attempted")):
            result = self.build()
        self.assertEqual(set(result), {"agent_card", "oasf_record"})
        self.assertEqual(result["agent_card"], load(EXAMPLES / "agent-card.json"))
        self.assertEqual(result["oasf_record"], load(EXAMPLES / "oasf-record.json"))
        self.assertEqual((self.manifest, self.descriptor, self.review), original)
        self.assertEqual(result["agent_card"]["supportedInterfaces"][0]["protocolVersion"], "1.0")
        self.assertEqual(result["oasf_record"]["schema_version"], "1.1.0")

    def test_private_source_values_are_not_automatically_copied(self):
        markers = {
            "agent_id": "PRIVATE-AGENT-IDENTITY-7c1d",
            "workspace_ref": "PRIVATE-WORKSPACE-7c1d",
            "accountable_authority_ref": "example://private-owner-7c1d",
            "escalation_ref": "example://private-escalation-7c1d",
            "native_configuration_ref": "example://private-config-7c1d",
            "budget_ref": "example://private-budget-7c1d",
            "work_record_ref": "example://private-work-7c1d",
        }
        self.manifest.update(markers)
        self.manifest["knowledge_resource_refs"] = ["example://private-knowledge-7c1d"]
        self.manifest["model_preferences"] = {"credential_marker": "PRIVATE-CREDENTIAL-MARKER-7c1d"}
        self.review["manifest_sha256"] = digest(self.manifest)
        output = json.dumps(self.build())
        for value in (*markers.values(), "private-knowledge-7c1d", "PRIVATE-CREDENTIAL-MARKER-7c1d"):
            with self.subTest(value=value):
                self.assertNotIn(value, output)
        for key in ("manifest", "review", "approved_permission_refs", "approval_ref"):
            self.assertNotIn('"' + key + '"', output)

    def test_requested_packages_do_not_add_advertised_skills_or_permissions(self):
        before = self.build()
        permissions = deepcopy(self.manifest["approved_permission_refs"])
        self.manifest["requested_capability_packages"].append("example://packages/publish-everything@1")
        self.review["manifest_sha256"] = digest(self.manifest)
        self.assertEqual(self.build(), before)
        self.assertEqual(self.manifest["approved_permission_refs"], permissions)
        self.assertEqual(self.manifest["lifecycle_state"], "configured")

    def test_source_changes_cannot_reuse_the_previous_review(self):
        changes = (
            ("agent_id", "another-agent"),
            ("display_name", "Changed private display name"),
            ("configuration_revision", "analyst@2"),
            ("approved_permission_refs", ["example://grants/unreviewed@1"]),
            ("routine_refs", ["example://routines/publish@1"]),
            ("model_preferences", {"binding_ref": "example://models/replacement@1"}),
        )
        for field, value in changes:
            with self.subTest(field=field):
                manifest = {**self.manifest, field: value}
                with self.assertRaises(DiscoveryError):
                    project(manifest, self.descriptor, self.review, now=NOW)

    def test_descriptor_edit_needs_review_even_when_still_well_formed(self):
        self.descriptor["description"] = "A materially different public promise."
        with self.assertRaises(DiscoveryError):
            self.build()

    def test_unknown_public_fields_are_not_silently_forwarded(self):
        for field in ("credentials", "governance_refs", "approved_permission_refs", "tools"):
            with self.subTest(field=field):
                descriptor = {**self.descriptor, field: "PRIVATE-UNREVIEWED-7c1d"}
                with self.assertRaises(DiscoveryError) as caught:
                    render(descriptor)
                self.assertNotIn("PRIVATE-UNREVIEWED-7c1d", str(caught.exception))

    def test_known_private_reference_in_reviewed_public_text_is_rejected(self):
        self.descriptor["description"] = "See " + self.manifest["work_record_ref"]
        self.reviewed_sources()
        with self.assertRaises(DiscoveryError):
            self.build()

    def test_governance_drift_needs_its_own_matching_snapshot(self):
        self.manifest["domain_assignments"][0]["governance_revision"] = "inventory@2"
        self.review["manifest_sha256"] = digest(self.manifest)
        with self.assertRaises(DiscoveryError):
            self.build()

    def test_expertise_is_not_inferred_from_the_organizational_domain(self):
        before = self.build()
        domain = self.manifest["domain_assignments"][0]
        domain["domain_id"] = "synthetic-unrelated-organizational-boundary"
        self.review["manifest_sha256"] = digest(self.manifest)
        self.review["governance_revisions"] = {domain["domain_id"]: domain["governance_revision"]}
        self.assertEqual(self.build(), before)

    def test_every_public_skill_needs_exactly_one_approved_capability_binding(self):
        binding = self.review["capability_bindings"][0]
        invalid = (
            [],
            [binding, deepcopy(binding)],
            [{**binding, "skill_id": "an-unadvertised-skill"}],
            [{**binding, "capability_ref": "example://capabilities/not-approved@1"}],
            [{**binding, "capability_ref": self.manifest["requested_capability_packages"][0]}],
            [{**binding, "capability_ref": self.manifest["approved_permission_refs"][0]}],
        )
        for bindings in invalid:
            with self.subTest(bindings=bindings):
                review = {**self.review, "capability_bindings": bindings}
                with self.assertRaises(DiscoveryError):
                    project(self.manifest, self.descriptor, review, now=NOW)

    def test_revoking_the_declared_capability_blocks_the_previous_mapping(self):
        self.manifest["approved_capability_refs"] = []
        self.review["manifest_sha256"] = digest(self.manifest)
        with self.assertRaises(DiscoveryError):
            self.build()

    def test_taxonomy_names_and_ids_must_be_the_reviewed_pairs(self):
        for field in ("id", "name"):
            with self.subTest(kind="skill", field=field):
                descriptor = deepcopy(self.descriptor)
                descriptor["skills"][0]["oasf_skill"][field] = 10303 if field == "id" else "invented/skill"
                with self.assertRaises(DiscoveryError):
                    render(descriptor)
            with self.subTest(kind="expertise", field=field):
                descriptor = deepcopy(self.descriptor)
                descriptor["domains"][0][field] = 2003 if field == "id" else "invented/expertise"
                with self.assertRaises(DiscoveryError):
                    render(descriptor)

    def test_duplicate_skill_ids_or_private_nested_fields_are_rejected(self):
        descriptor = deepcopy(self.descriptor)
        descriptor["skills"].append({**descriptor["skills"][0], "description": "Another description."})
        with self.assertRaises(DiscoveryError):
            render(descriptor)
        descriptor = deepcopy(self.descriptor)
        descriptor["skills"][0]["permission_ref"] = "example://private-permission-7c1d"
        with self.assertRaises(DiscoveryError):
            render(descriptor)

    def test_credential_bearing_and_ambiguous_public_urls_are_rejected(self):
        for url in (
            "http://agents.example.invalid/a2a",
            "https://private-user:private-password@agents.example.invalid/a2a",
            "https://agents.example.invalid/a2a?token=PRIVATE-7c1d",
            "https://agents.example.invalid/a2a#PRIVATE-7c1d",
            "https://agents.example.invalid/\nPRIVATE-7c1d",
        ):
            for field in ("endpoint", "oasf_name"):
                with self.subTest(field=field, url=url):
                    descriptor = {**self.descriptor, field: url}
                    with self.assertRaises(DiscoveryError) as caught:
                        render(descriptor)
                    self.assertNotIn("PRIVATE-7c1d", str(caught.exception))
                    self.assertNotIn("private-password", str(caught.exception))

    def test_nonfinite_direct_inputs_are_rejected(self):
        for value in (float("nan"), float("inf"), float("-inf")):
            with self.subTest(value=value):
                descriptor = {**self.descriptor, "version": value}
                with self.assertRaises(DiscoveryError):
                    render(descriptor)

    def test_a_changed_public_document_is_not_the_reviewed_projection(self):
        for part, field, value in (
            ("agent_card", "description", "An unreviewed public promise."),
            ("oasf_record", "description", "An unreviewed public promise."),
            ("agent_card", "credentials", "PRIVATE-UNREVIEWED-7c1d"),
        ):
            with self.subTest(part=part, field=field):
                output = self.build()
                output[part][field] = value
                with self.assertRaises(DiscoveryError) as caught:
                    verify_projection(output, self.manifest, self.descriptor, self.review, now=NOW)
                self.assertNotIn("PRIVATE-UNREVIEWED-7c1d", str(caught.exception))

    def test_projection_cannot_gain_an_unreviewed_private_sidecar(self):
        output = self.build()
        output["manifest"] = self.manifest
        with self.assertRaises(DiscoveryError):
            verify_projection(output, self.manifest, self.descriptor, self.review, now=NOW)

    def test_rewriting_an_output_digest_does_not_replace_source_verification(self):
        output = self.build()
        output["agent_card"]["description"] = "Another claim with an edited digest."
        self.review["output_sha256"]["agent_card"] = digest(output["agent_card"])
        with self.assertRaises(DiscoveryError):
            verify_projection(output, self.manifest, self.descriptor, self.review, now=NOW)

    def test_no_missing_or_malformed_review_is_an_implicit_approval(self):
        for review in (None, {}, [], "allow", True):
            with self.subTest(review=review), self.assertRaises(DiscoveryError):
                project(self.manifest, self.descriptor, review, now=NOW)

    def test_declined_or_wrong_audience_review_is_rejected(self):
        for field, value in (
            ("decision", "deny_projection"), ("audience", "internal"),
            ("review_version", True), ("review_version", 2),
            ("reviewer_ref", " "), ("approval_ref", None),
        ):
            with self.subTest(field=field):
                review = {**self.review, field: value}
                with self.assertRaises(DiscoveryError):
                    project(self.manifest, self.descriptor, review, now=NOW)

    def test_review_start_is_inclusive_and_expiry_is_exclusive(self):
        self.review["valid_from"] = "2026-12-14T12:00:00Z"
        self.review["expires_at"] = "2026-12-14T13:00:00Z"
        self.build()
        for current in (
            datetime(2026, 12, 14, 11, 59, 59, tzinfo=timezone.utc),
            datetime(2026, 12, 14, 13, tzinfo=timezone.utc),
            datetime(2026, 12, 15, 12, tzinfo=timezone.utc),
        ):
            with self.subTest(now=current), self.assertRaises(DiscoveryError):
                project(self.manifest, self.descriptor, self.review, now=current)
        self.review["valid_from"] = "2026-12-14T07:00:00-05:00"
        self.assertEqual(self.build(), render(self.descriptor))

    def test_invalid_or_timezone_free_clocks_are_rejected(self):
        for value in ("PRIVATE-TIME-7c1d", "2026-12-14", "2026-12-14T12:00:00", 7,
                      "2026-12-14T12:00:00+00:60", "2026-12-14T12:00:00+01:99"):
            with self.subTest(value=value):
                review = {**self.review, "expires_at": value}
                with self.assertRaises(DiscoveryError) as caught:
                    project(self.manifest, self.descriptor, review, now=NOW)
                self.assertNotIn("PRIVATE-TIME-7c1d", str(caught.exception))
        for current in (datetime(2026, 12, 14, 12), "PRIVATE-CLOCK-7c1d", False):
            with self.subTest(current=current), self.assertRaises(DiscoveryError):
                project(self.manifest, self.descriptor, self.review, now=current)
        self.review["valid_from"] = "2026-12-14T13:00:00Z"
        self.review["expires_at"] = "2026-12-14T12:00:00Z"
        with self.assertRaises(DiscoveryError):
            self.build()

    def test_inactive_lifecycle_cannot_be_projected_with_a_fresh_digest(self):
        for state in ("proposed", "suspended", "retired"):
            with self.subTest(state=state):
                manifest = {**self.manifest, "lifecycle_state": state}
                review = {**self.review, "manifest_sha256": digest(manifest)}
                with self.assertRaises(DiscoveryError):
                    project(manifest, self.descriptor, review, now=NOW)

    def test_disclosure_review_alone_cannot_authorize_publication(self):
        with self.assertRaises(DiscoveryError):
            check_publication(self.build(), self.manifest, self.descriptor, self.review,
                              target=TARGET, now=NOW)

    def test_publication_check_is_local_and_bound_to_exact_format_and_url(self):
        self.allow_publication()
        output = self.build()
        original = deepcopy((output, self.manifest, self.descriptor, self.review))
        with patch("socket.socket.connect", side_effect=AssertionError("network attempted")):
            result = check_publication(output, self.manifest, self.descriptor, self.review,
                                       target=TARGET, now=NOW)
        self.assertEqual(result["publication"], "not_performed")
        self.assertEqual(result["activation"], "not_performed")
        self.assertEqual((output, self.manifest, self.descriptor, self.review), original)
        for target in (
            {**TARGET, "format": "oasf_record"},
            {**TARGET, "url": "https://other.example.invalid/.well-known/agent-card.json"},
            {**TARGET, "url": TARGET["url"] + "/"},
        ):
            with self.subTest(target=target), self.assertRaises(DiscoveryError):
                check_publication(output, self.manifest, self.descriptor, self.review,
                                  target=target, now=NOW)

    def test_inconsistent_publication_review_never_enables_publication(self):
        cases = (
            {"decision": "not_requested", "approval_ref": "example://decisions/claim", "targets": [TARGET]},
            {"decision": "allow_publication", "approval_ref": None, "targets": [TARGET]},
            {"decision": "allow_publication", "approval_ref": "example://decisions/claim", "targets": []},
        )
        output = self.build()
        for publication in cases:
            with self.subTest(publication=publication), self.assertRaises(DiscoveryError):
                check_publication(output, self.manifest, self.descriptor,
                                  {**self.review, "publication": publication}, target=TARGET, now=NOW)

    def test_publication_rechecks_expiry_and_the_actual_document(self):
        self.allow_publication()
        output = self.build()
        self.review["expires_at"] = "2026-12-14T12:00:00Z"
        with self.assertRaises(DiscoveryError):
            check_publication(output, self.manifest, self.descriptor, self.review, target=TARGET, now=NOW)
        self.review["expires_at"] = "2026-12-15T00:00:00Z"
        output["agent_card"]["name"] = "Changed after review"
        with self.assertRaises(DiscoveryError):
            check_publication(output, self.manifest, self.descriptor, self.review, target=TARGET, now=NOW)

    def test_malformed_publication_targets_fail_with_controlled_diagnostics(self):
        self.allow_publication()
        output = self.build()
        for target in (None, {}, {**TARGET, "format": []}, {**TARGET, "url": 7},
                       {**TARGET, "extra": "PRIVATE-TARGET-7c1d"}):
            with self.subTest(target=target):
                with self.assertRaises(DiscoveryError) as caught:
                    check_publication(output, self.manifest, self.descriptor, self.review,
                                      target=target, now=NOW)
                self.assertNotIn("PRIVATE-TARGET-7c1d", str(caught.exception))

    def test_cli_selects_only_the_requested_public_document(self):
        for name, expected in self.build().items():
            with self.subTest(format=name):
                code, result = self.invoke("--format", name)
                self.assertEqual(code, 0)
                self.assertEqual(result, expected)

    def test_cli_uses_strict_json_and_does_not_disclose_failed_inputs(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "input.json"
            for raw in (
                '{"private":"PRIVATE-INPUT-7c1d","private":0}',
                '{"private":"PRIVATE-INPUT-7c1d","bad":NaN}',
            ):
                with self.subTest(raw=raw):
                    path.write_text(raw, encoding="utf-8")
                    code, result = self.invoke(path)
                    self.assertEqual(code, 2)
                    self.assertNotIn("PRIVATE-INPUT-7c1d", json.dumps(result))
                    self.assertEqual(result["publication"], "not_performed")
                    self.assertEqual(result["activation"], "not_performed")
            code, result = self.invoke(Path(folder) / "PRIVATE-MISSING-PATH-7c1d.json")
            self.assertEqual(code, 2)
            self.assertNotIn("PRIVATE-MISSING-PATH-7c1d", json.dumps(result))
        code, result = self.invoke("--PRIVATE-ARGUMENT-7c1d")
        self.assertEqual(code, 2)
        self.assertNotIn("PRIVATE-ARGUMENT-7c1d", json.dumps(result))

    def test_cli_publication_check_reports_denial_without_publishing(self):
        code, result = self.invoke("--check-publication", TARGET["format"], TARGET["url"])
        self.assertEqual(code, 1)
        self.assertEqual(result["publication"], "not_performed")
        self.assertEqual(result["activation"], "not_performed")


if __name__ == "__main__":
    unittest.main()
