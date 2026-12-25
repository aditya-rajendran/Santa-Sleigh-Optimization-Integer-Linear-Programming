"""Shared fixture check. Enumerate only the small demo instance."""
import csv
import itertools
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"


def rows(name):
    with (DATA / name).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


class Example(unittest.TestCase):
    def test_unique_optimum(self):
        children = rows("children.csv")
        solutions = []
        for flags in itertools.product([0, 1], repeat=len(children)):
            packed = [c for c, take in zip(children, flags) if take]
            weight, volume, score = (
                sum(int(c[key]) for c in packed)
                for key in ("weight", "volume", "niceness")
            )
            if weight <= 20 and volume <= 100:
                solutions.append((score, weight, volume, flags))
        solutions.sort(reverse=True)
        best = solutions[0]
        self.assertEqual(best[:3], (34, 12, 67))
        self.assertGreater(best[0], solutions[1][0])
        self.assertEqual(dict(zip([c["id"] for c in children], best[3])),
                         {r["id"]: int(r["selected"]) for r in rows("expected.csv")})
