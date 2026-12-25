"""P2 | Data Generator"""
from pathlib import Path
from .contracts import Child, IdentifiedChild


def assign_ids(children: list[Child]) -> list[IdentifiedChild]:
    """TODO P2 | Copy in order and add C1, C2, ... without changing the originals."""
    raise NotImplementedError("P2 | assign_ids")


def generate_data(children: list[IdentifiedChild], max_weight: float, max_volume: float, output_path: Path) -> None:
    """TODO P2 | Validate and write UTF-8 GMPL like data/example.dat. Include only generated IDs and numbers."""
    raise NotImplementedError("P2 | generate_data")
