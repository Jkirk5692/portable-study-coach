import copy
import json
import unittest
from pathlib import Path
from bank_manifest import digest, next_item, validate
from readiness import Invalid

def fixture(n=2):
    card = json.loads(Path("examples/card-template.json").read_text(encoding="utf-8"))
    courses = [{"id": f"course{i}", "revision": card["revision"], "count": 2} for i in range(n)]
    items = []
    for j in range(2):
        for i, course in enumerate(courses):
            c = copy.deepcopy(card)
            c["item_id"] = f"item{i}-{j}"
            items.append({"course": course["id"], "card": c})
    return {"version": 1, "bank_id": "fictional-bank", "courses": courses, "items": items}

class BankTests(unittest.TestCase):
    def test_order_and_terminal_ids(self):
        b = fixture()
        d = digest(b)
        self.assertEqual(next_item(b, d, ["item0-0"]), "item1-0")
        self.assertIsNone(next_item(b, d, validate(b)))
    def test_one_to_five_courses(self):
        for n in range(1, 6):
            self.assertEqual(len(validate(fixture(n))), 2*n)
        with self.assertRaises(Invalid):
            validate(fixture(6))
    def test_missing_items_not_complete(self):
        b = fixture()
        b["items"].pop()
        with self.assertRaises(Invalid):
            digest(b)
    def test_option_order_and_item_order_pinned(self):
        b = fixture()
        d = digest(b)
        b["items"][0]["card"]["options"].reverse()
        with self.assertRaises(Invalid):
            next_item(b, d, [])
        b = fixture()
        b["items"].reverse()
        with self.assertRaises(Invalid):
            next_item(b, d, [])
    def test_duplicate_and_wrong_revision(self):
        for field, value in (("item_id", "item0-0"), ("revision", "bad")):
            b = fixture()
            b["items"][1]["card"][field] = value
            with self.assertRaises(Invalid):
                validate(b)
    def test_key_not_allowed_and_invalid_terminal(self):
        b = fixture()
        d = digest(b)
        for bad in (["missing"], ["item0-0", "item0-0"]):
            with self.assertRaises(Invalid):
                next_item(b, d, bad)
        b["items"][0]["card"]["key"] = ["a"]
        with self.assertRaises(Invalid):
            validate(b)

if __name__ == "__main__":
    unittest.main()
