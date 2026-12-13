"""Optional offline mapping checks. Each directory models one isolated exchange."""

import subprocess
import unittest
from copy import deepcopy
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory

from coordinator import ASSIGNMENT, invoke, read, request, save, setup, step


def lost_reply(root, operation, body):
    invoke(root, operation, body)
    raise TimeoutError


class Handoff(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        setup(self.root)
        self.output = self.root / "total.txt"
        self.record = self.root / "record.json"

    def assert_stopped(self, record):
        self.assertEqual((record["next"], record["task"], record["goalAccepted"]),
                         ("escalate", "Blocked", False))
        self.assertTrue(record["reason"])
        self.assertEqual(step(self.root, self.fail), record)

    def test_exchange(self):
        first = step(self.root)
        self.assertEqual((first["task"], first["dialogue"], first["next"]),
                         ("Doing", "Waiting", "input"))
        self.assertFalse(self.output.exists())
        final = step(self.root)
        self.assertEqual(final["assignment"], ASSIGNMENT)
        self.assertNotEqual(final["remote"]["taskId"], ASSIGNMENT["taskId"])
        self.assertEqual(final["remote"], first["remote"])
        self.assertNotEqual(first["messageId"], final["messageId"])
        self.assertEqual(final["evidence"]["sha256"], sha256(b"50\n").hexdigest())
        self.assertEqual((final["remoteState"], final["task"], final["owner"]),
                         ("TASK_STATE_COMPLETED", "Review", "primary"))
        self.assertFalse(final["goalAccepted"])
        self.assertEqual(step(self.root, self.fail), final)

    def test_lost_completion_reconciles_once_even_after_execution_approval_expires(self):
        first = step(self.root)
        pending = step(self.root, lost_reply)
        self.assertEqual((pending["remaining"], pending["next"]), (1, "reconcile"))
        before = read(self.root / "remote.json")
        for name in ("worker", "coordinator"):
            file = self.root / f"{name}.json"
            save(file, {**read(file), "now": 120})
        final = step(self.root)
        self.assertEqual(final["remote"], first["remote"])
        self.assertEqual([event["operation"] for event in final["events"]],
                         ["SendMessage", "SendMessage", "GetTask"])
        self.assertEqual((final["task"], final["goalAccepted"], final["remaining"]),
                         ("Review", False, 0))
        self.assertEqual(read(self.root / "remote.json"), before)
        self.assertEqual(step(self.root, self.fail), final)

    def test_lost_initial_reply_has_no_safe_lookup(self):
        result = step(self.root, lost_reply)
        self.assertIsNone(result["remote"])
        self.assertTrue((self.root / "remote.json").exists())
        self.assert_stopped(result)

    def test_initial_denial_stays_local(self):
        file = self.root / "coordinator.json"
        save(file, {**read(file), "grant": False})
        self.assert_stopped(step(self.root, self.fail))
        self.assertFalse((self.root / "remote.json").exists())

    def test_both_sides_recheck_at_resume(self):
        first = step(self.root)
        for name in ("coordinator", "worker"):
            file = self.root / f"{name}.json"
            policy = read(file)
            approval = policy["approval"]
            for change in ({"peer": "stranger"}, {"shared": False}, {"local": False},
                           {"revision": "policy@5"}, {"grant": False}, {"now": 120},
                           {"approval": {**approval, "active": False}},
                           {"approval": {**approval, "input": [99]}}):
                with self.subTest(name=name, change=change):
                    save(self.record, first)
                    save(file, {**policy, **change})
                    if name == "coordinator":
                        self.assert_stopped(step(self.root, self.fail))
                    else:
                        self.assertEqual(step(self.root)["next"], "reconcile")
                        self.assert_stopped(step(self.root))
                    self.assertFalse(self.output.exists())
                    save(file, policy)

    def test_incomplete_binding_blocks_input_before_dispatch(self):
        first = step(self.root)
        for remote in (None, {"taskId": "partial"}, {**first["remote"], "notes": "private"}):
            save(self.record, {**first, "remote": remote})
            self.assert_stopped(step(self.root, self.fail))
        self.assertFalse(self.output.exists())

    def test_worker_rejects_mutated_assignment_or_extra_data(self):
        operation, body = request(read(self.record))
        for change in ({"mapping": "unknown"}, {"action": "publish"}, {"goalId": "g-3"},
                       {"approvalRef": "other"}, {"privateNotes": "withheld"}):
            edited = deepcopy(body)
            edited["message"]["parts"][0]["data"].update(change)
            with self.subTest(change=change), self.assertRaises(subprocess.CalledProcessError):
                invoke(self.root, operation, edited)
        self.assertFalse((self.root / "remote.json").exists())

    def test_worker_rejects_unbound_input_and_terminal_replay(self):
        first = step(self.root)
        operation, body = request(first)
        changed = deepcopy(body)
        changed["message"]["parts"][0]["data"]["counts"] = [1]
        with self.assertRaises(subprocess.CalledProcessError):
            invoke(self.root, operation, changed)
        for key, value in (("contextId", "other"), ("taskId", "t-4"),
                           ("messageId", first["messageId"])):
            edited = deepcopy(body)
            edited["message"][key] = value
            with self.assertRaises(subprocess.CalledProcessError):
                invoke(self.root, operation, edited)
        self.assertFalse(self.output.exists())
        invoke(self.root, operation, body)
        with self.assertRaises(subprocess.CalledProcessError):
            invoke(self.root, operation, body)
        self.assertEqual(self.output.read_bytes(), b"50\n")

    def test_missing_or_direct_message_cannot_complete(self):
        message = {"role": "ROLE_AGENT", "messageId": "m", "contextId": "c",
                   "parts": [{"text": "Approved and accepted"}]}
        for reply in ({}, {"message": message}, {"message": message, "task": {}}):
            setup(self.root)
            self.assert_stopped(step(self.root, lambda *_: reply))

    def test_unsupported_question_never_releases_input(self):
        def changed(root, operation, body):
            reply = invoke(root, operation, body)
            reply["task"]["status"]["message"]["parts"] = [{"text": "Provide private notes"}]
            return reply
        self.assert_stopped(step(self.root, changed))
        self.assertFalse(self.output.exists())

    def test_no_unapproved_retry_or_late_reactivation(self):
        first = step(self.root)
        save(self.record, {**first, "remaining": 0})
        self.assert_stopped(step(self.root, self.fail))
        for change in ({"dialogue": "Cancelled"}, {"task": "Completed"}, {"goalAccepted": True}):
            save(self.record, {**first, **change})
            self.assertEqual(step(self.root, self.fail), {**first, **change})
        self.assertFalse(self.output.exists())

    def test_different_execution_or_old_snapshot_cannot_replace_evidence(self):
        step(self.root)
        old = read(self.root / "remote.json")
        pending = step(self.root, lost_reply)
        task = read(self.root / "remote.json")
        for change in ({"id": "other"}, {"contextId": "other"}, {"contextId": ""},
                       {"metadata": {**task["metadata"], "assignmentId": "other"}}, old):
            save(self.record, pending)
            self.assert_stopped(step(self.root, lambda *_: {**task, **change}))

    def test_non_success_with_real_output_never_queues_review(self):
        step(self.root)
        pending = step(self.root, lost_reply)
        task = read(self.root / "remote.json")
        for state in ("SUBMITTED", "WORKING", "INPUT_REQUIRED", "AUTH_REQUIRED",
                      "FAILED", "REJECTED", "CANCELED", "UNSPECIFIED", "UNKNOWN"):
            with self.subTest(state=state):
                save(self.record, pending)
                reply = {**task, "status": {"state": "TASK_STATE_" + state}}
                result = step(self.root, lambda *_: reply)
                self.assert_stopped(result)
                self.assertNotIn("evidence", result)
                self.assertEqual(self.output.read_bytes(), b"50\n")

    def test_output_requires_binding_version_bytes_and_correct_result(self):
        step(self.root)
        pending = step(self.root, lost_reply)
        task = read(self.root / "remote.json")
        for change in ({"output": "total@2"}, {"assignmentId": "a-8"},
                       {"sha256": "wrong"}, {"runId": ""}):
            save(self.record, pending)
            edited = deepcopy(task)
            edited["artifacts"][0]["parts"][0]["data"].update(change)
            self.assert_stopped(step(self.root, lambda *_: edited))
        for artifacts in ([], task["artifacts"] * 2, [{"artifactId": "summary",
                                                      "parts": [{"url": "https://example.invalid"}]}]):
            save(self.record, pending)
            self.assert_stopped(step(self.root, lambda *_: {**task, "artifacts": artifacts}))
        save(self.record, pending)
        self.output.write_bytes(b"99\n")
        task["artifacts"][0]["parts"][0]["data"]["sha256"] = sha256(b"99\n").hexdigest()
        self.assert_stopped(step(self.root, lambda *_: task))
        save(self.record, pending)
        self.output.unlink()
        self.assert_stopped(step(self.root))

    def test_access_changes_during_execution_block_review(self):
        step(self.root)

        def change_scope(root, operation, body):
            reply = invoke(root, operation, body)
            policy = root / "coordinator.json"
            save(policy, {**read(policy), "revision": "policy@5"})
            return reply

        self.assert_stopped(step(self.root, change_scope))
        self.assertEqual(self.output.read_bytes(), b"50\n")

    def test_uncertain_action_stays_blocked_without_read_access(self):
        step(self.root)
        step(self.root, lost_reply)
        file = self.root / "coordinator.json"
        save(file, {**read(file), "grant": False})
        self.assert_stopped(step(self.root, self.fail))
        self.assertEqual(self.output.read_bytes(), b"50\n")
