import unittest
from study_session import INTAKE, next_questions, allocation, readiness_rows, block_plan


class IntakeTests(unittest.TestCase):
    def test_exactly_ten_distinct_plain_language_fields(self):
        self.assertEqual(len(INTAKE), 10)
        self.assertEqual(len({key for key, _ in INTAKE}), 10)

    def test_discover_before_asking(self):
        self.assertEqual(next_questions({}, ["courses"], discovery_complete=False),
                         {"status": "inspect_context", "questions": []})

    def test_complete_context_asks_nothing(self):
        found = {key: "verified" for key, _ in INTAKE}
        self.assertEqual(next_questions(found, found, discovery_complete=True)["status"], "ready")

    def test_optional_gaps_and_resolved_blockers_not_asked(self):
        found = {"courses": "stated", "source_policy": "defaulted"}
        self.assertEqual(next_questions(found, ["courses", "source_policy"], discovery_complete=True)["questions"], [])

    def test_ask_only_real_blockers_in_plain_language(self):
        found = {"goal": "verified", "courses": "unknown", "sources": "inaccessible"}
        result = next_questions(found, ["goal", "courses", "sources"], discovery_complete=True)
        self.assertEqual([q["field"] for q in result["questions"]], ["courses", "sources"])
        self.assertEqual(result["status"], "ask")

    def test_conflict_and_question_limit(self):
        result = next_questions({"goal": "conflict"}, ["goal", "courses", "sources"], discovery_complete=True)
        self.assertEqual(len(result["questions"]), 2)
        self.assertEqual(result["questions"][0]["field"], "goal")

    def test_invalid_intake(self):
        for kwargs in ({"findings": {"made_up": "verified"}, "blockers": []},
                       {"findings": {"goal": "guessed"}, "blockers": []},
                       {"findings": {}, "blockers": ["made_up"]}):
            with self.assertRaises(ValueError):
                next_questions(**kwargs, discovery_complete=True)


class MultiCourseTests(unittest.TestCase):
    def test_one_through_five_courses_balanced(self):
        for n in range(1, 6):
            ids = [str(i) for i in range(n)]
            for total in (n, n + 1, 10, 100):
                plan = allocation(ids, total)
                self.assertEqual(sum(plan.values()), total)
                self.assertEqual(list(plan), ids)
                self.assertLessEqual(max(plan.values()) - min(plan.values()), 1)
                self.assertTrue(all(v > 0 for v in plan.values()))

    def test_explicit_50_50(self):
        self.assertEqual(allocation(["a", "b"], 100, counts={"a": 50, "b": 50}),
                         {"a": 50, "b": 50})

    def test_priority_order_and_rounding(self):
        self.assertEqual(allocation(["a", "b", "c"], 11, priorities={"a": 3, "b": 2, "c": 1}),
                         {"a": 5, "b": 4, "c": 2})

    def test_block_plan_preferences_and_remainder(self):
        self.assertEqual(block_plan(23, 10)["blocks"], [10,10,3])
        self.assertEqual(block_plan(8, 1)["blocks"], [1]*8)
        self.assertEqual(block_plan(29, 30)["blocks"], [25,4])
        self.assertTrue(block_plan(29, 30)["split_large_request"])
        self.assertEqual(block_plan(10, rapid=True)["blocks"], [10])
        self.assertEqual(block_plan(0, 5)["blocks"], [])
        for value in (False, 0, -1, 1.5, "5"):
            with self.assertRaises(ValueError): block_plan(10, value)

    def test_no_silent_drop_or_duplicate(self):
        for courses, total in (([], 10), (["a"] * 2, 10), (list("abcdef"), 10),
                               (list("abc"), 2), ([""], 10), (["a"], True)):
            with self.assertRaises(ValueError):
                allocation(courses, total)

    def test_invalid_allocations(self):
        for kwargs in ({"counts": {"a": 8}}, {"counts": {"a": 0, "b": 10}},
                       {"counts": {"a": 4, "b": 4}}, {"priorities": {"a": 0, "b": 1}}):
            with self.assertRaises(ValueError):
                allocation(["a", "b"], 10, **kwargs)

    def test_layout_sizes_and_narrow_fallback(self):
        for n, expected in enumerate(([1], [2], [2, 1], [2, 2], [2, 2, 1]), 1):
            ids = [str(i) for i in range(n)]
            self.assertEqual([len(row) for row in readiness_rows(ids)], expected)
            self.assertEqual([len(row) for row in readiness_rows(ids, narrow=True)], [1] * n)

    def test_accuracy_and_unknown(self):
        rows = readiness_rows(["a", "b", "c", "d"], {"a": (18, 25), "b": (0, 4), "c": (0, 0)})
        self.assertEqual([cell["label"] for row in rows for cell in row],
                         ["72%", "0%", "Calibrating", "Calibrating"])
        self.assertIsNone(rows[1][1]["scored"])

    def test_pause_courses_retains_source_totals(self):
        totals = {"a": (1, 2), "b": (3, 4), "c": (7, 8)}
        original = dict(totals)
        self.assertEqual(readiness_rows(["c"], totals)[0][0]["label"], "88%")
        self.assertEqual(totals, original)
        self.assertEqual(readiness_rows(["a", "b", "c"], totals)[0][1]["label"], "75%")

    def test_invalid_totals(self):
        for pair in ((2, 1), (-1, 1), (1, -2), (True, 1), (1, 2.5)):
            with self.assertRaises(ValueError):
                readiness_rows(["a"], {"a": pair})


if __name__ == "__main__":
    unittest.main()
