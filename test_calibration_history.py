import unittest
from copy import deepcopy
from calibration_history import freeze, compare, audit_history
from readiness_index import assess
from test_exam_evidence import fixture,row
from readiness import Invalid

def sample():
    b,i=fixture(); i["rows"]=[row(1)]
    r=assess(b,i)
    s=freeze("exam-1","2042-01-03T12:00:00Z",r,captured_at="2042-01-02T13:00:00Z",practice={"correct":3,"scored":4})
    o={"exam_id":"exam-1","verified_at":"2042-01-04T12:00:00Z","earned":80,"possible":100,"source":"fictional posted result"}
    return r,s,o

class HistoryTests(unittest.TestCase):
    def test_prospective_comparison_and_no_prediction(self):
        r,s,o=sample(); c=compare(s,o)
        self.assertEqual(c["exam_percent"],80)
        self.assertEqual(c["historical_accuracy_error_pp"],-5)
        self.assertFalse(c["comparable"])
        self.assertEqual(audit_history([{"snapshot":s,"outcome":o}])["policy_groups"][0]["status"],"insufficient_history")
    def test_tamper_duplicate_and_wrong_exam_rejected(self):
        r,s,o=sample(); z=deepcopy(s); z["body"]["report"]["readiness_index"]=99
        with self.assertRaises(Invalid): compare(z,o)
        z=deepcopy(o); z["exam_id"]="other"
        with self.assertRaises(Invalid): compare(s,z)
        with self.assertRaises(Invalid): audit_history([{"snapshot":s,"outcome":o}]*2)
    def test_dates_and_unknown_score(self):
        r,s,o=sample()
        with self.assertRaises(Invalid): freeze("exam-1","2042-01-01T00:00:00Z",r,captured_at="2042-01-02T13:00:00Z")
        o["verified_at"]="2042-01-02T12:00:00Z"
        with self.assertRaises(Invalid): compare(s,o)
    def test_explicit_group_and_chronological_holdout(self):
        pairs=[]
        for j in range(1,9):
            b,i=fixture(); i["history_complete"]=True; i["rows"]=[row(1)]
            r=assess(b,i); r["readiness_index"]=30+j*5
            r["qualified_accuracy"]["percent"]=80
            s=freeze("exam-"+str(j),f"2042-02-{j:02}T10:00:00Z",r,captured_at=f"2042-02-{j:02}T09:00:00Z",comparable_group="same-format")
            o={"exam_id":"exam-"+str(j),"verified_at":f"2042-02-{j:02}T18:00:00Z","earned":40+j*5,"possible":100,"source":"fictional"}
            pairs.append({"snapshot":s,"outcome":o})
        g=audit_history(list(reversed(pairs)))["policy_groups"][0]
        self.assertEqual(g["held_out_checks"],3)
        self.assertEqual(g["adjusted_index_mae"],0)
        self.assertEqual(g["status"],"candidate_for_review")
        pairs[0]["outcome"]["verified_at"]="2042-02-09T18:00:00Z"
        self.assertEqual(audit_history(pairs)["policy_groups"][0]["held_out_checks"],2)
    def test_infinite_points_rejected(self):
        r,s,o=sample(); o["possible"]=float("inf")
        with self.assertRaises(Invalid): compare(s,o)
if __name__=="__main__": unittest.main()
