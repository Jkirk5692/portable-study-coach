import unittest
from adaptive_practice import choose
from readiness import Invalid
NOW="2042-01-02T12:00:00Z"
def row(i,state="untested",**kw):
    return dict({"id":"i"+str(i),"course":"demo","decision":"d"+str(i),
                 "family":"f"+str(i),"state":state,"emphasis":5,"weight":5,
                 "verified":True,"novel":True,"due_at":None if state in ("untested","history_unknown") else "2042-01-01T12:00:00Z",
                 "original":False},**kw)
class PlannerTests(unittest.TestCase):
    def test_confident_miss_priority_and_coverage(self):
        r=choose([row(1,"correct_sure"),row(2,"wrong_sure"),row(3),row(4,"correct_unsure")],{"demo":2},as_of=NOW)
        self.assertEqual(r["selected"],["i2","i3"])
    def test_cooldown_and_unverified_excluded(self):
        r=choose([row(1,"wrong_sure",due_at="2042-01-03T12:00:00Z"),row(2,verified=False),row(3,novel=False),row(4)],{"demo":3},as_of=NOW)
        self.assertEqual(r["selected"],["i4"])
        self.assertEqual(r["gaps"],{"demo":2})
    def test_distinct_decision_and_family(self):
        r=choose([row(1),row(2,decision="d1"),row(3,family="f1"),row(4)],{"demo":4},as_of=NOW)
        self.assertEqual(r["selected"],["i1","i4"])
    def test_no_mastered_drill_and_no_missing_due(self):
        r=choose([row(1,"mastered"),row(2,"wrong_sure",due_at=None),row(3,"history_unknown")],{"demo":3},as_of=NOW)
        self.assertEqual(r["selected"],["i3"])
    def test_due_repairs_can_fill_unavailable_coverage(self):
        r=choose([row(1,"wrong_sure"),row(2,"correct_guess")],{"demo":2},as_of=NOW)
        self.assertEqual(r["selected"],["i1","i2"])
    def test_preserves_course_allocations(self):
        r=choose([row(1,"wrong_sure"),row(2,course="other"),row(3)],{"demo":1,"other":1},as_of=NOW)
        self.assertEqual(set(r["selected"]),{"i1","i2"})
    def test_duplicate_fails(self):
        with self.assertRaises(Invalid): choose([row(1),row(1)],{"demo":1},as_of=NOW)
if __name__=="__main__": unittest.main()


class VariableBudgetTests(unittest.TestCase):
    def test_larger_block_keeps_gaps_explicit(self):
        from adaptive_practice import choose
        r=choose([], {'demo':25}, as_of='2042-01-01T00:00:00Z')
        self.assertEqual(r['gaps'], {'demo':25})
