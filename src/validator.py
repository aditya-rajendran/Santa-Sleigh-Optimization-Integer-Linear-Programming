"""P2 | Validator"""
from .contracts import Child


def validate_child(child: Child) -> None:
    """TODO P2 | Raise ValueError for blank text, nonpositive or nonfinite sizes, or a score that is not an integer in 1..10."""
    raise NotImplementedError("P2 | validate_child")


def validate_capacity(max_weight: float, max_volume: float) -> None:
    """TODO P2 | Require finite nonnegative limits. Raise ValueError on failure."""
    raise NotImplementedError("P2 | validate_capacity")
