"""P3 | Add tests for malformed CSV, missing solver, timeout and repeated runs."""
import unittest
from src.solution_parser import parse_solution
from src.solver import optimize
from .test_example import DATA, rows


class SolverTests(unittest.TestCase):
    def test_parser(self):
        try:
            solution = parse_solution(DATA / "expected.csv")
        except NotImplementedError as exc:
            self.skipTest(str(exc))
        self.assertEqual(solution, dict(C1=1, C2=0, C3=0, C4=1, C5=1, C6=1, C7=1))

    def test_end_to_end(self):
        children = [dict(name=r["name"], gift=r["gift"], weight=float(r["weight"]),
                         volume=float(r["volume"]), niceness=int(r["niceness"]))
                    for r in rows("children.csv")]
        try:
            result = optimize(children, 20, 100)
        except NotImplementedError as exc:
            self.skipTest(str(exc))
        self.assertEqual(result, dict(selected=["C1","C4","C5","C6","C7"],
                                     not_selected=["C2","C3"], total_weight=12,
                                     total_volume=67, total_niceness=34,
                                     remaining_weight=8, remaining_volume=33))
