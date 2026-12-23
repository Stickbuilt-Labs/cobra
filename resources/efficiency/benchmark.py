"""Offline tool benchmark. No credentials, provider requests or network I/O."""
import argparse
import asyncio
import json
import random
from itertools import product
from pathlib import Path
from statistics import median
from time import perf_counter

CASE = json.loads(Path(__file__).with_name("fixture.json").read_text())
FIELDS = ("id", "status", "assignees")


def project(record):
    return {key: record[key] for key in FIELDS}


def accepted(answer):
    if not isinstance(answer, list) or len(answer) != len(CASE["expected"]):
        return False
    for row, expected in zip(answer, CASE["expected"]):
        if not isinstance(row, dict) or set(row) != set(FIELDS):
            return False
        names = row["assignees"]
        if not isinstance(names, list) or not all(isinstance(x, str) for x in names):
            return False
        if dict(row, assignees=sorted(names)) != expected:
            return False
    return True


def size(data):
    return len(json.dumps(data, ensure_ascii=False, separators=(",", ":")).encode())


async def trial(schedule, shape):
    source = {row["id"]: row for row in CASE["records"]}
    durations = []

    async def read(key):
        start = perf_counter()
        await asyncio.sleep(0.01)  # Artificial read latency, identical for every item
        row = source[key]
        output = project(row) if shape == "compact" else row
        durations.append((perf_counter() - start) * 1000)
        return output

    start = perf_counter()
    if schedule == "parallel":
        rows = await asyncio.gather(*(read(key) for key in CASE["ids"]))
    else:
        rows = [await read(key) for key in CASE["ids"]]
    tool_ms = (perf_counter() - start) * 1000
    answer = [project(row) for row in rows]
    return dict(schedule=schedule, shape=shape, accepted=accepted(answer),
                tool_calls=len(rows), tool_wall_ms=tool_ms, tool_sum_ms=sum(durations),
                response_bytes=sum(map(size, rows)), answer_bytes=size(answer),
                elapsed_ms=(perf_counter() - start) * 1000, model_calls=0,
                input_tokens=None, output_tokens=None, cached_tokens=None,
                reasoning_tokens=None, cost=None, cache="disabled")


async def run(repeats):
    rng = random.Random(42)
    arms = list(product(("serial", "parallel"), ("full", "compact")))
    trials = []
    for i in range(repeats):
        rng.shuffle(arms)
        for schedule, shape in arms:
            trials.append(dict(repeat=i + 1, **await trial(schedule, shape)))
    summary = {}
    for schedule, shape in sorted(arms):
        rows = [r for r in trials if (r["schedule"], r["shape"]) == (schedule, shape)]
        summary[f"{schedule}/{shape}"] = {
            "accepted": sum(r["accepted"] for r in rows), "attempts": len(rows),
            "median_tool_wall_ms": round(median(r["tool_wall_ms"] for r in rows), 3),
            "median_response_bytes": median(r["response_bytes"] for r in rows)}
    return dict(version=CASE["version"], mode="synthetic", summary=summary, trials=trials)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--repeats", type=int, default=10)
    parser.add_argument("--score", type=Path, help="Check one JSON answer without timing")
    args = parser.parse_args()
    if args.score:
        ok = accepted(json.loads(args.score.read_text()))
        print(json.dumps(dict(accepted=ok)))
    else:
        if not 1 <= args.repeats <= 1000:
            parser.error("Choose 1 to 1000 repeats")
        report = asyncio.run(run(args.repeats))
        print(json.dumps(report, indent=2))
        ok = all(t["accepted"] for t in report["trials"])
    raise SystemExit(0 if ok else 1)
