import unittest
from copy import deepcopy
from test_rapid_block import block
from rapid_block import BlockSession, block_digest, validate_receipt
from readiness import Invalid

class InteractionTests(unittest.TestCase):
    def test_selection_activation_and_no_early_commit(self):
        b=block(2); s=BlockSession(b); item=s.current()["card"]; k=item["item_id"]
        self.assertFalse(s.confidence_enabled())
        with self.assertRaises(Invalid): s.confirm(k,"sure")
        self.assertEqual(s.recovery()["responses"],[])
        s.select(k,item["options"][0]["id"])
        self.assertTrue(s.confidence_enabled())
        s.select(k,item["options"][1]["id"])
        self.assertEqual(s.selected(),[item["options"][1]["id"]])
        self.assertEqual(s.recovery()["responses"],[])
        with self.assertRaises(Invalid): s.confirm(k,"invalid")
        self.assertTrue(s.confidence_enabled())
    def test_advance_and_duplicate_tap(self):
        s=BlockSession(block(3)); c=s.current()["card"]; k=c["item_id"]
        s.select(k,c["options"][0]["id"]); r=s.confirm(k,"unsure")
        self.assertEqual(r,{"committed":1,"complete":False,"receipt":None})
        self.assertFalse(s.confidence_enabled())
        with self.assertRaises(Invalid): s.confirm(k,"sure")
        with self.assertRaises(Invalid): s.select(k,c["options"][1]["id"])
        self.assertEqual(s.recovery()["responses"][0]["confidence"],"unsure")
        self.assertEqual(s.current()["card"]["item_id"],"demo-item-2")
    def test_multiple_selection_and_empty_toggle(self):
        b=block(1); b["items"][0]["card"]["format"]="sata"
        s=BlockSession(b); c=s.current()["card"]; k=c["item_id"]; a,z=[o["id"] for o in c["options"]][:2]
        s.select(k,a); s.select(k,a); self.assertFalse(s.confidence_enabled())
        s.select(k,a); s.select(k,z)
        r=s.confirm(k,"guess"); self.assertEqual(r["receipt"]["responses"][0]["selected"],sorted([a,z]))
    def test_zero_prefix_recovery_and_uncommitted_choice(self):
        b=block(2); s=BlockSession(b); d=block_digest(b); c=s.current()["card"]; k=c["item_id"]
        s.select(k,c["options"][1]["id"])
        r=s.recovery()
        self.assertEqual(r["responses"],[])
        resumed=BlockSession.restore(b,r,expected_digest=d,verified_prefix=[])
        self.assertEqual(resumed.current(),s.current())
        self.assertEqual(resumed.selected(),s.selected())
        self.assertEqual(resumed.recovery()["responses"],[])
    def test_partial_recovery_preserves_committed_prefix_and_order(self):
        b=block(3); s=BlockSession(b); d=block_digest(b)
        for _ in range(2):
            c=s.current()["card"]; s.select(c["item_id"],c["options"][0]["id"])
            s.confirm(c["item_id"],"sure")
        c=s.current()["card"]; s.select(c["item_id"],c["options"][2]["id"])
        rec=s.recovery()
        t=BlockSession.restore(b,rec,expected_digest=d,verified_prefix=rec["responses"][:1])
        self.assertEqual(t.recovery(),rec)
        r=t.confirm(c["item_id"],"guess")["receipt"]
        self.assertEqual(r["responses"][:2],rec["responses"])
        self.assertEqual(r["responses"][-1]["selected"],rec["selected"])
        self.assertEqual(validate_receipt(b,r,expected_digest=d),r)
    def test_restore_rejects_tamper_and_conflicting_saved_prefix(self):
        b=block(2); s=BlockSession(b); d=block_digest(b)
        c=s.current()["card"]; s.select(c["item_id"],c["options"][0]["id"]); s.confirm(c["item_id"],"sure")
        r=s.recovery(); saved=deepcopy(r["responses"]); saved[0]["confidence"]="guess"
        with self.assertRaises(Invalid): BlockSession.restore(b,r,expected_digest=d,verified_prefix=saved)
        for field,value in (("current_item_id","wrong"),("manifest_sha256","wrong"),
                            ("selected",["bad"]),("delivery_requested",True)):
            bad=deepcopy(r); bad[field]=value
            with self.assertRaises(Invalid): BlockSession.restore(b,bad,expected_digest=d,verified_prefix=[])
        with self.assertRaises(Invalid): BlockSession.restore(b,r,expected_digest="wrong",verified_prefix=[])
        longer=deepcopy(r["responses"])+[{"item_id":"demo-item-2","selected":["a"],"confidence":"sure"}]
        with self.assertRaises(Invalid): BlockSession.restore(b,r,expected_digest=d,verified_prefix=longer)
    def test_final_receipt_includes_last_answer_exactly_once(self):
        for n in (1,2,10,25):
            b=block(n); s=BlockSession(b); d=block_digest(b)
            for i in range(n):
                c=s.current()["card"]; k=c["item_id"]; s.select(k,c["options"][i%4]["id"])
                r=s.confirm(k,"guess" if i==n-1 else "sure")
                self.assertEqual(r["complete"],i==n-1)
                self.assertEqual(r["receipt"] is None,i!=n-1)
            receipt=r["receipt"]
            self.assertEqual(len(receipt["responses"]),n)
            self.assertEqual(receipt["responses"][-1]["confidence"],"guess")
            self.assertEqual(receipt["responses"][-1]["selected"],[c["options"][(n-1)%4]["id"]])
            self.assertEqual(validate_receipt(b,receipt,expected_digest=d),receipt)
            with self.assertRaises(Invalid): s.confirm(k,"sure")
            with self.assertRaises(Invalid): s.finish()
            t=BlockSession.restore(b,s.recovery(),expected_digest=d,verified_prefix=receipt["responses"])
            self.assertEqual(t.checkpoint(),receipt)
            with self.assertRaises(Invalid): t.finish()
    def test_recovery_not_claimed_saved_and_copies_independent(self):
        s=BlockSession(block(2)); r=s.recovery()
        r["selected"].append("a"); r["responses"].append({"fake":True})
        self.assertEqual(s.selected(),[])
        self.assertEqual(s.recovery()["responses"],[])
        self.assertFalse(s.recovery()["delivery_requested"])

if __name__=="__main__": unittest.main()
