import json
import unittest
from pathlib import Path

from quizbank_check import validate


class QuizChecks(unittest.TestCase):
    def setUp(self):
        self.bank = json.loads((Path(__file__).parent / "examples/demo.json").read_text())

    def test_example(self):
        self.assertEqual(list(validate(self.bank)), [])

    def test_duplicate_id(self):
        self.bank[2]["id"] = "s1"
        self.assertIn("repeats question 1", next(validate(self.bank)))

    def test_wrong_choice(self):
        self.bank[0]["answer"] = "Other"
        self.assertIn("match one", next(validate(self.bank)))

    def test_empty_short_answer(self):
        self.bank[1]["answers"] = [" "]
        self.assertIn("accepted answers", next(validate(self.bank)))

    def test_incomplete_ranking(self):
        self.bank[2]["answer"].pop()
        self.assertIn("rank every choice", next(validate(self.bank)))

    def test_invalid_structure(self):
        for bank in [None, {}, [], [42], [{"type": [], "id": []}]]:
            with self.subTest(bank=bank):
                self.assertTrue(list(validate(bank)))
