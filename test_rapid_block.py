import copy
import json
import unittest
from pathlib import Path
from rapid_block import BlockSession, block_digest, validate_block, validate_receipt
from readiness import Invalid

def block(n=10):
    card = json.loads(Path("examples/card-template.json").read_text(encoding="utf-8"))
    rows = []
    for i in range(n):
        c = copy.deepcopy(card)
        c["item_id"] = "demo-item-" + str(i+1)
        rows.append({"course": "demo-a" if i%2==0 else "demo-b", "card": c})
    return {"version": 1, "block_id": "demo-block", "items": rows}

class RapidTests(unittest.TestCase):
    def test_ten_and_last_included_once(self):
        b = block()
        s = BlockSession(b)
        for i in range(10):
            card = s.current()["card"]
            result = s.commit(card["item_id"], [card["options"][0]["id"]], "sure")
            self.assertEqual(result["complete"], i==9)
        r = s.finish()
        self.assertEqual(len(r["responses"]), 10)
        self.assertEqual(r["responses"][-1]["item_id"], "demo-item-10")
        self.assertEqual(validate_receipt(b,r,expected_digest=block_digest(b)),r)
        with self.assertRaises(Invalid): s.finish()

    def test_variable_sizes(self):
        for n in (1, 2, 5, 10, 15, 20, 25):
            b = block(n)
            s = BlockSession(b)
            while s.current():
                c = s.current()["card"]
                s.commit(c["item_id"], [c["options"][0]["id"]], "sure")
            self.assertEqual(len(s.finish()["responses"]), n)

    def test_stale_and_missing_confidence_do_not_advance(self):
        s = BlockSession(block())
        c = s.current()["card"]
        choice = [c["options"][0]["id"]]
        for item,conf in (("wrong","sure"),(c["item_id"],"")):
            with self.assertRaises(Invalid): s.commit(item,choice,conf)
        self.assertEqual(s.current()["card"]["item_id"],c["item_id"])
        s.commit(c["item_id"],choice,"unsure")
        with self.assertRaises(Invalid): s.commit(c["item_id"],choice,"sure")

    def test_partial_explicit_only(self):
        b=block()
        s=BlockSession(b)
        c=s.current()["card"]
        s.commit(c["item_id"],[c["options"][0]["id"]],"guess")
        r=s.checkpoint()
        with self.assertRaises(Invalid): validate_receipt(b,r,expected_digest=block_digest(b))
        self.assertEqual(validate_receipt(b,r,expected_digest=block_digest(b),allow_partial=True),r)
        with self.assertRaises(Invalid): s.finish()

    def test_no_forged_result_or_key(self):
        b=block(1)
        s=BlockSession(b)
        c=s.current()["card"]
        s.commit(c["item_id"],[c["options"][0]["id"]],"sure")
        r=s.finish()
        r["responses"][0]["result"]="correct"
        with self.assertRaises(Invalid): validate_receipt(b,r,expected_digest=block_digest(b))
        b["items"][0]["card"]["key"]=["x"]
        with self.assertRaises(Invalid): validate_block(b)

    def test_order_manifest_and_duplicate_fail_closed(self):
        b=block(2)
        s=BlockSession(b)
        while s.current():
            c=s.current()["card"]
            s.commit(c["item_id"],[c["options"][0]["id"]],"sure")
        r=s.finish()
        r["responses"].reverse()
        with self.assertRaises(Invalid): validate_receipt(b,r,expected_digest=block_digest(b))
        b["items"][1]["card"]["item_id"]=b["items"][0]["card"]["item_id"]
        with self.assertRaises(Invalid): validate_block(b)
        with self.assertRaises(Invalid): validate_block(block(26))

    def test_sata_and_mc_selection(self):
        b=block(2)
        b["items"][0]["card"]["format"]="sata"
        s=BlockSession(b)
        c=s.current()["card"]
        ids=[o["id"] for o in c["options"]][:2]
        with self.assertRaises(Invalid): s.commit(c["item_id"],[ids[0],ids[0]],"sure")
        s.commit(c["item_id"],ids,"unsure")
        c=s.current()["card"]
        with self.assertRaises(Invalid): s.commit(c["item_id"],[o["id"] for o in c["options"]][:2],"sure")
        self.assertEqual(s.checkpoint()["responses"][0]["selected"],sorted(ids))

if __name__=="__main__":
    unittest.main()
