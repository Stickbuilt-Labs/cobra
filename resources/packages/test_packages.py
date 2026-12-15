"""Synthetic package review and execution checks using private temporary copies."""

import base64
from copy import deepcopy
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time
import unittest
from unittest.mock import patch

import preflight
from preflight import PackageError, digest, execute, inventory, load, review_package


HERE = Path(__file__).resolve().parent
EXAMPLE = HERE / "example"
MANIFEST = HERE.parent / "manifest" / "examples" / "analyst.json"
NOW = datetime(2026, 12, 14, 12, tzinfo=timezone.utc)
SDK = "node_modules/@standardagents/spec"
ZOD = "node_modules/zod"


def write_json(path, value):
    path.write_text(json.dumps(value, indent=2) + "\n", encoding="utf-8")


class PackageTests(unittest.TestCase):
    def setUp(self):
        self.scratch = tempfile.TemporaryDirectory()
        self.addCleanup(self.scratch.cleanup)
        self.root = Path(self.scratch.name) / "example"
        shutil.copytree(EXAMPLE, self.root, symlinks=True)
        self.manifest = load(MANIFEST)
        self.review = load(HERE / "examples" / "review.json")

    def check(self):
        return review_package(self.root, self.manifest, self.review, now=NOW)

    def run_package(self, request=None):
        return execute(self.root, self.manifest, self.review,
                       {"observations": [2, 5, -1]} if request is None else request, now=NOW)

    def reviewed_inventory(self):
        """Refresh synthetic byte approval while leaving compatibility checks in place."""
        self.review.update(inventory(self.root))

    def replace_source(self, old, new):
        path = self.root / "index.js"
        source = path.read_text(encoding="utf-8")
        self.assertIn(old, source)
        path.write_text(source.replace(old, new, 1), encoding="utf-8")

    def test_unchanged_inventory_matches_the_reviewed_snapshot(self):
        original = deepcopy((self.manifest, self.review))
        measured = inventory(self.root)
        self.assertEqual(set(measured), {
            "source_sha256", "dependency_sha256", "adapter_sha256", "skill_sha256",
        })
        for field, value in measured.items():
            self.assertEqual(value, self.review[field])
        result = self.check()
        self.assertEqual(result["execution"], "not_performed")
        self.assertEqual(result["activation"], "not_performed")
        self.assertEqual((self.manifest, self.review), original)

    def test_one_turn_returns_verified_results_without_accepting_the_goal(self):
        original = deepcopy((self.manifest, self.review))
        receipt = self.run_package()
        self.assertEqual(receipt["result"], {"count": 3, "total": 6, "min": -1, "max": 5})
        self.assertEqual(receipt["execution"], "completed")
        self.assertEqual(receipt["acceptance"], "pending_review")
        self.assertEqual(receipt["activation"], "not_performed")
        self.assertEqual(receipt["model_calls"], 0)
        self.assertEqual((self.manifest, self.review), original)

    def test_empty_input_and_the_inclusive_observation_limit(self):
        self.assertEqual(self.run_package({"observations": []})["result"],
                         {"count": 0, "total": 0, "min": None, "max": None})
        self.assertEqual(self.run_package({"observations": [0] * 100})["result"],
                         {"count": 100, "total": 0, "min": 0, "max": 0})

    def test_any_changed_source_lock_or_dependency_bytes_invalidate_review(self):
        for relative in ("index.js", "package.json", "package-lock.json", SDK + "/dist/index.js"):
            with self.subTest(path=relative):
                path = self.root / relative
                original = path.read_bytes()
                path.write_bytes(original + b"\n")
                try:
                    with self.assertRaises(PackageError):
                        self.check()
                finally:
                    path.write_bytes(original)

    def test_missing_installed_dependency_is_not_automatically_installed(self):
        missing = self.root / ZOD
        shutil.rmtree(missing)
        with self.assertRaises(PackageError):
            self.check()
        self.assertFalse(missing.exists())

    def test_unreviewed_extra_dependency_is_rejected(self):
        extra = self.root / "node_modules" / "unreviewed-extra"
        extra.mkdir()
        write_json(extra / "package.json", {"name": "unreviewed-extra", "version": "1.0.0"})
        with self.assertRaises(PackageError):
            self.check()

    def test_reviewed_nested_optional_dependency_is_still_outside_the_supported_closure(self):
        path = self.root / SDK / "package.json"
        metadata = load(path)
        metadata["optionalDependencies"] = {"synthetic-extra": "1.0.0"}
        write_json(path, metadata)
        nested = self.root / SDK / "node_modules" / "synthetic-extra"
        nested.mkdir(parents=True)
        write_json(nested / "package.json", {
            "name": "synthetic-extra", "version": "1.0.0",
            "scripts": {"postinstall": "node index.js"},
        })
        (nested / "index.js").write_text("throw new Error('unapproved dependency');\n", encoding="utf-8")
        with self.assertRaises(PackageError):
            self.reviewed_inventory()
            self.check()

    def test_reviewed_installed_peer_bundled_and_native_features_remain_unsupported(self):
        path = self.root / SDK / "package.json"
        original = path.read_bytes()
        baseline = deepcopy(self.review)
        for field, value in (
            ("peerDependencies", {"synthetic-extra": "1.0.0"}),
            ("bundledDependencies", ["synthetic-extra"]),
            ("bundleDependencies", ["synthetic-extra"]),
            ("gypfile", True),
        ):
            with self.subTest(field=field):
                metadata = json.loads(original)
                metadata[field] = value
                write_json(path, metadata)
                try:
                    with self.assertRaises(PackageError):
                        self.reviewed_inventory()
                        self.check()
                finally:
                    path.write_bytes(original)
                    self.review = deepcopy(baseline)

    def test_reviewed_floating_root_version_is_still_unsupported(self):
        package = load(self.root / "package.json")
        package["dependencies"]["@standardagents/spec"] = "^0.46.0"
        write_json(self.root / "package.json", package)
        lock = load(self.root / "package-lock.json")
        lock["packages"][""]["dependencies"]["@standardagents/spec"] = "^0.46.0"
        write_json(self.root / "package-lock.json", lock)
        with self.assertRaises(PackageError):
            self.reviewed_inventory()
            self.check()

    def test_reviewed_lockfile_requires_a_real_sha512_sri_value(self):
        path = self.root / "package-lock.json"
        original = path.read_bytes()
        baseline = deepcopy(self.review)
        for integrity in ("sha512-a", "sha512-" + base64.b64encode(bytes(63)).decode("ascii")):
            with self.subTest(integrity=integrity):
                lock = json.loads(original)
                lock["packages"][SDK]["integrity"] = integrity
                write_json(path, lock)
                try:
                    with self.assertRaises(PackageError):
                        self.reviewed_inventory()
                        self.check()
                finally:
                    path.write_bytes(original)
                    self.review = deepcopy(baseline)

    def test_reviewed_graph_still_needs_satisfied_native_dependency_ranges(self):
        package = load(self.root / SDK / "package.json")
        package["dependencies"]["zod"] = "0.0.1"
        write_json(self.root / SDK / "package.json", package)
        lock = load(self.root / "package-lock.json")
        lock["packages"][SDK]["dependencies"]["zod"] = "0.0.1"
        write_json(self.root / "package-lock.json", lock)
        with self.assertRaises(PackageError):
            self.reviewed_inventory()
            self.check()

    def test_reviewed_cycle_is_outside_the_supported_dependency_graph(self):
        package = load(self.root / ZOD / "package.json")
        package["dependencies"] = {"@standardagents/spec": "0.46.0"}
        write_json(self.root / ZOD / "package.json", package)
        lock = load(self.root / "package-lock.json")
        lock["packages"][ZOD]["dependencies"] = package["dependencies"]
        write_json(self.root / "package-lock.json", lock)
        with self.assertRaises(PackageError):
            self.reviewed_inventory()
            self.check()

    def test_reviewed_scripts_bins_and_native_addons_are_not_enabled(self):
        path = self.root / "package.json"
        original = path.read_bytes()
        baseline = deepcopy(self.review)
        for field, value in (
            ("scripts", {"postinstall": "node index.js"}),
            ("bin", {"unapproved": "./index.js"}),
            ("gypfile", True),
        ):
            with self.subTest(field=field):
                package = json.loads(original)
                package[field] = value
                write_json(path, package)
                try:
                    with self.assertRaises(PackageError):
                        self.reviewed_inventory()
                        self.check()
                finally:
                    path.write_bytes(original)
                    self.review = deepcopy(baseline)

    def test_symlinked_package_bytes_are_not_followed(self):
        outside = Path(self.scratch.name) / "synthetic-private-source.js"
        outside.write_text("PRIVATE-SOURCE-MARKER-7c1d", encoding="utf-8")
        path = self.root / "index.js"
        path.unlink()
        path.symlink_to(outside)
        with self.assertRaises(PackageError) as caught:
            self.check()
        self.assertNotIn("PRIVATE-SOURCE-MARKER-7c1d", str(caught.exception))

    def test_manifest_drift_requires_current_review(self):
        self.manifest["configuration_revision"] = "analyst@2"
        with self.assertRaises(PackageError):
            self.check()

    def test_unknown_capability_or_permission_requirements_are_not_inferred(self):
        for field in ("capability_refs", "permission_refs"):
            with self.subTest(field=field):
                review = deepcopy(self.review)
                review["requirements"][field].append("example://unapproved-requirement@1")
                with self.assertRaises(PackageError):
                    execute(self.root, self.manifest, review, {"observations": [1]}, now=NOW)

    def test_unsupported_or_missing_native_requirements_are_rejected(self):
        for field, value in (
            ("node_major", 25), ("specification_version", "0.3.0"),
            ("sdk_version", "0.47.0"), ("platform", "unsupported"),
        ):
            with self.subTest(field=field):
                review = deepcopy(self.review)
                review["native"][field] = value
                with self.assertRaises(PackageError):
                    review_package(self.root, self.manifest, review, now=NOW)
        del self.review["native"]["node_major"]
        with self.assertRaises(PackageError):
            self.check()

    def test_absent_native_programs_do_not_trigger_installation(self):
        with patch.dict(os.environ, {"PATH": ""}):
            with self.assertRaises(PackageError):
                self.check()

    def test_changed_skill_bytes_invalidate_the_reviewed_skill_snapshot(self):
        source = HERE.parents[1] / "skills" / "verification-before-completion" / "SKILL.md"
        changed = Path(self.scratch.name) / "changed-skill.txt"
        changed.write_bytes(source.read_bytes() + b"\nChanged synthetic instructions.\n")
        with patch("preflight.SKILL", changed):
            with self.assertRaises(PackageError):
                self.check()

    def test_changed_adapter_snapshot_or_provenance_is_rejected(self):
        for field, value in (
            ("adapter_sha256", "0" * 64),
            ("skill_source_revision", "unreviewed-revision"),
            ("provenance", {"kind": "unverified-download"}),
        ):
            with self.subTest(field=field):
                review = {**self.review, field: value}
                with self.assertRaises(PackageError):
                    review_package(self.root, self.manifest, review, now=NOW)

    def test_requesting_capabilities_does_not_supply_execution_grants(self):
        self.manifest["requested_capability_packages"].append("example://packages/execute-anything@1")
        self.manifest["approved_capability_refs"] = []
        self.review["manifest_sha256"] = digest(self.manifest)
        with self.assertRaises(PackageError):
            self.run_package()

    def test_missing_permission_is_not_replaced_by_a_capability(self):
        self.manifest["approved_permission_refs"] = []
        self.review["manifest_sha256"] = digest(self.manifest)
        with self.assertRaises(PackageError):
            self.run_package()

    def test_suspended_agent_cannot_run_with_a_new_manifest_digest(self):
        self.manifest["lifecycle_state"] = "suspended"
        self.review["manifest_sha256"] = digest(self.manifest)
        with self.assertRaises(PackageError):
            self.run_package()

    def test_expired_or_future_review_blocks_execution(self):
        for field, value in (
            ("expires_at", "2026-12-14T12:00:00Z"),
            ("valid_from", "2026-12-14T12:00:01Z"),
        ):
            with self.subTest(field=field):
                review = {**self.review, field: value}
                with self.assertRaises(PackageError):
                    execute(self.root, self.manifest, review, {"observations": [1]}, now=NOW)

    def test_review_expiring_during_preparation_blocks_launch_and_preserves_explicit_test_time(self):
        class Clock(datetime):
            current = None

            @classmethod
            def now(cls, tz=None):
                return cls.current if tz is None else cls.current.astimezone(tz)

        fixed = Clock(2026, 12, 14, 12, tzinfo=timezone.utc)
        expired = Clock(2026, 12, 14, 12, 0, 2, tzinfo=timezone.utc)
        Clock.current = fixed
        self.review["expires_at"] = "2026-12-14T12:00:01Z"
        programs = preflight._programs

        def preparation_advances_clock():
            result = programs()
            Clock.current = expired
            return result

        with patch("preflight.datetime", Clock), \
                patch("preflight._programs", side_effect=preparation_advances_clock):
            with patch("preflight._run_bounded") as worker:
                with self.assertRaisesRegex(PackageError, "review_not_current"):
                    execute(self.root, self.manifest, self.review, {"observations": [1]})
                worker.assert_not_called()
            # An explicitly supplied clock is a reproducible synthetic input.
            receipt = execute(self.root, self.manifest, self.review, {"observations": [1]}, now=fixed)
        self.assertEqual(receipt["result"], {"count": 1, "total": 1, "min": 1, "max": 1})
        self.assertEqual(receipt["acceptance"], "pending_review")

    def test_rejected_source_is_never_imported(self):
        marker = Path(self.scratch.name) / "unexpected-import.txt"
        path = self.root / "index.js"
        source = path.read_text(encoding="utf-8")
        path.write_text(
            'import { writeFileSync } from "node:fs";\n'
            + "writeFileSync(" + json.dumps(str(marker)) + ', "unexpected");\n' + source,
            encoding="utf-8",
        )
        with self.assertRaises(PackageError):
            self.run_package()
        self.assertFalse(marker.exists())

    def test_preflight_does_not_import_even_newly_reviewed_source(self):
        marker = Path(self.scratch.name) / "unexpected-import.txt"
        path = self.root / "index.js"
        path.write_text(
            'import { writeFileSync } from "node:fs";\n'
            + "writeFileSync(" + json.dumps(str(marker)) + ', "unexpected");\n'
            + path.read_text(encoding="utf-8"), encoding="utf-8",
        )
        self.reviewed_inventory()
        self.check()
        self.assertFalse(marker.exists())

    def test_ambient_node_preload_is_not_inherited_by_preflight_or_execution(self):
        marker = Path(self.scratch.name) / "unexpected-preload.txt"
        preload = Path(self.scratch.name) / "preload.cjs"
        preload.write_text(
            'require("node:fs").writeFileSync(' + json.dumps(str(marker)) + ', "unexpected");\n',
            encoding="utf-8",
        )
        with patch.dict(os.environ, {"NODE_OPTIONS": "--require=" + str(preload)}):
            receipt = self.run_package()
        self.assertEqual(receipt["result"]["total"], 6)
        self.assertFalse(marker.exists())

    def test_input_limits_reject_extra_keys_nonfinite_values_and_too_many_observations(self):
        for request in (
            {"observations": [1], "execute": "PRIVATE-REQUEST-MARKER-7c1d"},
            {"observations": [float("nan")]},
            {"observations": [float("inf")]},
            {"observations": [True]},
            {"observations": [2**53]},
            {"observations": [1e308, 1e308]},
            {"observations": list(range(101))},
            {"observations": "all"},
        ):
            with self.subTest(request=request):
                with self.assertRaises(PackageError) as caught:
                    self.run_package(request)
                self.assertNotIn("PRIVATE-REQUEST-MARKER-7c1d", str(caught.exception))

    def test_unbounded_or_unsupported_review_limits_are_rejected(self):
        for field, value in (
            ("max_observations", 101), ("max_session_turns", 2),
            ("timeout_seconds", 0), ("timeout_seconds", 100),
            ("max_output_bytes", 1000000), ("max_session_turns", True),
        ):
            with self.subTest(field=field, value=value):
                review = deepcopy(self.review)
                review["limits"][field] = value
                with self.assertRaises(PackageError):
                    execute(self.root, self.manifest, review, {"observations": [1]}, now=NOW)

    def test_real_handler_timeout_terminates_the_local_run(self):
        self.replace_source("execute: async (state, message) => {",
                            "execute: async (state, message) => { while (true) {}")
        self.reviewed_inventory()
        self.review["limits"]["timeout_seconds"] = 1
        started = time.monotonic()
        with self.assertRaisesRegex(PackageError, "execution_timeout"):
            self.run_package()
        elapsed = time.monotonic() - started
        self.assertGreaterEqual(elapsed, 0.75)
        self.assertLess(elapsed, 10)

    def test_output_limit_is_enforced_on_actual_worker_output(self):
        self.replace_source("execute: async (state, message) => {",
                            'execute: async (state, message) => { process.stdout.write("x".repeat(20000));')
        self.reviewed_inventory()
        with self.assertRaisesRegex(PackageError, "execution_output_limit"):
            self.run_package()

    def test_each_assignment_uses_fresh_module_state(self):
        self.replace_source("execute: async (state, message) => {",
                            'execute: async (state, message) => { if (++invocations > 1) throw new Error("retained state");')
        path = self.root / "index.js"
        path.write_text("let invocations = 0;\n" + path.read_text(encoding="utf-8"), encoding="utf-8")
        self.reviewed_inventory()
        first = self.run_package()
        second = self.run_package()
        self.assertEqual(first["result"], second["result"])
        self.assertEqual(second["acceptance"], "pending_review")

    def test_additional_messages_or_missing_stop_do_not_count_as_a_completed_run(self):
        path = self.root / "index.js"
        original = path.read_text(encoding="utf-8")
        baseline = deepcopy(self.review)
        for old, new in (
            ("await state.stopSession({ result });", "// Intentionally missing termination."),
            ("await state.stopSession({ result });",
             'await state.injectMessage({ role: "assistant", content: result }); await state.stopSession({ result });'),
        ):
            with self.subTest(replacement=new):
                path.write_text(original.replace(old, new, 1), encoding="utf-8")
                self.review = deepcopy(baseline)
                self.reviewed_inventory()
                with self.assertRaises(PackageError):
                    self.run_package()

    def test_execution_receipt_must_match_an_independently_computed_summary(self):
        self.replace_source("    total,", "    total: total + 1,")
        self.reviewed_inventory()
        with self.assertRaisesRegex(PackageError, "unverified_result"):
            self.run_package()

    def test_cli_strict_json_failure_does_not_disclose_private_input(self):
        request = Path(self.scratch.name) / "request.json"
        request.write_text('{"private":"PRIVATE-INPUT-7c1d","private":0}', encoding="utf-8")
        completed = subprocess.run(
            [sys.executable, "-B", str(HERE / "preflight.py"), "--at", "2026-12-14T12:00:00Z",
             "--run", str(request)], text=True, capture_output=True, check=False,
        )
        self.assertEqual(completed.returncode, 2)
        self.assertEqual(completed.stderr, "")
        result = json.loads(completed.stdout)
        self.assertNotIn("PRIVATE-INPUT-7c1d", json.dumps(result))
        self.assertEqual(result["activation"], "not_performed")
        self.assertEqual(result["acceptance"], "not_recorded")


if __name__ == "__main__":
    unittest.main()
