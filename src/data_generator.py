"""P2 | Write validated input in the GMPL format used by P1."""

from pathlib import Path

from .contracts import Child, IdentifiedChild
from .validator import validate_capacity, validate_child


def assign_ids(children: list[Child]) -> list[IdentifiedChild]:
    """Copy rows in order and assign IDs independently of names."""
    identified: list[IdentifiedChild] = []
    for i, child in enumerate(children, start=1):
        validate_child(child)
        identified.append({**child, "id": f"C{i}"})
    return identified


def generate_data(children: list[IdentifiedChild], max_weight: float,
                  max_volume: float, output_path: Path) -> None:
    """Validate all inputs and write UTF-8 data with canonical row IDs."""
    validate_capacity(max_weight, max_volume)
    for i, child in enumerate(children, start=1):
        validate_child(child)
        if child.get("id") != f"C{i}":
            raise ValueError("IDs must follow row order from C1.")

    lines = ["data;", "set I := " + " ".join(c["id"] for c in children) + ";"]
    if children:
        lines.append("param: w v n :=")
        for child in children:
            lines.append(f'{child["id"]} {child["weight"]} {child["volume"]} {child["niceness"]}')
        lines.append(";")
    lines.extend([f"param W := {max_weight};", f"param V := {max_volume};", "end;", ""])
    Path(output_path).write_text("\n".join(lines), encoding="utf-8")
