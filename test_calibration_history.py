import unittest
from calibration_history import audit
from readiness import Invalid
def row(i,**changes):
    d=dict(exam_id=f"exam{i}",group="demo-format",rule="stage-v1",
           captured_at=f"2042-01-{i:02}T09:00:00Z",exam_at=f"2042-01-{i:02}T10:00:00Z",
           evidence_sha256="a"*64,scope_complete=True,history_complete=True,index=30+i*5,
           qualified_accuracy=80,coverage=80,retention=40,outcome={"earned":40+i*5,"possible":100,
           "verified_at":f"2042-01-{i:02}T18:00:00Z","verified":True})
    d.update(changes); return d
class HistoryTests(unittest.TestCase):
    def test_held_out_chronology(self):
        r=audit([row(i) for i in range(8,0,-1)])["groups"][0]
        self.assertEqual(r["held_out_checks"],3); self.assertEqual(r["adjusted_index_mae"],0)
        self.assertEqual(r["status"],"candidate_for_review")
    def test_small_groups_and_pending(self):
        r=audit([row(1),row(2,group="other"),row(3,history_complete=False),row(4,outcome=None)])
        self.assertEqual((r["eligible_completed"],r["pending_outcomes"]),(2,1))
        self.assertTrue(all(x["held_out_checks"]==0 for x in r["groups"]))
    def test_post_exam_and_duplicates(self):
        with self.assertRaises(Invalid): audit([row(1,captured_at="2042-01-01T11:00:00Z")])
        with self.assertRaises(Invalid): audit([row(1),row(1)])
    def test_late_outcome_not_available(self):
        rows=[row(i) for i in range(1,9)]; rows[0]["outcome"]["verified_at"]="2042-01-09T12:00:00Z"
        self.assertEqual(audit(rows)["groups"][0]["held_out_checks"],2)
    def test_invalid_or_unverified_outcomes(self):
        x=row(1); x["outcome"]["earned"]=110
        with self.assertRaises(Invalid): audit([x])
        x=row(1); x["outcome"]["verified"]=False
        with self.assertRaises(Invalid): audit([x])
if __name__=="__main__": unittest.main()
