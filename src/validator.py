"""P2 | Validate inputs shared by the GUI, data writer and solver."""

import math

from .contracts import Child


def _finite_number(value: object, label: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{label} must be a number.")
    try:
        number = float(value)
    except OverflowError as exc:
        raise ValueError(f"{label} must be finite.") from exc
    if not math.isfinite(number):
        raise ValueError(f"{label} must be finite.")
    return number


def validate_child(child: Child) -> None:
    """Raise ValueError for invalid input; never modify the caller's record."""
    if not isinstance(child, dict):
        raise ValueError("Child must be a dictionary.")
    for key in ("name", "gift"):
        value = child.get(key)
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"{key.capitalize()} must not be blank.")
    for key in ("weight", "volume"):
        if _finite_number(child.get(key), key.capitalize()) <= 0:
            raise ValueError(f"{key.capitalize()} must be positive.")
    score = child.get("niceness")
    if isinstance(score, bool) or not isinstance(score, int) or not 1 <= score <= 10:
        raise ValueError("Niceness must be an integer from 1 to 10.")


def validate_capacity(max_weight: float, max_volume: float) -> None:
    """Allow zero capacity; reject negative or nonfinite limits."""
    weight = _finite_number(max_weight, "Weight limit")
    volume = _finite_number(max_volume, "Volume limit")
    if weight < 0 or volume < 0:
        raise ValueError("Capacity limits must be nonnegative.")
