import copy
import unittest

from readiness import Invalid, score


def blueprint(weighted=True):
    sections = [
        ("patterns", 12, ["sequence", "classify"]),
        ("data", 8, ["sort"]),
        ("shapes", 7, ["shapes"]),
        ("logic", 4, ["deduce"]),
        ("remaining_explicit_bucket", 9, []),
    ]
    return {
        "course": "fictional-weighted" if weighted else "fictional-unweighted",
        "revision": "demo-v1",
        "sources": ["official-demo", "approved-practice"],
        "minimum_delay_minutes": 120,
        "repair_limit": 2,
        "total_points": 40 if weighted else None,
        "sections": [
            {"id": sec, "source": "official-demo", "points": points if weighted else None,
             "skills": [{"id": sk, "sources": ["approved-practice"]} for sk in skills]}
            for sec, points, skills in sections
        ],
    }


def event(i, hour, *, family=None, skill="sequence", kind="first",
          result="correct", confidence="sure", item=None):
    return {"attempt_id": f"attempt{i}", "item_id": item or f"item{i}", "skill": skill,
            "case_family": family or f"family{i}", "source": "approved-practice",
            "at": f"2042-01-01T{hour:02}:00:00+00:00", "kind": kind,
            "result": result, "confidence": confidence}


def observed(b, *rows, at="2042-01-01T23:00:00+00:00"):
    return {"course": b["course"], "revision": b["revision"], "as_of": at,
            "attempts": list(rows)}


