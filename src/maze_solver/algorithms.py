from __future__ import annotations

from collections import deque
import heapq
from itertools import count
from time import perf_counter
from typing import Callable

from .heuristics import nearest_exit_heuristic
from .maze import Maze
from .types import Position, SearchResult


def reconstruct_path(parents: dict[Position, Position | None], goal: Position) -> list[Position]:
    path: list[Position] = []
    node: Position | None = goal
    while node is not None:
        path.append(node)
        node = parents[node]
    path.reverse()
    return path


def make_result(
    algorithm: str,
    heuristic: str | None,
    start: Position,
    goal: Position | None,
    parents: dict[Position, Position | None],
    explored_nodes: int,
    elapsed_ms: float,
) -> SearchResult:
    if goal is None:
        return SearchResult(
            algorithm=algorithm,
            heuristic=heuristic,
            start=start,
            goal=None,
            found=False,
            path=[],
            path_length=0,
            explored_nodes=explored_nodes,
            elapsed_ms=elapsed_ms,
        )

    path = reconstruct_path(parents, goal)
    return SearchResult(
        algorithm=algorithm,
        heuristic=heuristic,
        start=start,
        goal=goal,
        found=True,
        path=path,
        path_length=max(0, len(path) - 1),
        explored_nodes=explored_nodes,
        elapsed_ms=elapsed_ms,
    )


def bfs(maze: Maze, start: Position, goals: list[Position]) -> SearchResult:
    start_time = perf_counter()
    goal_set = set(goals)

    queue: deque[Position] = deque([start])
    parents: dict[Position, Position | None] = {start: None}
    visited: set[Position] = {start}
    explored_nodes = 0
    found_goal: Position | None = None

    while queue:
        node = queue.popleft()
        explored_nodes += 1

        if node in goal_set:
            found_goal = node
            break

        for neighbor in maze.neighbors(node):
            if neighbor in visited:
                continue
            visited.add(neighbor)
            parents[neighbor] = node
            queue.append(neighbor)

    elapsed_ms = (perf_counter() - start_time) * 1000.0
    return make_result("BFS", None, start, found_goal, parents, explored_nodes, elapsed_ms)


def dfs(maze: Maze, start: Position, goals: list[Position]) -> SearchResult:
    start_time = perf_counter()
    goal_set = set(goals)

    stack: list[Position] = [start]
    parents: dict[Position, Position | None] = {start: None}
    visited: set[Position] = {start}
    explored_nodes = 0
    found_goal: Position | None = None

    while stack:
        node = stack.pop()
        explored_nodes += 1

        if node in goal_set:
            found_goal = node
            break

        # Se invierte para respetar el orden de prioridad al hacer pop().
        for neighbor in reversed(maze.neighbors(node)):
            if neighbor in visited:
                continue
            visited.add(neighbor)
            parents[neighbor] = node
            stack.append(neighbor)

    elapsed_ms = (perf_counter() - start_time) * 1000.0
    return make_result("DFS", None, start, found_goal, parents, explored_nodes, elapsed_ms)


def greedy_best_first(
    maze: Maze,
    start: Position,
    goals: list[Position],
    heuristic_name: str,
) -> SearchResult:
    start_time = perf_counter()
    goal_set = set(goals)
    tie = count()

    frontier: list[tuple[float, int, Position]] = []
    initial_h = nearest_exit_heuristic(start, goals, heuristic_name)
    heapq.heappush(frontier, (initial_h, next(tie), start))

    parents: dict[Position, Position | None] = {start: None}
    visited: set[Position] = {start}
    explored_nodes = 0
    found_goal: Position | None = None

    while frontier:
        _, _, node = heapq.heappop(frontier)
        explored_nodes += 1

        if node in goal_set:
            found_goal = node
            break

        for neighbor in maze.neighbors(node):
            if neighbor in visited:
                continue
            visited.add(neighbor)
            parents[neighbor] = node
            h_value = nearest_exit_heuristic(neighbor, goals, heuristic_name)
            heapq.heappush(frontier, (h_value, next(tie), neighbor))

    elapsed_ms = (perf_counter() - start_time) * 1000.0
    return make_result(
        "Greedy",
        heuristic_name,
        start,
        found_goal,
        parents,
        explored_nodes,
        elapsed_ms,
    )


def a_star(
    maze: Maze,
    start: Position,
    goals: list[Position],
    heuristic_name: str,
) -> SearchResult:
    start_time = perf_counter()
    goal_set = set(goals)
    tie = count()

    frontier: list[tuple[float, int, Position]] = []
    start_h = nearest_exit_heuristic(start, goals, heuristic_name)
    heapq.heappush(frontier, (start_h, next(tie), start))

    parents: dict[Position, Position | None] = {start: None}
    g_score: dict[Position, float] = {start: 0.0}
    explored_nodes = 0
    found_goal: Position | None = None

    while frontier:
        _, _, node = heapq.heappop(frontier)
        explored_nodes += 1

        if node in goal_set:
            found_goal = node
            break

        current_g = g_score[node]
        for neighbor in maze.neighbors(node):
            tentative_g = current_g + 1.0
            if tentative_g >= g_score.get(neighbor, float("inf")):
                continue

            parents[neighbor] = node
            g_score[neighbor] = tentative_g
            h_value = nearest_exit_heuristic(neighbor, goals, heuristic_name)
            f_value = tentative_g + h_value
            heapq.heappush(frontier, (f_value, next(tie), neighbor))

    elapsed_ms = (perf_counter() - start_time) * 1000.0
    return make_result(
        "A*",
        heuristic_name,
        start,
        found_goal,
        parents,
        explored_nodes,
        elapsed_ms,
    )


AlgorithmRunner = Callable[[Maze, Position, list[Position]], SearchResult]
