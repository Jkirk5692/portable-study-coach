import unittest
from test_rapid_block import block
from rapid_block import block_digest,validate_chat_receipt
from readiness import Invalid
class ChatReceiptTests(unittest.TestCase):
    def test_full_ten_and_last(self):
        b=block(); d=block_digest(b)
        rows=[{"id":x["card"]["item_id"],"answers":["A"],"confidence":"Sure"} for x in b["items"]]
        r=validate_chat_receipt(b,b["block_id"],rows,expected_digest=d)
        self.assertEqual(len(r["responses"]),10)
        self.assertEqual(r["responses"][-1]["item_id"],rows[-1]["id"])
    def test_invalid_order_and_partial(self):
        b=block(2); d=block_digest(b)
        rows=[{"id":x["card"]["item_id"],"answers":["A"],"confidence":"Unsure"} for x in b["items"]]
        with self.assertRaises(Invalid): validate_chat_receipt(b,b["block_id"],rows[::-1],expected_digest=d)
        with self.assertRaises(Invalid): validate_chat_receipt(b,b["block_id"],rows[:1],expected_digest=d)
        self.assertEqual(len(validate_chat_receipt(b,b["block_id"],rows[:1],expected_digest=d,allow_partial=True)["responses"]),1)
        rows[0]["answers"]=["Z"]
        with self.assertRaises(Invalid): validate_chat_receipt(b,b["block_id"],rows,expected_digest=d)
    def test_sata_exact_ids_and_duplicates(self):
        b=block(1); b["items"][0]["card"]["format"]="sata"; d=block_digest(b)
        r=[{"id":b["items"][0]["card"]["item_id"],"answers":["A","C"],"confidence":"Guess"}]
        self.assertEqual(len(validate_chat_receipt(b,b["block_id"],r,expected_digest=d)["responses"][0]["selected"]),2)
        r[0]["answers"]=["A","A"]
        with self.assertRaises(Invalid): validate_chat_receipt(b,b["block_id"],r,expected_digest=d)
