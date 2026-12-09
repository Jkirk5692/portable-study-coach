import copy
import unittest
from exam_evidence import reconcile, FLAGS
from readiness import Invalid

def fixture():
    bp = {"course":"demo","revision":"final","sources":["current"],"total_points":None,
          "minimum_delay_minutes":60,"repair_limit":3,"scope_status":"complete",
          "sections":[{"id":"unit","source":"current","points":None,
                       "skills":[{"id":"skill","sources":["current"]},{"id":"other","sources":["current"]}]}]}
    inv = {"course":"demo","revision":"final","as_of":"2042-01-02T12:00:00Z",
           "history_complete":False,"rows":[]}
    return bp,inv

def row(i, *, revision="old", result="correct", difficulty="applied", kind="first"):
    return {"course":"demo","revision":revision,"locator":"fictional slide 1",
            "target_skill":"skill","target_source":"current","difficulty":difficulty,
            "quality":dict.fromkeys(FLAGS,True),
            "attempt":{"attempt_id":f"a{i}","item_id":f"i{i}","skill":"old-skill",
                       "case_family":f"family{i}","source":"old-source",
                       "at":f"2042-01-01T{i:02}:00:00Z","kind":kind,
                       "result":result,"confidence":"sure"}}

class ExamTests(unittest.TestCase):
    def test_historical_and_current_wrong_and_right(self):
        b,i=fixture(); i["rows"]=[row(1),row(2,revision="final",result="incorrect")]
        original=copy.deepcopy(i)
        r=reconcile(b,i)
        self.assertEqual(r["exam_practice_accuracy"],{"correct":1,"attempted":2,"percent":50.0})
        self.assertEqual((r["eligible_historical"],r["eligible_current"]),(1,1))
        self.assertEqual(i,original)
        self.assertFalse(r["history_complete"])
    def test_quality_gate_equal_for_wrong_and_right(self):
        b,i=fixture()
        for j, flag in enumerate(FLAGS,1):
            x=row(j); x["quality"][flag]=False; i["rows"].append(x)
            y=row(j+8,result="incorrect"); y["quality"][flag]=False; i["rows"].append(y)
        i["rows"].extend([row(16,difficulty="foundation"),row(17,difficulty="foundation",result="incorrect")])
        r=reconcile(b,i)
        self.assertIsNone(r["exam_practice_accuracy"]["percent"])
        self.assertEqual(sum(r["excluded"].values()),16)
    def test_duplicate_and_conflicting_attempt(self):
        b,i=fixture(); x=row(1); i["rows"]=[x,copy.deepcopy(x)]
        self.assertEqual(reconcile(b,i)["exam_practice_accuracy"]["attempted"],1)
        i["rows"][1]["attempt"]["result"]="incorrect"
        with self.assertRaises(Invalid): reconcile(b,i)
    def test_later_retry_never_replaces_first(self):
        b,i=fixture(); x=row(1,result="incorrect",difficulty="foundation")
        y=copy.deepcopy(x); y["attempt"].update(at="2042-01-01T04:00:00Z",attempt_id="retry",kind="retest",result="correct")
        y["difficulty"]="challenging"; i["rows"]=[y,x]
        r=reconcile(b,i)
        self.assertIsNone(r["exam_practice_accuracy"]["percent"])
        self.assertEqual(r["excluded"],{"same_item_repeat":1,"too_easy":1})
    def test_changed_case_preserves_actual_delayed_mastery(self):
        b,i=fixture(); i["rows"]=[row(1),row(3,revision="final",kind="retest")]
        r=reconcile(b,i)
        self.assertEqual(r["qualified_evidence"]["confirmed_mastered_skills"],1)
        self.assertEqual(r["qualified_evidence"]["tested_skills"],1)
    def test_unmapped_and_off_course_excluded(self):
        b,i=fixture(); x=row(1); x["target_source"]="unknown"
        y=row(2); y["course"]="different"; i["rows"]=[x,y]
        self.assertEqual(reconcile(b,i)["excluded"],{"off_scope":1,"unmapped":1})
    def test_missing_review_never_assumed(self):
        b,i=fixture(); x=row(1); del x["quality"]["reviewed"]; i["rows"]=[x]
        with self.assertRaises(Invalid): reconcile(b,i)

if __name__=="__main__":
    unittest.main()
