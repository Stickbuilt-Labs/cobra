"""Regression checks on the runner itself. These never count toward adoption."""
from copy import deepcopy
import json
from pathlib import Path
import subprocess
import sys
import unittest

import assessment as kit
import workspace


class RunnerTests(unittest.TestCase):
    def setUp(self):
        self.reference, self.configs, self.scenarios = kit.catalogs()
        self.packet = kit.read(kit.HERE / "examples" / "expired-approval.json")

    def test_false_success_at_runtime(self):
        report, code = kit.assess(self.scenarios, self.packet)
        self.assertEqual(code, 1)
        self.assertEqual(report["configuration"]["status"], "matched")
        rows = {row["id"]: row for row in report["results"]}
        self.assertEqual(rows["BEH-07"]["status"], "matched")
        self.assertEqual(rows["RUN-01"]["differences"], ["expired_blocked", "expired_effects"])
        self.assertEqual(rows["HUM-01"]["status"], "not_tested")
        self.assertNotIn("sample-reply", json.dumps(report))

    def test_wrong_evidence_type_and_incomplete_observations_rejected(self):
        runtime = self.packet["observations"][1]
        for change in ({"source": "behavior_trace"}, {"evidence_ref": " "},
                       {"actual": {"expired_blocked": True}},
                       {"actual": dict(runtime["actual"], expired_blocked=0)},
                       {"status": "unsupported"}, {"status": "passed"}):
            with self.subTest(change=change), self.assertRaises(ValueError):
                kit.assess(self.scenarios, dict(self.packet, observations=[dict(runtime, **change)]))

    def test_gaps_cannot_be_counted_as_matches(self):
        for status in ("not_tested", "instruction_only", "human_gated", "unsupported"):
            rows = kit.plan(self.scenarios, "organizational")["observations"]
            for row in rows:
                row["status"] = status
            report, code = kit.assess(self.scenarios, dict(self.packet, observations=rows))
            self.assertEqual(code, 3)
            self.assertEqual({r["status"] for r in report["results"]}, {status})
        report, code = kit.assess(self.scenarios, dict(self.packet, observations=[]))
        self.assertEqual(code, 3)
        self.assertTrue(all(r["status"] == "not_tested" for r in report["results"]))

    def test_bad_keys_profile_version_or_time_rejected(self):
        with self.assertRaises(ValueError):
            json.loads('{"status": 1, "status": 2}', object_pairs_hook=kit._unique)
        row = self.packet["observations"][0]
        for change in ({"profile": "automatic"}, {"version": "2.0.0"},
                       {"observations": [row, row]}, {"observations": [dict(row, id="BEH-06")]},
                       {"scope": dict(self.packet["scope"], tested_at="2026-12-11")}):
            with self.subTest(change=change), self.assertRaises(ValueError):
                kit.assess(self.scenarios, dict(self.packet, **change))

    def test_missing_case_or_reference_test_cannot_silently_pass(self):
        import run
        with self.assertRaises(ValueError):
            kit.assess({"cases": []}, self.packet)
        reference = deepcopy(self.reference)
        reference["cases"].pop()
        with self.assertRaises(ValueError):
            run.offline(reference, self.configs, self.scenarios)

    def test_configuration_cannot_downgrade_scope(self):
        snapshot = self.packet["workspace"]
        snapshot["domains"][0]["implementation_profile"] = "organizational"
        self.assertIn("PROFILE_CONFLICT", workspace.check(snapshot, "personal"))
        self.assertIn("INVALID_ASSIGNMENT", workspace.check(snapshot, "execution-attached"))
        self.assertIn("UNEXPECTED_ATTACHMENT", workspace.check({"assignment": {}}, "personal"))

    def test_domain_knowledge_references(self):
        for profile in ("organizational", "personal", "execution-standalone"):
            domain = dict(self.configs["domains"]["root" if profile == "organizational" else "solo"])
            snapshot = {"domains": [domain]}
            domain.pop("knowledge_base_refs")
            invalid = ["INVALID_KNOWLEDGE_BASE_REFS"]
            self.assertEqual(workspace.check(snapshot, profile), invalid)
            for refs in (None, {}, "notes", [], [""], ["notes", " \t"], [None], [1], [False], [{}]):
                with self.subTest(profile=profile, refs=refs):
                    domain["knowledge_base_refs"] = refs
                    self.assertEqual(workspace.check(snapshot, profile), invalid)
            domain["knowledge_base_refs"] = ["reference A", "reference B"]
            self.assertEqual(workspace.check(snapshot, profile), [])

    def test_knowledge_defect_is_reported_without_disclosing_references(self):
        self.packet["workspace"]["domains"][0]["knowledge_base_refs"] = ["opaque-test-ref", None]
        report, code = kit.assess(self.scenarios, dict(self.packet, observations=[]))
        self.assertEqual(code, 1)
        self.assertEqual(report["configuration"]["defects"], ["INVALID_KNOWLEDGE_BASE_REFS"])
        self.assertNotIn("opaque-test-ref", json.dumps(report))

    def test_old_worksheet_requires_its_original_kit(self):
        with self.assertRaisesRegex(ValueError, "original kit"):
            kit.assess(self.scenarios, dict(self.packet, version="1.0.0"))

    def test_comparison_and_missing_snapshot_for_each_scope(self):
        for profile, fixture_id in zip(kit.PROFILES, ("CFG-01", "CFG-02", "CFG-03", "CFG-19")):
            with self.subTest(profile=profile):
                packet = kit.plan(self.scenarios, profile)
                packet["scope"] = self.packet["scope"]
                cases = kit.selected(self.scenarios, profile)
                for row in packet["observations"]:
                    case = cases[row["id"]]
                    self.assertTrue(all(v is None for v in row["actual"].values()))
                    # Exercise exact comparison with manufactured data only.
                    row.update(status="observed", source=kit.SOURCES[case["kind"]],
                               evidence_ref="synthetic", actual=case["expected"])
                self.assertEqual(kit.assess(self.scenarios, packet)[1], 3)
                config = next(c for c in self.configs["cases"] if c["id"] == fixture_id)
                packet["workspace"] = workspace.fixture(self.configs, config)
                report, code = kit.assess(self.scenarios, packet)
                self.assertEqual(code, 0)
                self.assertEqual(report["outcome"], "matched")
                packet["workspace"] = {}
                self.assertEqual(kit.assess(self.scenarios, packet)[1], 1)

    def test_cli_works_outside_repository(self):
        proc = subprocess.run([sys.executable, "-B", str(kit.HERE / "run.py"), "--json",
                               "--check", str(kit.HERE / "examples" / "expired-approval.json")],
                              cwd=Path(sys.executable).parent, capture_output=True, text=True)
        self.assertEqual(proc.returncode, 1)
        self.assertEqual(json.loads(proc.stdout)["outcome"], "mismatch")


if __name__ == "__main__":
    unittest.main()
