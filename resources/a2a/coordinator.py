"""Run one synthetic COBRA assignment inside a new temporary directory."""

import argparse
import json
import subprocess
from copy import deepcopy
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
from uuid import uuid4

HERE = Path(__file__).resolve().parent
FIXTURE = json.loads((HERE / "fixture.json").read_text(encoding="utf-8"))
ASSIGNMENT = FIXTURE["assignment"]
COUNTS = FIXTURE["input"]
STATES = {f"TASK_STATE_{name}" for name in (
    "SUBMITTED", "WORKING", "INPUT_REQUIRED", "AUTH_REQUIRED",
    "FAILED", "REJECTED", "CANCELED", "COMPLETED",
)}


class Blocked(Exception):
    """A named condition needs an authorized coordinator's attention."""


def require(condition, reason):
    if not condition:
        raise Blocked(reason)


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def save(path, data):
    # Single writer for this drill. Replace the whole checkpoint before dispatch.
    temp = path.with_suffix(".tmp")
    temp.write_text(json.dumps(data), encoding="utf-8")
    temp.replace(path)


def setup(root):
    # Independent, editable copies of a pre-approved test decision, outside A2A.
    for name, peer in [("worker", "secondary"), ("coordinator", "counter")]:
        save(root / f"{name}.json", {
            "peer": peer, "local": True, "shared": True, "revision": "policy@4",
            "now": 100, "grant": True,
            "approval": {"id": "ok-1", "expires": 120, "active": True, **FIXTURE},
        })
    save(root / "record.json", {
        "assignment": ASSIGNMENT, "task": "Doing", "goalAccepted": False,
        "dialogue": "Ready", "owner": "secondary", "next": "assign",
        "remaining": 3, "events": [], "remote": None,
    })


def authorize(root, record, sending):
    policy = read(root / "coordinator.json")
    require(policy["peer"] == ASSIGNMENT["worker"], "unrecognized peer")
    require(policy["local"] is True and policy["shared"] is True
            and policy["grant"] is True, "scope denied")
    require(policy["revision"] == ASSIGNMENT["governance"]
            and record["assignment"] == ASSIGNMENT, "changed scope or revision")
    if sending:
        approval = policy["approval"]
        require(approval["id"] == ASSIGNMENT["approvalRef"]
                and approval["active"] is True
                and type(policy["now"]) is int and type(approval["expires"]) is int
                and policy["now"] < approval["expires"]
                and approval["assignment"] == ASSIGNMENT
                and approval["input"] == COUNTS, "approval unavailable")


def request(record):
    """Use only the agreed projection. Keep local policy and receipt fields private."""
    remote = record["remote"]
    if record["next"] != "assign":
        require(isinstance(remote, dict) and set(remote) == {"taskId", "contextId"}
                and all(map(identifier, remote.values())), "missing remote binding")
    if record["next"] == "reconcile":
        return "GetTask", {"id": remote["taskId"], "historyLength": 0}
    data = ASSIGNMENT
    message = {"messageId": str(uuid4()), "role": "ROLE_USER"}
    if record["next"] == "input":
        message.update(remote)
        data = {"assignmentId": ASSIGNMENT["assignmentId"], "counts": COUNTS}
    message["parts"] = [{"mediaType": "application/json", "data": deepcopy(data)}]
    return "SendMessage", {"message": message, "configuration": {"historyLength": 0}}


def invoke(root, operation, body):
    """Local test plumbing, with no transport, credentials or network access."""
    result = subprocess.run(
        ["node", str(HERE / "executor.mjs"), operation], cwd=root,
        input=json.dumps(body), text=True, capture_output=True, timeout=5, check=True,
    )
    return json.loads(result.stdout)


def identifier(value):
    return isinstance(value, str) and bool(value.strip())


def verify_output(root, task):
    # Resolve an approved version via a fixed local store, never a supplied path.
    artifact, = task["artifacts"]
    part, = artifact["parts"]
    require(artifact["artifactId"] == "summary" and set(artifact) == {"artifactId", "parts"}
            and set(part) == {"mediaType", "data"}
            and part["mediaType"] == "application/json", "unexpected artifact")
    result = part["data"]
    require(identifier(result["runId"]), "missing attribution")
    content = (root / "total.txt").read_bytes()
    require(result == {"assignmentId": ASSIGNMENT["assignmentId"],
                       "runId": result["runId"], "output": ASSIGNMENT["output"],
                       "sha256": sha256(content).hexdigest()}, "unverified output")
    require(content == f"{sum(COUNTS)}\n".encode(), "incorrect total")
    return {"artifactId": "summary", **result}


