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
if __name__=="__main__": unittest.main()

class PrecisionTests(unittest.TestCase):
    def test_date_only_bound_and_input_digest(self):
        b,i=fixture(); i["rows"]=[row(1)]
        r=assess(b,i)
        s=freeze("exam-date","2042-01-03T00:00:00-08:00",r,captured_at="2042-01-02T13:00:00Z",group="demo-mc",schedule_precision="date_only")
        self.assertEqual(s["body"]["schedule_precision"],"date_only")
        self.assertEqual(s["body"]["report"]["evidence_sha256"],r["evidence_sha256"])
