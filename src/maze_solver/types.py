from __future__ import annotations

from dataclasses import dataclass
from typing import Optional


Position = tuple[int, int]


@dataclass
class SearchResult:
    algorithm: str
    heuristic: Optional[str]
    start: Position
    goal: Optional[Position]
    found: bool
    path: list[Position]
    path_length: int
    explored_nodes: int
    elapsed_ms: float
    branching_factor: Optional[float] = None
    distance_to_exit: Optional[int] = None


@dataclass
class SimulationAggregate:
    algorithm: str
    heuristic: Optional[str]
    runs: int
    success_count: int
    avg_path_length: float
    avg_explored_nodes: float
    avg_elapsed_ms: float
    avg_branching_factor: Optional[float]
