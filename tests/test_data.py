"""P2 | Validation and GMPL data generation tests."""
import tempfile
import unittest
from pathlib import Path

from src.validator import validate_capacity, validate_child
from src.data_generator import assign_ids, generate_data


class DataTests(unittest.TestCase):
    def setUp(self):
        self.child = dict(name="Alice", gift="Book", weight=1, volume=2, niceness=10)

    def test_valid_child(self):
        validate_child(self.child)

    def test_blank_text(self):
        for key in ("name", "gift"):
            for value in ("", "   "):
                with self.subTest(key=key, value=value), self.assertRaises(ValueError):
                    validate_child({**self.child, key: value})

    def test_invalid_niceness(self):
        for value in (0, 11, -1, 2.5, True, float("nan")):
            with self.subTest(value=value), self.assertRaises(ValueError):
                validate_child({**self.child, "niceness": value})

    def test_invalid_sizes(self):
        for key in ("weight", "volume"):
            for value in (0, -1, float("inf"), float("nan"), True):
                with self.subTest(key=key, value=value), self.assertRaises(ValueError):
                    validate_child({**self.child, key: value})

    def test_negative_limit(self):
        for limits in ((-1, 100), (20, -1)):
            with self.subTest(limits=limits), self.assertRaises(ValueError):
                validate_capacity(*limits)

    def test_nonfinite_limit(self):
        for limits in ((float("inf"), 100), (20, float("nan"))):
            with self.subTest(limits=limits), self.assertRaises(ValueError):
                validate_capacity(*limits)

    def test_zero_capacity(self):
        validate_capacity(0, 0)

    def test_duplicate_names(self):
        result = assign_ids([self.child, self.child.copy()])
        self.assertEqual([row["id"] for row in result], ["C1", "C2"])
        self.assertNotIn("id", self.child)

    def test_generate_decimal_data(self):
        children = assign_ids([{**self.child, "weight": 1.5, "volume": 2.75}])
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "example.dat"
            generate_data(children, 20.5, 100.25, path)
            data = path.read_text(encoding="utf-8")
            for fragment in ("set I := C1;", "param: w v n :=", "C1 1.5 2.75 10",
                             "param W := 20.5;", "param V := 100.25;", "end;"):
                self.assertIn(fragment, data)
            self.assertNotIn("Alice", data)

    def test_invalid_data_not_written(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "example.dat"
            children = [{**self.child, "id": "C1", "niceness": 11}]
            with self.assertRaises(ValueError):
                generate_data(children, 20, 100, path)
            self.assertFalse(path.exists())
