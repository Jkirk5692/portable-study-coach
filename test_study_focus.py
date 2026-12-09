import unittest
from copy import deepcopy
from exam_evidence import FLAGS
from study_focus import merge_archives, rank_focus, feedback_summary
from test_exam_evidence import fixture, row
from readiness import Invalid

def archive(i, result="correct", difficulty="applied"):
    return {"course":"demo","revision":"old","item_id":i,"locator":"fictional slide 1",
            "target_skill":"skill","target_source":"current","difficulty":difficulty,
            "quality":dict.fromkeys(FLAGS,True),"result":result}

class FocusTests(unittest.TestCase):
    def test_archive_and_timed_results_no_fabricated_mastery(self):
        b,i=fixture(); i["rows"]=[row(1,revision="final")]
        a=archive("old-original","incorrect")
        r=merge_archives(b,i,[a,deepcopy(a),archive("basic",difficulty="foundation")])
        self.assertEqual(r["exam_practice_accuracy"],{"correct":1,"attempted":2,"percent":50.0})
        self.assertEqual(r["archive_unknown_confidence"],1)
        self.assertEqual(r["archive_excluded"],{"too_easy":1})
        self.assertEqual(r["confirmed_mastered_skills"],0)
        self.assertEqual(r["skills_practiced"],1)
    def test_archive_overlap_and_conflict(self):
        b,i=fixture(); i["rows"]=[row(1)]
        with self.assertRaises(Invalid): merge_archives(b,i,[archive("i1")])
        with self.assertRaises(Invalid): merge_archives(b,i,[archive("a"),archive("a","incorrect")])
    def test_ready_focus_and_hold(self):
        def item(d,signal,state="ready",emphasis=10):
            return dict(decision=d,section="s",emphasis=emphasis,signal=signal,state=state)
        r=rank_focus([item("a","correct_sure"),item("b","confidently_wrong"),item("c","untested"),
                      item("d","incorrect","cooldown"),item("e","mastered")])
        self.assertEqual([x["decision"] for x in r["ready"]],["b","c","a"])
        self.assertEqual(len(r["held"]),2)
    def test_feedback_keeps_confidence_separate(self):
        r=feedback_summary([{"result":"incorrect","confidence":"sure"},
                            {"result":"correct","confidence":"guess"},
                            {"result":"correct","confidence":"unsure"}])
        self.assertEqual(r["accuracy"]["correct"],2)
        self.assertEqual(r["confidence"]["confidently_wrong"],1)
        self.assertEqual(r["confidence"]["correct_guesses"],1)
        self.assertEqual(r["confidence"]["correct_unsure"],1)
if __name__=="__main__":
    unittest.main()
