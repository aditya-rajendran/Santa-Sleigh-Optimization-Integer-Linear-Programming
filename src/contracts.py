"""Shared interfaces. Coordinate changes with the other roles first."""
from typing import TypedDict


class Child(TypedDict):
    name: str
    gift: str
    weight: float
    volume: float
    niceness: int


class IdentifiedChild(Child):
    id: str


class Result(TypedDict):
    selected: list[str]
    not_selected: list[str]
    total_weight: float
    total_volume: float
    total_niceness: int
    remaining_weight: float
    remaining_volume: float
