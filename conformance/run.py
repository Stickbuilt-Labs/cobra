"""COBRA v1 local runner. No harness connections, uploads or credential issuance."""
import argparse
import hashlib
import json
import sys
import unittest
from collections import Counter
from pathlib import Path

import assessment as kit
import workspace


def reference_tests():
    """Load only the repository's fixed test modules, never an input path."""
    resources = kit.HERE.parent / "resources"
    sys.path[:0] = [str(resources / "governance"), str(resources / "recovery")]
    import test_governance
    import test_obligations
    import test_recovery

    def flatten(suite):
        for item in suite:
            if isinstance(item, unittest.TestSuite):
                yield from flatten(item)
            else:
                yield item

    tests = {}
    for module in (test_governance, test_obligations, test_recovery):
        for test in flatten(unittest.defaultTestLoader.loadTestsFromModule(module)):
            kit.require(test.id() not in tests, "Duplicate reference test")
            tests[test.id()] = test
    return tests


def offline(reference, configs, scenarios):
    tests = reference_tests()
    names = [case["test"] for case in reference["cases"]]
    kit.require(len(names) == len(tests) and set(names) == set(tests),
                "Reference catalog and discovered tests disagree")
    results = []
    for case in reference["cases"]:
        result = unittest.TestResult()
        tests[case["test"]].run(result)
        passed = (result.testsRun == 1 and result.wasSuccessful() and
                  not result.skipped and not result.expectedFailures)
        results.append({"id": case["id"], "kind": "reference", "criteria": case["criteria"],
                        "test": case["test"], "status": "passed" if passed else "failed"})
    for case in configs["cases"]:
        actual = workspace.check(workspace.fixture(configs, case), case["profile"])
        results.append({"id": case["id"], "kind": "configuration", "criteria": case["criteria"],
                        "expected": case["expected"], "actual": actual,
                        "status": "passed" if actual == case["expected"] else "failed"})
    failed = any(r["status"] != "passed" for r in results)
    external = [{"id": c["id"], "kind": c["kind"], "status": "not_tested"}
                for c in scenarios["cases"]]
    return ({"version": kit.VERSION, "mode": "offline", "results": results,
             "outcome": "failed" if failed else "passed", "harness_scenarios": external,
             "limitation": "Synthetic checks only. No harness assessed."}, int(failed))


def summary(report):
    print(f"COBRA {report['version']}  |  {report['mode']}  |  {report['outcome']}")
    if "configuration" in report:
        print("Profile:", report["profile"])
        config = report["configuration"]
        print("Configuration:", config["status"], *config["defects"])
    for kind in dict.fromkeys(row["kind"] for row in report["results"]):
        counts = Counter(r["status"] for r in report["results"] if r["kind"] == kind)
        print(kind + ":", ", ".join(f"{n} {s}" for s, n in counts.items()))
    for row in report["results"]:
        if row["status"] in {"mismatch", "failed"}:
            detail = row.get("differences", [])
            if "test" in row:
                detail = [row["test"]]
            if "actual" in row:
                detail = [f"expected {row['expected']}, got {row['actual']}"]
            print(" ", row["id"], row["status"], *detail)
    if "outside_profile" in report:
        print("Outside profile:", len(report["outside_profile"]))
        print("Use --json for all case IDs and gaps.")
    if "harness_scenarios" in report:
        print("Harness scenarios:", len(report["harness_scenarios"]), "not tested")
    print(report["limitation"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--plan", choices=kit.PROFILES, help="Print an empty JSON worksheet")
    mode.add_argument("--check", type=Path, help="Check a local JSON worksheet")
    parser.add_argument("--json", action="store_true", help="Print a machine-readable report")
    args = parser.parse_args()
    try:
        reference, configs, scenarios = kit.catalogs()
        if args.plan:
            print(json.dumps(kit.plan(scenarios, args.plan), indent=2))
            return 0
        if args.check:
            packet = kit.read(args.check)
            report, code = kit.assess(scenarios, packet)
            content = json.dumps(packet, sort_keys=True, separators=(",", ":"))
            report["input_sha256"] = hashlib.sha256(content.encode()).hexdigest()
        else:
            report, code = offline(reference, configs, scenarios)
    except ModuleNotFoundError as exc:
        detail = ("Install conformance/requirements.txt to run the reference tests"
                  if exc.name == "jsonschema" else "Required module missing")
    except (OSError, UnicodeError, json.JSONDecodeError, KeyError, TypeError, RecursionError):
        detail = "Unreadable or malformed input, fixture or catalog"
    except ValueError as exc:
        detail = str(exc)
    else:
        if args.json:
            print(json.dumps(report, indent=2))
        else:
            summary(report)
        return code
    if args.json:
        print(json.dumps({"version": kit.VERSION, "outcome": "error", "detail": detail}))
    else:
        print("Error:", detail, file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
