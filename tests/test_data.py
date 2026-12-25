"""P2 | Extend with invalid names, scores, decimals and generated data tests."""
import unittest
from src.validator import validate_capacity
from src.data_generator import assign_ids


class DataTests(unittest.TestCase):
    def test_negative_limit(self):
        try:
            with self.assertRaises(ValueError):
                validate_capacity(-1, 100)
        except NotImplementedError as exc:
            self.skipTest(str(exc))

    def test_duplicate_names(self):
        child = dict(name="Alice", gift="Book", weight=1, volume=2, niceness=10)
        try:
            result = assign_ids([child, child.copy()])
        except NotImplementedError as exc:
            self.skipTest(str(exc))
        self.assertEqual([row["id"] for row in result], ["C1", "C2"])
        self.assertNotIn("id", child)
