from __future__ import annotations

from dataclasses import dataclass
import random
from typing import Callable

from .algorithms import a_star, bfs, dfs, greedy_best_first
from .heuristics import nearest_exit_heuristic
from .maze import Maze
from .metrics import effective_branching_factor
from .types import Position, SearchResult, SimulationAggregate


@dataclass
class AlgorithmVariant:
    name: str
    algorithm: str
    heuristic: str | None
    runner: Callable[[Maze, Position, list[Position]], SearchResult]


def build_algorithm_variants() -> list[AlgorithmVariant]:
    return [
        AlgorithmVariant(
            name="BFS",
            algorithm="BFS",
            heuristic=None,
            runner=lambda maze, start, goals: bfs(maze, start, goals),
        ),
        AlgorithmVariant(
            name="DFS",
            algorithm="DFS",
            heuristic=None,
            runner=lambda maze, start, goals: dfs(maze, start, goals),
        ),
        AlgorithmVariant(
            name="Greedy-Manhattan",
            algorithm="Greedy",
            heuristic="manhattan",
            runner=lambda maze, start, goals: greedy_best_first(maze, start, goals, "manhattan"),
        ),
        AlgorithmVariant(
            name="Greedy-Euclidean",
            algorithm="Greedy",
            heuristic="euclidean",
            runner=lambda maze, start, goals: greedy_best_first(maze, start, goals, "euclidean"),
        ),
        AlgorithmVariant(
            name="A*-Manhattan",
            algorithm="A*",
            heuristic="manhattan",
            runner=lambda maze, start, goals: a_star(maze, start, goals, "manhattan"),
        ),
        AlgorithmVariant(
            name="A*-Euclidean",
            algorithm="A*",
            heuristic="euclidean",
            runner=lambda maze, start, goals: a_star(maze, start, goals, "euclidean"),
        ),
    ]


def _attach_extra_metrics(maze: Maze, result: SearchResult) -> SearchResult:
    if result.found and result.goal is not None:
        result.distance_to_exit = int(
            nearest_exit_heuristic(result.start, [result.goal], "manhattan")
        )
        result.branching_factor = effective_branching_factor(
            result.explored_nodes,
            result.path_length,
        )
    return result


def run_base_case(maze: Maze, variants: list[AlgorithmVariant]) -> list[SearchResult]:
    if not maze.starts:
        raise ValueError("El laberinto no tiene punto de partida (2)")
    if not maze.exits:
        raise ValueError("El laberinto no tiene punto de salida (3)")

    start = maze.starts[0]
    results: list[SearchResult] = []
    for variant in variants:
        result = variant.runner(maze, start, maze.exits)
        results.append(_attach_extra_metrics(maze, result))
    return results


def run_random_simulation(
    maze: Maze,
    variants: list[AlgorithmVariant],
    runs: int,
    seed: int,
) -> tuple[list[SearchResult], list[SimulationAggregate], dict[str, dict[int, float]]]:
    if runs <= 0:
        return [], [], {}

    if not maze.exits:
        raise ValueError("El laberinto no tiene punto de salida (3)")

    rng = random.Random(seed)
    starts = maze.random_starts(runs, rng)

    all_results: list[SearchResult] = []
    for start in starts:
        for variant in variants:
            result = variant.runner(maze, start, maze.exits)
            all_results.append(_attach_extra_metrics(maze, result))

    aggregates: list[SimulationAggregate] = []
    for variant in variants:
        subset = [res for res in all_results if _variant_id(res) == variant.name]
        success_subset = [res for res in subset if res.found]

        avg_path_length = _avg([float(res.path_length) for res in success_subset])
        avg_explored_nodes = _avg([float(res.explored_nodes) for res in subset])
        avg_elapsed_ms = _avg([res.elapsed_ms for res in subset])
        avg_branching = _avg([res.branching_factor for res in success_subset if res.branching_factor is not None])

        aggregates.append(
            SimulationAggregate(
                algorithm=variant.algorithm,
                heuristic=variant.heuristic,
                runs=len(subset),
                success_count=len(success_subset),
                avg_path_length=avg_path_length,
                avg_explored_nodes=avg_explored_nodes,
                avg_elapsed_ms=avg_elapsed_ms,
                avg_branching_factor=avg_branching,
            )
        )

    by_distance: dict[str, dict[int, float]] = {}
    for variant in variants:
        distance_buckets: dict[int, list[float]] = {}
        for result in all_results:
            if _variant_id(result) != variant.name:
                continue
            if not result.found or result.distance_to_exit is None or result.branching_factor is None:
                continue
            distance_buckets.setdefault(result.distance_to_exit, []).append(result.branching_factor)

        by_distance[variant.name] = {
            distance: _avg(values) for distance, values in sorted(distance_buckets.items())
        }

    return all_results, aggregates, by_distance


def _variant_id(result: SearchResult) -> str:
    if result.algorithm in {"BFS", "DFS"}:
        return result.algorithm
    return f"{result.algorithm}-{(result.heuristic or '').capitalize()}"


def _avg(values: list[float | None]) -> float | None:
    cleaned = [float(v) for v in values if v is not None]
    if not cleaned:
        return None
    return sum(cleaned) / len(cleaned)
