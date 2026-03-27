from __future__ import annotations

import math

from .types import Position


def manhattan(a: Position, b: Position) -> float:
    return float(abs(a[0] - b[0]) + abs(a[1] - b[1]))


def euclidean(a: Position, b: Position) -> float:
    return math.hypot(a[0] - b[0], a[1] - b[1])


def nearest_exit_heuristic(
    pos: Position,
    exits: list[Position],
    metric: str,
) -> float:
    if not exits:
        return float("inf")

    if metric == "manhattan":
        return min(manhattan(pos, goal) for goal in exits)
    if metric == "euclidean":
        return min(euclidean(pos, goal) for goal in exits)

    raise ValueError(f"Heuristica no soportada: {metric}")
