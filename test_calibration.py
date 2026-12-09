import copy
import unittest

from readiness import Invalid, score
from test_readiness import blueprint, event, observed


class CalibrationTests(unittest.TestCase):
    def run_score(self, *events, b=None):
        b = blueprint() if b is None else b
        return score(b, observed(b, *events))

    def test_zero_evidence_is_calibrating(self):
        c = self.run_score()["calibration"]
        self.assertIsNone(c["distinct_item_accuracy"]["percent"])
        self.assertEqual(c["evidence_stage"], "calibrating")
        self.assertEqual(c["coverage"]["untested_skills"], 5)
        self.assertEqual(c["confidence"]["by_confidence"]["sure"]["attempted"], 0)

    def test_accuracy_ring_separate_from_scope(self):
        c = self.run_score(event(1, 1))["calibration"]
        self.assertEqual(c["distinct_item_accuracy"]["percent"], 100)
        self.assertEqual(c["coverage"]["tested_percent_of_mapped"], 20)
        self.assertEqual(c["coverage"]["confirmed_percent_of_mapped"], 0)
        self.assertEqual(c["evidence_stage"], "coverage_incomplete")

    def test_confidence_buckets_no_guess_inference(self):
        c = self.run_score(event(1, 1, result="incorrect", confidence="sure"),
                           event(2, 2, confidence="guess"),
                           event(3, 3, confidence="unsure"),
                           event(4, 4, confidence=None))["calibration"]
        s = c["confidence"]
        self.assertEqual(s["confidently_wrong"], 1)
        self.assertEqual(s["correct_guesses"], 1)
        self.assertEqual(s["correct_unsure"], 1)
        self.assertEqual(s["unknown_confidence"], 1)
        self.assertEqual(s["by_confidence"]["guess"]["attempted"], 1)
        self.assertEqual(c["distinct_item_accuracy"]["percent"], 75)

    def test_novel_retest_preserves_first_exposure_denominator(self):
        a = event(1, 1, confidence="unsure")
        r = event(2, 4, kind="retest")
        c = self.run_score(a, r)["calibration"]
        self.assertEqual(c["first_exposure_accuracy"]["attempted"], 1)
        self.assertEqual(c["changed_case_retest_accuracy"]["attempted"], 1)
        self.assertEqual(c["distinct_item_accuracy"]["attempted"], 2)
        self.assertEqual(c["coverage"]["confirmed_mastered_skills"], 1)

    def test_same_family_distinct_retest_not_verified_changed_case(self):
        c = self.run_score(event(1, 1), event(2, 4, kind="retest", family="family1"))["calibration"]
        self.assertEqual(c["distinct_retest_item_accuracy"]["attempted"], 1)
        self.assertEqual(c["changed_case_retest_accuracy"]["attempted"], 0)
        self.assertEqual(c["retest_without_verified_case_change_accuracy"]["attempted"], 1)
        self.assertEqual(c["coverage"]["confirmed_mastered_skills"], 0)

    def test_retest_without_prior_evidence_not_verified_changed_case(self):
        c = self.run_score(event(1, 1, kind="retest"))["calibration"]
        self.assertEqual(c["distinct_retest_item_accuracy"]["attempted"], 1)
        self.assertEqual(c["changed_case_retest_accuracy"]["attempted"], 0)
        self.assertEqual(c["retest_without_verified_case_change_accuracy"]["attempted"], 1)

    def test_repeat_duplicate_withdrawal_add_nothing(self):
        a = event(1, 1, result="incorrect")
        repeat = event(2, 4, item="item1", family="family1", kind="retest")
        withdrawn = event(3, 6, kind="withdrawn", result=None, confidence=None)
        self.assertEqual(self.run_score(a), self.run_score(a, copy.deepcopy(a), repeat, withdrawn))

    def test_confidently_wrong_ready_repair_flag(self):
        a = event(1, 1, result="incorrect")
        b = event(2, 2, skill="sort", result="incorrect", confidence="unsure")
        q = [x for x in self.run_score(a, b)["next_queue"] if x["phase"] == "final_review_repair"]
        self.assertEqual(q[0]["skill"], "sequence")
        self.assertEqual(q[0]["confidence_signal"], "confidently_wrong")
        self.assertEqual(q[1]["confidence_signal"], "incorrect")

    def test_unknown_complete_and_partial_scope(self):
        b = blueprint(False)
        b["sections"] = [s for s in b["sections"] if s["skills"]]
        self.assertEqual(self.run_score(b=b)["calibration"]["coverage"]["scope_status"], "unknown")
        b["scope_status"] = "complete"
        self.assertEqual(self.run_score(b=b)["calibration"]["coverage"]["scope_status"], "complete")
        b["sections"].append({"id":"unmapped","source":"official-demo","points":None,"skills":[]})
        self.assertEqual(self.run_score(b=b)["calibration"]["coverage"]["scope_status"], "partial")
        b["scope_status"] = "made_up"
        with self.assertRaises(Invalid):
            self.run_score(b=b)

    def test_highest_stage_never_claims_whole_exam(self):
        b = blueprint(False)
        b["sections"] = [{"id":"one","source":"official-demo","points":None,
                          "skills":[{"id":"sequence","sources":["approved-practice"]}]}]
        c = self.run_score(event(1, 1), event(2, 4, kind="retest"), b=b)["calibration"]
        self.assertEqual(c["evidence_stage"], "mapped_skills_confirmed")
        self.assertEqual(c["coverage"]["scope_status"], "unknown")

    def test_latest_wrong_revokes_confirmation_without_erasing_accuracy(self):
        c = self.run_score(event(1, 1), event(2, 4, kind="retest"),
                           event(3, 8, kind="retest", result="incorrect"))["calibration"]
        self.assertEqual(c["coverage"]["confirmed_mastered_skills"], 0)
        self.assertEqual(c["distinct_item_accuracy"]["correct"], 2)
        self.assertEqual(c["distinct_item_accuracy"]["attempted"], 3)
        self.assertEqual(c["confidence"]["confidently_wrong"], 1)


if __name__ == "__main__":
    unittest.main()
