import copy
import json
import unittest
from pathlib import Path
from bug_report import draft, fingerprint, validate

def example():
    return json.loads(Path("examples/bug-report.json").read_text(encoding="utf-8"))

class ReportTests(unittest.TestCase):
    def test_safe_draft_never_claims_posted(self):
        r = draft(example(), privacy_reviewed=True)
        self.assertEqual(r["status"], "private_draft")
        self.assertTrue(r["title"].startswith("[Bug]"))
        self.assertIn("Reproduction using fictional data", r["body"])
        self.assertNotIn("issue_url", r)
    def test_requires_independent_review(self):
        with self.assertRaises(ValueError):
            draft(example())
    def test_rejects_common_sensitive_patterns(self):
        for value in ("fake@example.invalid", "https://example.invalid/private",
                      "password: demo", "123-45-6789", "555-010-1234",
                      "patient_id: fictional", "ghp_abcdefghijk", "1/2/2000",
                      "<img src=x>", "hidden\nfield"):
            r = example()
            r["observed"] = value
            with self.subTest(value=value), self.assertRaises(ValueError):
                validate(r)
    def test_no_arbitrary_private_fields(self):
        r = example()
        r["student"] = "fictional"
        with self.assertRaises(ValueError):
            validate(r)
    def test_stable_fingerprint_and_distinct_symptom(self):
        r = example()
        self.assertEqual(fingerprint(r), fingerprint(dict(reversed(list(r.items())))))
        other = copy.deepcopy(r)
        other["observed"] = "Different fictional symptom."
        self.assertNotEqual(fingerprint(r), fingerprint(other))
    def test_invalid_categories_and_steps(self):
        for key, value in (("frequency","guessed"), ("impact","bad"), ("category","bad"),
                           ("steps", []), ("steps", "not a list"), ("summary", "a"*121)):
            r = example()
            r[key] = value
            with self.subTest(key=key), self.assertRaises(ValueError):
                validate(r)

if __name__ == "__main__":
    unittest.main()