class ReadinessTest(unittest.TestCase):
    def setUp(self):
        self.b = blueprint()

    def run_score(self, *rows, **kwargs):
        return score(self.b, observed(self.b, *rows, **kwargs))

    def test_no_attempts_not_zero_accuracy(self):
        report = self.run_score()
        self.assertIsNone(report["practice_first_attempts"]["percent"])
        self.assertEqual(report["blueprint_points"]["unmapped_section_points"], 9)
        self.assertEqual(report["next_queue"][0]["section"], "patterns")

    def test_valid_delayed_novel_check_with_unsure_first(self):
        report = self.run_score(event(2, 3, kind="retest"),
                                event(1, 1, confidence="unsure"))
        self.assertEqual(report["confirmed_mastered_skills"], 1)
        self.assertEqual(report["tested_skills"], 1)
        self.assertEqual(report["practice_first_attempts"]["attempted"], 1)
        self.assertEqual(report["blueprint_points"]["section_point_values_with_any_tested_skill"], 12)
        self.assertEqual(report["blueprint_points"]["section_point_values_with_all_listed_skills_mastered"], 0)
        self.assertNotIn("sequence", [row["skill"] for row in report["next_queue"]])

    def test_one_same_family_same_item_and_early_retest_fail_mastery(self):
        for option in [event(2, 3, kind="retest", family="family1"),
                       event(2, 3, kind="retest", item="item1", family="family1"),
                       event(2, 2, kind="retest")]:
            with self.subTest(option=option):
                self.assertEqual(self.run_score(event(1, 1), option)["confirmed_mastered_skills"], 0)

    def test_delay_is_since_latest_distinct_item_not_old_first(self):
        report = self.run_score(event(1, 1), event(2, 8, kind="retest"),
                                event(3, 9, kind="retest"))
        self.assertEqual(report["confirmed_mastered_skills"], 0)

    def test_not_explicit_retest_is_not_mastery(self):
        self.assertEqual(self.run_score(event(1, 1), event(2, 5))["confirmed_mastered_skills"], 0)

    def test_latest_miss_or_guess_revokes_previous_mastery(self):
        for kwargs in ({"result": "incorrect"}, {"confidence": "guess"},
                       {"confidence": "unsure"}):
            report = self.run_score(event(1, 1), event(2, 3, kind="retest"),
                                    event(3, 8, kind="retest", **kwargs))
            self.assertEqual(report["confirmed_mastered_skills"], 0)

    def test_prior_guess_does_not_establish_independent_correct(self):
        report = self.run_score(event(1, 1, confidence="guess"), event(2, 3, kind="retest"))
        self.assertEqual(report["confirmed_mastered_skills"], 0)
        self.assertEqual(next(row["action"] for row in report["next_queue"]
                              if row["skill"] == "sequence"), "spaced_repair")
        self.assertEqual(report["practice_first_attempts"]["correct"], 1)

    def test_wrong_items_cooldown_then_pause_and_other_material_stays_ready(self):
        wrong = event(1, 1, result="incorrect")
        report = self.run_score(wrong, at="2042-01-01T02:00:00Z")
        self.assertEqual(report["next_queue"][-1]["state"], "cooldown")
        report = self.run_score(wrong, event(2, 5, kind="retest", confidence="guess"))
        self.assertEqual(report["next_queue"][-1]["state"], "pause_for_review")

    def test_withdrawn_and_duplicates_count_no_evidence(self):
        withdraw = event(2, 4, kind="withdrawn", confidence=None, result=None)
        retained = event(1, 1)
        report = self.run_score(retained, copy.deepcopy(retained), withdraw)
        self.assertEqual(report, self.run_score(retained))
        self.assertEqual(self.run_score(withdraw)["tested_skills"], 0)

    def test_same_item_repeat_not_counted_and_remap_rejected(self):
        a = event(1, 1, result="incorrect")
        b = event(2, 4, kind="retest", item="item1", family="family1")
        self.assertEqual(self.run_score(a, b), self.run_score(a))
        with self.assertRaises(Invalid):
            self.run_score(a, {**b, "case_family": "other"})

    def test_ambiguous_attempts_fail_closed(self):
        a = event(1, 1)
        variants = [
            {**a, "confidence": "guess"},
            event(2, 1),
            event(2, 4, item="item1", family="family1"),
            {**event(2, 4), "source": "official-demo"},
            {**event(2, 4), "skill": "unregistered"},
            {**event(2, 4), "at": "2042-01-02T05:00:00Z"},
            {**event(2, 4), "at": "2042-01-01T04:00:00"},
        ]
        for b in variants:
            with self.subTest(b=b), self.assertRaises(Invalid):
                self.run_score(a, b)

    def test_blueprints_require_exact_total_and_matching_revision(self):
        self.b["sections"].pop()
        with self.assertRaises(Invalid):
            self.run_score()
        self.b = blueprint()
        with self.assertRaises(Invalid):
            score(self.b, {**observed(self.b), "revision": "stale"})

    def test_unweighted_no_pseudo_points(self):
        b = blueprint(False)
        report = score(b, observed(b, event(1, 1)))
        self.assertNotIn("blueprint_points", report)
        self.assertTrue(all(row["exam_points"] is None for row in report["sections"]))
        b["sections"][0]["points"] = 10
        with self.assertRaises(Invalid):
            score(b, observed(b))

    def test_original_first_then_final_review_then_unit_followup(self):
        self.b["sections"][0]["skills"][1]["level"] = "unit_followup"
        self.b["originals"] = [{"id": "instructor1", "skill": "deduce",
                               "source": "approved-practice", "state": "available"}]
        report = self.run_score()
        self.assertEqual(report["next_queue"][0]["original"], "instructor1")
        self.assertEqual(report["next_queue"][0]["section"], "logic")
        self.assertEqual(report["next_queue"][1]["skill"], "sequence")
        self.assertEqual(report["next_queue"][-1]["phase"], "unit_followup")
        a = event(1, 1, item="instructor1", skill="deduce", confidence=None)
        after = self.run_score(a, a)
        self.assertEqual(after["original_practice"]["completed"], 1)
        self.assertEqual(after["first_attempt_confidence_unknown"], 1)
        self.assertEqual(after["practice_first_attempts"]["attempted"], 1)
        self.assertEqual(after["next_queue"][0]["skill"], "sequence")

    def test_missing_key_unavailable_are_gaps_not_misses_or_queue_blocker(self):
        self.b["originals"] = [
            {"id": "instructor1", "skill": "sequence", "source": "approved-practice",
             "state": "missing_key"},
            {"id": "instructor2", "skill": "sequence", "source": "approved-practice",
             "state": "unavailable"},
        ]
        withdrawn = event(1, 1, item="instructor1", kind="withdrawn", result=None, confidence=None)
        report = self.run_score(withdrawn)
        self.assertEqual(report["original_practice"], {"inventoried": 2, "available": 0,
                                                      "completed": 0, "source_gaps": 2})
        self.assertEqual(report["tested_skills"], 0)
        self.assertEqual(report["next_queue"][0]["phase"], "uncovered_final_review")
        self.assertEqual(len(report["original_source_gaps"]), 2)
        with self.assertRaises(Invalid):
            self.run_score(event(2, 1, item="instructor1"))

    def test_confidence_unknown_is_accuracy_not_guess_or_mastery(self):
        report = self.run_score(event(1, 1, confidence=None), event(2, 3, kind="retest"))
        self.assertEqual(report["first_attempt_confidence_unknown"], 1)
        self.assertEqual(report["practice_first_attempts"]["correct"], 1)
        self.assertEqual(report["confirmed_mastered_skills"], 0)
        self.assertEqual(next(row["action"] for row in report["next_queue"]
                              if row["skill"] == "sequence"), "independent_check")
        with self.assertRaises(Invalid):
            self.run_score(event(1, 1), event(2, 3, kind="retest", confidence=None))

    def test_original_requires_mapped_first_attempt(self):
        self.b["originals"] = [{"id": "instructor1", "skill": "deduce",
                               "source": "approved-practice", "state": "available"}]
        with self.assertRaises(Invalid):
            self.run_score(event(1, 1, item="instructor1", skill="sequence"))
        with self.assertRaises(Invalid):
            self.run_score(event(1, 1, item="instructor1", skill="deduce", kind="retest"))

    def test_report_excludes_raw_attempt_metadata(self):
        report = str(self.run_score(event(1, 1)))
        for word in ["family1", "item1", "attempt1", "2042-01-01", "approved-practice"]:
            self.assertNotIn(word, report)


if __name__ == "__main__":
    unittest.main()
