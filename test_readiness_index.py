import unittest
from copy import deepcopy
from test_exam_evidence import fixture,row
from test_study_focus import archive
from readiness_index import assess
from readiness import Invalid

class IndexTests(unittest.TestCase):
    def test_no_evidence_calibrating_and_basic_excluded(self):
        b,i=fixture(); self.assertIsNone(assess(b,i)["readiness_index"])
        i["rows"]=[row(1,difficulty="foundation")]
        self.assertIsNone(assess(b,i)["readiness_index"])
    def test_coverage_and_confidence_not_just_accuracy(self):
        b,i=fixture(); i["rows"]=[row(1)]
        first=assess(b,i); self.assertEqual(first["readiness_index"],25)
        i["rows"][0]["attempt"]["confidence"]="guess"
        guess=assess(b,i); self.assertEqual(guess["readiness_index"],0)
        self.assertEqual(guess["qualified_accuracy"],first["qualified_accuracy"])
        self.assertEqual(guess["coverage"]["unverified_weight_percent"],50)
    def test_spaced_transfer_and_demotion(self):
        b,i=fixture(); i["rows"]=[row(1),row(3,kind="retest")]
        self.assertEqual(assess(b,i)["readiness_index"],50)
        self.assertEqual(assess(b,i)["coverage"]["confirmed_retained_skills"],1)
        i["rows"].append(row(4,result="incorrect"))
        self.assertEqual(assess(b,i)["readiness_index"],0)
    def test_same_family_no_promotion_and_recent_uncertainty(self):
        b,i=fixture(); a=row(1); z=row(3,kind="retest"); z["attempt"]["case_family"]=a["attempt"]["case_family"]
        i["rows"]=[a,z]; self.assertEqual(assess(b,i)["readiness_index"],25)
        i["rows"].append(row(4,kind="retest"))
        self.assertEqual(assess(b,i)["coverage"]["confirmed_retained_skills"],1)
        x=row(5); x["attempt"]["confidence"]="unsure"; i["rows"].append(x)
        self.assertEqual(assess(b,i)["readiness_index"],12.5)
    def test_weighted_sections_and_unknown_scope(self):
        b,i=fixture(); b["total_points"]=10
        b["sections"]=[{"id":"unit","source":"current","points":8,"skills":[{"id":"skill","sources":["current"]}]},
                       {"id":"unknown","source":"current","points":2,"skills":[]}]
        i["rows"]=[row(1),row(3,kind="retest")]
        r=assess(b,i); self.assertEqual(r["readiness_index"],80)
        self.assertEqual(r["coverage"]["unverified_weight_percent"],20)
        self.assertEqual(r["scope_status"],"partial")
    def test_archive_no_retention_or_invented_confidence(self):
        b,i=fixture(); a=archive("arch")
        r=assess(b,i,[a]); self.assertEqual(r["readiness_index"],12.5)
        self.assertEqual(r["coverage"]["confirmed_retained_skills"],0)
        self.assertEqual(r["confidence"]["unknown_confidence"],1)
        self.assertEqual(r["status"],"provisional")
        a["result"]="incorrect"; self.assertEqual(assess(b,i,[a])["readiness_index"],0)
    def test_same_item_duplicate_no_inflation(self):
        b,i=fixture(); a=row(1); i["rows"]=[a,deepcopy(a)]
        self.assertEqual(assess(b,i)["qualified_accuracy"]["attempted"],1)
        self.assertEqual(assess(b,i)["readiness_index"],25)
    def test_broad_coverage_and_digest(self):
        b,i=fixture(); i["rows"]=[row(1)]
        before=assess(b,i)
        x=row(2); x["target_skill"]="other"; i["rows"].append(x)
        after=assess(b,i)
        self.assertEqual(after["qualified_accuracy"]["percent"],before["qualified_accuracy"]["percent"])
        self.assertGreater(after["readiness_index"],before["readiness_index"])
        self.assertNotEqual(before["evidence_sha256"],after["evidence_sha256"])
    def test_guess_demotes_and_retained_stays_on_new_sure(self):
        b,i=fixture(); i["rows"]=[row(1),row(3,kind="retest")]
        self.assertEqual(assess(b,i)["readiness_index"],50)
        i["rows"].append(row(4))
        self.assertEqual(assess(b,i)["readiness_index"],50)
        x=row(5); x["attempt"]["confidence"]="guess"; i["rows"].append(x)
        self.assertEqual(assess(b,i)["readiness_index"],0)
    def test_immediate_changed_case_not_delayed(self):
        b,i=fixture(); a=row(1); z=row(2,kind="retest")
        z["attempt"]["at"]="2042-01-01T01:05:00Z"; i["rows"]=[a,z]
        self.assertEqual(assess(b,i)["readiness_index"],37.5)
        self.assertEqual(assess(b,i)["coverage"]["confirmed_retained_skills"],0)
if __name__=="__main__": unittest.main()