def apply_task(root, record, task, operation):
    """Bind only the reply to this checkpoint. Never accept a goal here."""
    remote = {"taskId": task["id"], "contextId": task["contextId"]}
    require(all(map(identifier, remote.values())), "missing remote identity")
    require(record["remote"] in (None, remote), "different task or context")
    require(task["metadata"] == {"assignmentId": ASSIGNMENT["assignmentId"],
                                 "messageId": record["messageId"]}, "unrelated reply")
    record["remote"] = remote
    state = task["status"]["state"]
    require(isinstance(state, str) and state in STATES, "unknown task state")
    record["events"][-1]["state"] = state
    record["remoteState"] = state
    if state in ("TASK_STATE_FAILED", "TASK_STATE_REJECTED", "TASK_STATE_CANCELED"):
        raise Blocked("remote stopped, check partial effects")
    if state == "TASK_STATE_AUTH_REQUIRED":
        raise Blocked("resolve access outside the message")
    if state in ("TASK_STATE_WORKING", "TASK_STATE_SUBMITTED"):
        require(operation == "GetTask", "unexpected progress on blocking send")
        raise Blocked("still active at final check")
    if state == "TASK_STATE_INPUT_REQUIRED":
        question = task["status"]["message"]
        require(record["stage"] == "assign" and identifier(question["messageId"])
                and question["messageId"] != record["messageId"]
                and question == {**remote, "role": "ROLE_AGENT", "messageId": question["messageId"],
                                 "parts": [{"text": "Provide counts@2"}]}, "unexpected input request")
        record.update(task="Doing", dialogue="Waiting", next="input", owner="secondary")
        return
    require(state == "TASK_STATE_COMPLETED" and record["stage"] == "input",
            "unsupported state or premature completion")
    evidence = verify_output(root, task)
    record.update(evidence=evidence, task="Review", dialogue="Review",
                  next="review", owner="primary")


def step(root, exchange=invoke):
    """One bounded turn. A replacement starts from this same saved record."""
    path = root / "record.json"
    record = read(path)
    if (record["next"] not in ("assign", "input", "reconcile") or record["goalAccepted"]
            or record["task"] in ("Completed", "Cancelled")
            or record["dialogue"] in ("Accepted", "Cancelled")):
        return record
    try:
        sending = record["next"] != "reconcile"
        require(type(record["remaining"]) is int and record["remaining"] > 0, "budget exhausted")
        authorize(root, record, sending)
        operation, body = request(record)
        if sending:
            record.update(messageId=body["message"]["messageId"], stage=record["next"])
        record["events"].append({"operation": operation, "messageId": record["messageId"],
                                 "state": "unconfirmed"})
        # If interrupted after this write, never repeat SendMessage. Without a
        # known remote ID there is no safe automatic lookup in this example.
        record["remaining"] -= 1
        record.update(task="Blocked", dialogue="Blocked", owner="secondary",
                      next="reconcile" if sending and record["remote"] else "escalate",
                      reason="outcome uncertain")
        save(path, record)
        try:
            reply = exchange(root, operation, body)
        except (OSError, subprocess.SubprocessError, ValueError):
            return record
        authorize(root, record, False)
        if sending:
            require(isinstance(reply, dict) and set(reply) == {"task"}, "no unique task reply")
            reply = reply["task"]
        apply_task(root, record, reply, operation)
        record.pop("reason")
    except (Blocked, KeyError, ValueError, TypeError, OSError) as error:
        reason = str(error) if isinstance(error, Blocked) else "invalid or unavailable evidence"
        record.update(task="Blocked", dialogue="Blocked", owner="secondary",
                      next="escalate", reason=reason)
    save(path, record)
    return record


def demo(trace=False, lose_reply=False):
    def exchange(root, operation, body):
        result = invoke(root, operation, body)
        if trace:
            print(json.dumps({"operation": operation, "request": body, "response": result}, indent=2))
        if lose_reply and operation == "SendMessage" and "taskId" in body["message"]:
            raise TimeoutError("simulate a lost completion")
        return result

    with TemporaryDirectory() as folder:
        root = Path(folder)
        setup(root)
        for _ in range(3):
            record = step(root, exchange)
            operation = record["events"][-1]["operation"] if record["events"] else "No call"
            print(f'{operation} -> {record["dialogue"]} | owner={record["owner"]} next={record["next"]}')
            if record["next"] in ("review", "escalate"):
                break
        print(json.dumps(record, indent=2))
        return 0 if record["next"] == "review" and not record["goalAccepted"] else 1


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--trace", action="store_true", help="show synthetic operation bodies")
    parser.add_argument("--lose-reply", action="store_true", help="drop the completion reply")
    raise SystemExit(demo(**vars(parser.parse_args())))
