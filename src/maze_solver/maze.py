from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import random

from .types import Position


@dataclass
class Maze:
    grid: list[str]

    @classmethod
    def from_file(cls, path: str | Path) -> "Maze":
        file_path = Path(path)
        if not file_path.exists():
            raise FileNotFoundError(f"No se encontro el archivo: {file_path}")

        lines = [line.rstrip("\n") for line in file_path.read_text(encoding="utf-8").splitlines()]
        if not lines:
            raise ValueError("El archivo del laberinto esta vacio")

        width = len(lines[0])
        for idx, line in enumerate(lines, start=1):
            if len(line) != width:
                raise ValueError(f"Fila {idx} tiene largo distinto al resto")
            for char in line:
                if char not in {"0", "1", "2", "3"}:
                    raise ValueError(f"Caracter invalido '{char}' en fila {idx}")

        return cls(grid=lines)

    @property
    def height(self) -> int:
        return len(self.grid)

    @property
    def width(self) -> int:
        return len(self.grid[0])

    @property
    def starts(self) -> list[Position]:
        return self.find_positions("2")

    @property
    def exits(self) -> list[Position]:
        return self.find_positions("3")

    def find_positions(self, target: str) -> list[Position]:
        positions: list[Position] = []
        for r, row in enumerate(self.grid):
            for c, value in enumerate(row):
                if value == target:
                    positions.append((r, c))
        return positions

    def in_bounds(self, pos: Position) -> bool:
        r, c = pos
        return 0 <= r < self.height and 0 <= c < self.width

    def is_walkable(self, pos: Position) -> bool:
        r, c = pos
        return self.grid[r][c] != "1"

    def neighbors(self, pos: Position) -> list[Position]:
        r, c = pos
        # Orden obligatorio: Arriba, Derecha, Abajo, Izquierda.
        candidate_moves = [
            (r - 1, c),
            (r, c + 1),
            (r + 1, c),
            (r, c - 1),
        ]

        result: list[Position] = []
        for nxt in candidate_moves:
            if self.in_bounds(nxt) and self.is_walkable(nxt):
                result.append(nxt)
        return result

    def random_start_candidates(self) -> list[Position]:
        candidates: list[Position] = []
        for r, row in enumerate(self.grid):
            for c, value in enumerate(row):
                if value in {"0", "2"}:
                    candidates.append((r, c))
        return candidates

    def random_starts(self, count: int, rng: random.Random) -> list[Position]:
        candidates = self.random_start_candidates()
        if not candidates:
            raise ValueError("No hay celdas validas para puntos de partida aleatorios")

        if count <= len(candidates):
            return rng.sample(candidates, count)

        return [rng.choice(candidates) for _ in range(count)]
