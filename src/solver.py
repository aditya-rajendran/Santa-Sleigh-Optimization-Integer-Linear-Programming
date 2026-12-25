"""P3 | Solver"""
from pathlib import Path
from .contracts import Child, Result

MODEL = Path(__file__).resolve().parents[1] / 'model' / 'santa.mod'


def run_solver(model_path: Path, data_path: Path) -> Path:
    """TODO P3 | Run glpsol with absolute paths and cwd=data_path.parent. Check optimality and return the CSV path."""
    raise NotImplementedError("P3 | run_solver")


def optimize(children: list[Child], max_weight: float, max_volume: float) -> Result:
    """TODO P3 | Assign IDs, generate data in TemporaryDirectory, run, parse and calculate before cleanup."""
    raise NotImplementedError("P3 | optimize")
