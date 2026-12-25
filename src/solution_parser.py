"""P3 | Solution Parser"""
from pathlib import Path
from .contracts import IdentifiedChild, Result


def parse_solution(solution_path: Path) -> dict[str, int]:
    """TODO P3 | Read id,selected with csv.DictReader. Reject duplicate IDs and values other than 0 or 1."""
    raise NotImplementedError("P3 | parse_solution")


def calculate_results(children: list[IdentifiedChild], solution: dict[str, int], max_weight: float, max_volume: float) -> Result:
    """TODO P3 | Require identical ID sets. Return IDs in input order and compute all totals and remaining limits."""
    raise NotImplementedError("P3 | calculate_results")
