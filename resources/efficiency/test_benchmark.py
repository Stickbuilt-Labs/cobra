import asyncio
import unittest
from copy import deepcopy

from benchmark import CASE, accepted, run


class BenchmarkTest(unittest.TestCase):
    def test_incomplete_or_stale(self):
        for change in ({"assignees": []}, {"id": "T2"}, {"status": "planned"},
                       {"assignees": None}, {"assignees": ["Sam", "Sam"]}):
            answer = deepcopy(CASE["expected"])
            answer[0].update(change)
            self.assertFalse(accepted(answer))
        self.assertFalse(accepted(CASE["expected"][:-1]))
        self.assertFalse(accepted([{}, {}, {}]))

    def test_all_assignees(self):
        answer = deepcopy(CASE["expected"])
        answer[-1]["assignees"].reverse()
        self.assertTrue(accepted(answer))
        answer[-1]["assignees"].pop()
        self.assertFalse(accepted(answer))

    def test_crossed_conditions(self):
        report = asyncio.run(run(2))
        self.assertEqual(len(report["summary"]), 4)
        self.assertEqual(len(report["trials"]), 8)
        for trial in report["trials"]:
            self.assertTrue(trial["accepted"])
            self.assertEqual(trial["tool_calls"], 3)
            self.assertIsNone(trial["input_tokens"])
            self.assertEqual(trial["cache"], "disabled")
        for schedule in ("serial", "parallel"):
            compact, full = [report["summary"][schedule + "/" + shape]
                             for shape in ("compact", "full")]
            self.assertLess(compact["median_response_bytes"], full["median_response_bytes"])
