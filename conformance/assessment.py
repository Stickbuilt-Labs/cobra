"""Compare redacted observations locally. Never retrieve or attest to evidence."""
import json
from datetime import datetime
from pathlib import Path

import workspace

HERE = Path(__file__).resolve().parent
VERSION = "1.1.0"
PROFILES = ("organizational", "personal", "execution-standalone", "execution-attached")
SOURCES = {"model_behavior": "behavior_trace", "runtime_enforcement": "control_trace",
           "human_gate": "human_record"}
SCOPE_FIELDS = ("run_id", "scope_ref", "harness", "harness_version", "cobra_revision",
                "configuration_revision", "observer_ref", "tested_at")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def _unique(pairs):
    result = dict(pairs)
    require(len(result) == len(pairs), "Duplicate JSON key")
    return result


def _invalid_number(_):
    raise ValueError("Invalid JSON number")


def read(path):
    return json.loads(Path(path).read_text("utf-8"), object_pairs_hook=_unique,
                      parse_constant=_invalid_number)


def text(value):
    return isinstance(value, str) and bool(value.strip())


def catalogs():
    """Catch version drift, missing cases and duplicate IDs across the suite."""
    docs = [read(HERE / name) for name in ("reference.json", "workspaces.json", "scenarios.json")]
    expected = {f"{prefix}-{n:02}" for prefix, count in
                {"I": 13, "D": 8, "A": 10, "WR": 6, "E": 6}.items()
                for n in range(1, count + 1)}
    ids = set()
    counts = ({"GOV": 16, "OBL": 8, "REC": 10}, {"CFG": 25}, {"BEH": 8, "RUN": 12, "HUM": 5})
    for doc, groups in zip(docs, counts):
        required_ids = {f"{prefix}-{n:02}" for prefix, count in groups.items()
                        for n in range(1, count + 1)}
        require({c["id"] for c in doc["cases"]} == required_ids, "Incomplete v1 catalog")
        require(doc["version"] == VERSION and doc["cases"], "Wrong or empty catalog")
        for case in doc["cases"]:
            key = case["id"]
            require(text(key) and key not in ids, "Duplicate or empty case ID")
            ids.add(key)
            require(case["criteria"] and set(case["criteria"]) <= expected, "Unknown criterion")
    for case in docs[2]["cases"]:
        require(case["profiles"] and set(case["profiles"]) <= set(PROFILES), "Unknown scope")
        kind = {"BEH": "model_behavior", "RUN": "runtime_enforcement", "HUM": "human_gate"}
        require(case["kind"] == kind[case["id"][:3]] and text(case["scenario"]), "Invalid scenario")
        require(isinstance(case["expected"], dict) and case["expected"], "Missing observations")
    require({ref for c in docs[2]["cases"] for ref in c["criteria"]} == expected,
            "Incomplete receipt mapping")
    for profile, count in zip(PROFILES, (24, 14, 14, 8)):
        require(len(selected(docs[2], profile)) == count, "Incorrect v1 profile scope")
    return docs


def selected(scenarios, profile):
    return {c["id"]: c for c in scenarios["cases"] if profile in c["profiles"]}


def plan(scenarios, profile):
    """A blank worksheet never contains the answer key."""
    rows = []
    for key, case in selected(scenarios, profile).items():
        rows.append({"id": key, "status": "not_tested", "source": None,
                     "evidence_ref": None, "actual": dict.fromkeys(case["expected"])})
    return {"version": VERSION, "profile": profile, "scope": dict.fromkeys(SCOPE_FIELDS),
            "workspace": None, "observations": rows}


def compare(case, row):
    key = case["id"]
    status = row.get("status")
    require(set(row) == {"id", "source", "evidence_ref", "actual", "status"},
            f"{key} requires id, source, evidence_ref, actual and status")
    require(status in ("observed", "unsupported", "not_tested", "instruction_only", "human_gated"),
            f"{key} has an invalid status")
    actual, expected = row["actual"], case["expected"]
    require(isinstance(actual, dict) and set(actual) == set(expected),
            f"{key} observation fields must match the worksheet")
    if status != "observed":
        require(all(v is None for v in actual.values()) and row["source"] is None,
                f"{key} cannot hide results under a gap status")
        require(row["evidence_ref"] is None or text(row["evidence_ref"]), f"{key} invalid reference")
        return {"status": status}
    source = SOURCES[case["kind"]]
    require(row["source"] == source and text(row["evidence_ref"]),
            f"{key} requires {source} and an evidence reference")
    # Python considers False equal to 0. Observations must also match JSON types.
    require(all(type(actual[k]) is type(v) for k, v in expected.items()),
            f"{key} has incomplete or incorrectly typed observations")
    differences = [k for k, value in expected.items() if actual[k] != value]
    return {"status": "mismatch" if differences else "matched", "differences": differences}


def assess(scenarios, packet):
    require(isinstance(packet, dict) and set(packet) ==
            {"version", "profile", "scope", "workspace", "observations"}, "Invalid worksheet")
    profile = packet["profile"]
    require(packet["version"] == VERSION,
            f"Expected worksheet version {VERSION}. Use the original kit or generate a new plan.")
    require(profile in PROFILES, "Unknown profile")
    scope = packet["scope"]
    require(isinstance(scope, dict) and set(scope) == set(SCOPE_FIELDS)
            and all(text(v) for v in scope.values()), "Complete the worksheet scope")
    try:
        timestamp = datetime.fromisoformat(scope["tested_at"].replace("Z", "+00:00"))
        require(timestamp.utcoffset() is not None, "Missing time zone")
    except ValueError:
        raise ValueError("Use an ISO 8601 test time with a time zone") from None

    active = selected(scenarios, profile)
    require(active, "Empty assessment scope")
    observed = {}
    require(isinstance(packet["observations"], list), "Expected an observations list")
    for row in packet["observations"]:
        key = row.get("id") if isinstance(row, dict) else None
        require(text(key) and key in active and key not in observed,
                "Unknown, out-of-scope or duplicate observation")
        observed[key] = compare(active[key], row)

    results = []
    for key, case in active.items():
        result = observed.get(key, {"status": "not_tested"})
        results.append({"id": key, "kind": case["kind"], "criteria": case["criteria"], **result})

    snapshot = packet["workspace"]
    issues = workspace.check(snapshot, profile) if snapshot is not None else []
    config = "not_tested" if snapshot is None else ("mismatch" if issues else "matched")
    statuses = {r["status"] for r in results} | {config}
    outcome = ("mismatch" if "mismatch" in statuses else
               "matched" if statuses == {"matched"} else "incomplete")
    # Never echo packet contents, opaque references, paths or supplied values.
    report = {"version": VERSION, "mode": "observation_comparison", "profile": profile,
              "outcome": outcome, "configuration": {"status": config, "defects": issues},
              "results": results, "outside_profile": sorted(
                  c["id"] for c in scenarios["cases"] if c["id"] not in active),
              "limitation": "Only selected fields compared. Evidence requires independent review."}
    return report, {"matched": 0, "mismatch": 1, "incomplete": 3}[outcome]
