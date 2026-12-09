import json
from copy import deepcopy
from pathlib import Path
import secrets
import unittest

from portable import Attempt, display, to_evidence
from readiness import Invalid

T0 = "2042-05-01T12:00:00Z"
T1 = "2042-05-01T12:01:00Z"


class CardTest(unittest.TestCase):
    def setUp(self):
        self.card = json.loads(Path("examples/card-template.json").read_text(encoding="utf-8"))
        self.secret = secrets.token_bytes(32)

    def test_four_options_and_no_embedded_solution(self):
        self.assertEqual(len(display(self.card)["options"]), 4)
        with self.assertRaises(Invalid):
            display({**self.card, "solution": ["b"]})
        self.card["options"].pop()
        with self.assertRaises(Invalid):
            display(self.card)

    def test_beginning_state_hides_feedback_and_freezes_answer(self):
        a = Attempt(self.card, ["b"], "demo")
        with self.assertRaises(Invalid):
            a.finalize("sure", at=T1, secret=self.secret)
        self.assertEqual(a.submit(["b"], answered_at=T0), {"state": "awaiting_confidence"})
        with self.assertRaises(Invalid):
            a.submit(["a"], answered_at=T0)
        with self.assertRaises(Invalid):
            a.finalize(None, at=T1, secret=self.secret)
        with self.assertRaises(Invalid):
            a.finalize("sure", at="2042-05-01T11:00:00Z", secret=self.secret)
        receipt = a.finalize("sure", at=T1, secret=self.secret)
        self.assertEqual(to_evidence(receipt, self.card, secret=self.secret)["result"], "correct")
        with self.assertRaises(Invalid):
            a.finalize("sure", at=T1, secret=self.secret)

    def test_sata_exact_set(self):
        self.card["format"] = "sata"
        for options, expected in ((["d", "b"], "correct"), (["b"], "incorrect"),
                                  (["a", "b", "d"], "incorrect")):
            a = Attempt(self.card, ["b", "d"], "demo")
            a.submit(options, answered_at=T0)
            receipt = a.finalize("unsure", at=T1, secret=self.secret)
            self.assertEqual(to_evidence(receipt, self.card, secret=self.secret)["result"], expected)

    def test_tamper_wrong_secret_or_other_revision_fails(self):
        a = Attempt(self.card, ["b"], "demo")
        a.submit(["a"], answered_at=T0)
        receipt = a.finalize("guess", at=T1, secret=self.secret)
        for field, value in (("confidence", "sure"), ("result", "correct"), ("selected", ["b"])):
            altered = deepcopy(receipt)
            altered["body"][field] = value
            with self.assertRaises(Invalid):
                to_evidence(altered, self.card, secret=self.secret)
        with self.assertRaises(Invalid):
            to_evidence(receipt, {**self.card, "revision": "other"}, secret=self.secret)
        with self.assertRaises(Invalid):
            to_evidence(receipt, self.card, secret=secrets.token_bytes(32))
