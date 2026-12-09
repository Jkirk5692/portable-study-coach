import copy
import unittest
from readiness_index import evaluate
from test_exam_evidence import fixture,row
from test_study_focus import archive
class IndexTests(unittest.TestCase):
    def test_coverage_not_accuracy(self):
        b,i=fixture(); i["history_complete"]=True; i["rows"]=[row(1)]
        a=evaluate(b,i); self.assertEqual(a["qualified_accuracy"]["percent"],100)
        self.assertEqual(a["mapped_readiness_index"],37.5)
        y=row(2); y["target_skill"]="other"; i["rows"].append(y)
        z=evaluate(b,i); self.assertEqual(z["mapped_readiness_index"],75)
        self.assertEqual(z["whole_exam_evidence_index"],75)
    def test_quality_and_confidence(self):
        b,i=fixture(); i["rows"]=[row(1,difficulty="foundation")]
        self.assertIsNone(evaluate(b,i)["mapped_readiness_index"])
        x=row(2); x["attempt"]["confidence"]="guess"; i["rows"]=[x]
        self.assertEqual(evaluate(b,i)["mapped_readiness_index"],0)
        x["attempt"]["confidence"]=None
        self.assertEqual(evaluate(b,i)["mapped_readiness_index"],12.5)
        x["attempt"]["confidence"]="unsure"
        self.assertEqual(evaluate(b,i)["mapped_readiness_index"],25)
    def test_delayed_and_revoked(self):
        b,i=fixture(); i["rows"]=[row(1),row(3,kind="retest")]
        self.assertEqual(evaluate(b,i)["retained_skills"],1)
        i["rows"].append(row(4,result="incorrect"))
        self.assertEqual(evaluate(b,i)["mapped_readiness_index"],0)
    def test_same_family_and_short_delay(self):
        b,i=fixture(); x=row(1,result="incorrect"); y=row(3,kind="retest")
        y["attempt"]["case_family"]=x["attempt"]["case_family"]; i["rows"]=[x,y]
        self.assertEqual(evaluate(b,i)["mapped_readiness_index"],0)
        b,i=fixture(); b["minimum_delay_minutes"]=180; i["rows"]=[row(1),row(2,kind="retest")]
        self.assertEqual(evaluate(b,i)["retained_skills"],0)
    def test_untimed_no_mastery_or_fabricated_order(self):
        b,i=fixture()
        r=evaluate(b,i,[archive("old")])
        self.assertEqual(r["mapped_readiness_index"],12.5)
        self.assertEqual(r["retained_skills"],0)
        i["rows"]=[row(1,result="incorrect")]
        self.assertEqual(evaluate(b,i,[archive("old")])["mapped_readiness_index"],0)
    def test_scope_and_weights(self):
        b,i=fixture(); b["total_points"]=10; b["sections"][0]["points"]=7
        b["sections"].append({"id":"gap","source":"current","points":3,"skills":[]})
        i["rows"]=[row(1)]
        r=evaluate(b,i); self.assertEqual(r["assessment_weight_mapped_percent"],70)
        self.assertEqual(r["scope_status"],"partial"); self.assertIsNone(r["whole_exam_evidence_index"])
        b,i=fixture(); b["total_points"]=10
        other=b["sections"][0]["skills"].pop(); b["sections"][0]["points"]=8
        b["sections"].append({"id":"smaller","source":"current","points":2,"skills":[other]})
        i["rows"]=[row(1)]; self.assertEqual(evaluate(b,i)["mapped_readiness_index"],60)
    def test_digest_and_no_mutation(self):
        b,i=fixture(); i["rows"]=[row(1)]; old=copy.deepcopy(i)
        a=evaluate(b,i); self.assertEqual(i,old)
        i["rows"][0]["attempt"]["confidence"]="unsure"
        self.assertNotEqual(a["evidence_sha256"],evaluate(b,i)["evidence_sha256"])
if __name__=="__main__": unittest.main()
