from __future__ import annotations

import argparse
from pathlib import Path
import json
import re

from .maze import Maze
from .simulator import build_algorithm_variants, run_base_case, run_random_simulation
from .types import SearchResult, SimulationAggregate


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Proyecto IA: comparacion de algoritmos de busqueda en laberintos"
    )
    parser.add_argument(
        "--mazes",
        nargs="+",
        required=True,
        help="Rutas de laberintos .txt (idealmente 2 para la prueba final)",
    )
    parser.add_argument(
        "--sim-runs",
        type=int,
        default=25,
        help="Cantidad de puntos de partida aleatorios por laberinto",
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=42,
        help="Semilla para reproducibilidad en simulaciones",
    )
    parser.add_argument(
        "--json-out",
        type=str,
        default=None,
        help="Archivo de salida JSON con todos los resultados",
    )
    parser.add_argument(
        "--visualize-base",
        action=argparse.BooleanOptionalAction,
        default=True,
        help="Muestra visualizacion ASCII del camino en el caso base",
    )
    parser.add_argument(
        "--plots-dir",
        type=str,
        default=None,
        help="Carpeta para exportar graficos e imagenes PNG del resultado",
    )
    return parser.parse_args()


def run_cli() -> int:
    args = parse_args()
    variants = build_algorithm_variants()

    report_payload: dict[str, object] = {
        "sim_runs": args.sim_runs,
        "seed": args.seed,
        "mazes": [],
    }

    plots_root: Path | None = None
    if args.plots_dir:
        plots_root = Path(args.plots_dir)
        plots_root.mkdir(parents=True, exist_ok=True)

    for maze_path in args.mazes:
        path = Path(maze_path)
        maze = Maze.from_file(path)

        base_results = run_base_case(maze, variants)
        random_results, aggregates, by_distance = run_random_simulation(
            maze,
            variants,
            runs=args.sim_runs,
            seed=args.seed,
        )

        print("=" * 96)
        print(f"Laberinto: {path}")
        print(f"Dimensiones: {maze.height}x{maze.width}")
        print("CASO BASE (inicio definido en el laberinto)")
        _print_base_table(base_results)
        if args.visualize_base:
            _print_base_visualizations(maze, base_results)

        print("SIMULACION ALEATORIA")
        print(f"Corridas por algoritmo: {args.sim_runs}")
        _print_aggregate_table(aggregates)

        print("BRANCHING FACTOR PROMEDIO POR DISTANCIA (Manhattan al objetivo)")
        _print_branching_by_distance(by_distance)

        if plots_root is not None:
            maze_slug = _slugify(path.stem)
            target_dir = plots_root / maze_slug
            target_dir.mkdir(parents=True, exist_ok=True)
            exported = _export_graphs(maze, path, base_results, aggregates, by_distance, target_dir)
            if exported:
                print("ARCHIVOS PNG GENERADOS")
                for file_path in exported:
                    print(f"- {file_path}")
            else:
                print("No se pudo exportar imagenes. Verifica que matplotlib este instalado.")

        report_payload["mazes"].append(
            {
                "maze_path": str(path),
                "height": maze.height,
                "width": maze.width,
                "base_results": [_result_to_dict(item) for item in base_results],
                "random_results": [_result_to_dict(item) for item in random_results],
                "simulation_aggregates": [_aggregate_to_dict(item) for item in aggregates],
                "branching_by_distance": by_distance,
            }
        )

    if args.json_out:
        output_path = Path(args.json_out)
        output_path.write_text(json.dumps(report_payload, indent=2), encoding="utf-8")
        print("=" * 96)
        print(f"Reporte JSON guardado en: {output_path}")

    return 0


def _print_base_table(results: list[SearchResult]) -> None:
    headers = [
        "Algoritmo",
        "Heuristica",
        "Nodos visitados",
        "Largo camino",
        "Tiempo (ms)",
        "Encontro salida",
    ]
    rows = []
    for res in results:
        rows.append(
            [
                res.algorithm,
                res.heuristic or "-",
                str(res.explored_nodes),
                str(res.path_length),
                f"{res.elapsed_ms:.3f}",
                "si" if res.found else "no",
            ]
        )
    _print_table(headers, rows)


def _print_aggregate_table(aggregates: list[SimulationAggregate]) -> None:
    headers = [
        "Algoritmo",
        "Heuristica",
        "Exitos",
        "Corridas",
        "Largo promedio",
        "Nodos promedio",
        "Tiempo promedio (ms)",
        "Branching promedio",
    ]
    rows = []
    for agg in aggregates:
        rows.append(
            [
                agg.algorithm,
                agg.heuristic or "-",
                str(agg.success_count),
                str(agg.runs),
                _fmt_optional(agg.avg_path_length, precision=2),
                _fmt_optional(agg.avg_explored_nodes, precision=2),
                _fmt_optional(agg.avg_elapsed_ms, precision=3),
                _fmt_optional(agg.avg_branching_factor, precision=4),
            ]
        )
    _print_table(headers, rows)


def _print_base_visualizations(maze: Maze, results: list[SearchResult]) -> None:
    print("VISUALIZACION DEL CAMINO (caso base)")
    print("Leyenda: # pared | . libre | S inicio | E salida | * camino")
    for res in results:
        title = res.algorithm if res.heuristic is None else f"{res.algorithm}-{res.heuristic}"
        print(f"\n[{title}]")
        if not res.found:
            print("No encontro salida para este algoritmo.")
        rendered = _render_solution_map(maze, res)
        for line in rendered:
            print(line)
    print()


def _render_solution_map(maze: Maze, result: SearchResult) -> list[str]:
    canvas = [["#" if value == "1" else "." for value in row] for row in maze.grid]

    for ex_r, ex_c in maze.exits:
        canvas[ex_r][ex_c] = "E"

    st_r, st_c = result.start
    canvas[st_r][st_c] = "S"

    if result.found and result.goal is not None:
        path_set = set(result.path)
        path_set.discard(result.start)
        path_set.discard(result.goal)

        # Solo pinta el camino interno para mantener visibles inicio y salida.
        for row, col in path_set:
            if canvas[row][col] == ".":
                canvas[row][col] = "*"

        goal_r, goal_c = result.goal
        canvas[goal_r][goal_c] = "E"

    return ["".join(row) for row in canvas]


def _print_branching_by_distance(by_distance: dict[str, dict[int, float]]) -> None:
    for variant_name, distance_map in by_distance.items():
        if not distance_map:
            print(f"- {variant_name}: sin datos")
            continue

        compact = ", ".join(
            f"d={distance}: b={value:.4f}" for distance, value in distance_map.items()
        )
        print(f"- {variant_name}: {compact}")


def _print_table(headers: list[str], rows: list[list[str]]) -> None:
    widths = [len(header) for header in headers]
    for row in rows:
        for idx, value in enumerate(row):
            widths[idx] = max(widths[idx], len(value))

    header_line = " | ".join(header.ljust(widths[idx]) for idx, header in enumerate(headers))
    separator = "-+-".join("-" * widths[idx] for idx in range(len(headers)))
    print(header_line)
    print(separator)
    for row in rows:
        print(" | ".join(value.ljust(widths[idx]) for idx, value in enumerate(row)))
    print()


def _fmt_optional(value: float | None, precision: int) -> str:
    if value is None:
        return "-"
    return f"{value:.{precision}f}"


def _result_to_dict(res: SearchResult) -> dict[str, object]:
    return {
        "algorithm": res.algorithm,
        "heuristic": res.heuristic,
        "start": list(res.start),
        "goal": list(res.goal) if res.goal is not None else None,
        "found": res.found,
        "path_length": res.path_length,
        "explored_nodes": res.explored_nodes,
        "elapsed_ms": res.elapsed_ms,
        "branching_factor": res.branching_factor,
        "distance_to_exit": res.distance_to_exit,
    }


def _aggregate_to_dict(agg: SimulationAggregate) -> dict[str, object]:
    return {
        "algorithm": agg.algorithm,
        "heuristic": agg.heuristic,
        "runs": agg.runs,
        "success_count": agg.success_count,
        "avg_path_length": agg.avg_path_length,
        "avg_explored_nodes": agg.avg_explored_nodes,
        "avg_elapsed_ms": agg.avg_elapsed_ms,
        "avg_branching_factor": agg.avg_branching_factor,
    }


def _slugify(value: str) -> str:
    text = value.strip().lower().replace("*", "star")
    text = re.sub(r"[^a-z0-9_-]+", "_", text)
    return text.strip("_") or "maze"


def _variant_label(result: SearchResult) -> str:
    if result.heuristic is None:
        return result.algorithm
    return f"{result.algorithm}-{result.heuristic}"


def _export_graphs(
    maze: Maze,
    maze_path: Path,
    base_results: list[SearchResult],
    aggregates: list[SimulationAggregate],
    by_distance: dict[str, dict[int, float]],
    target_dir: Path,
) -> list[str]:
    try:
        import matplotlib.pyplot as plt
        from matplotlib.colors import ListedColormap
    except Exception:
        return []

    exported: list[str] = []

    labels = [_variant_label(item) for item in base_results]
    explored = [item.explored_nodes for item in base_results]
    lengths = [item.path_length for item in base_results]
    times = [item.elapsed_ms for item in base_results]

    fig, axes = plt.subplots(3, 1, figsize=(12, 12))
    fig.suptitle(f"Caso base - {maze_path.name}")
    axes[0].bar(labels, explored, color="#355070")
    axes[0].set_ylabel("Nodos visitados")
    axes[1].bar(labels, lengths, color="#6D597A")
    axes[1].set_ylabel("Largo camino")
    axes[2].bar(labels, times, color="#B56576")
    axes[2].set_ylabel("Tiempo (ms)")
    axes[2].tick_params(axis="x", labelrotation=20)
    fig.tight_layout()
    out_base = target_dir / "base_metrics.png"
    fig.savefig(out_base, dpi=160)
    plt.close(fig)
    exported.append(str(out_base))

    agg_labels = [item.algorithm if item.heuristic is None else f"{item.algorithm}-{item.heuristic}" for item in aggregates]
    agg_lengths = [item.avg_path_length or 0.0 for item in aggregates]
    agg_nodes = [item.avg_explored_nodes or 0.0 for item in aggregates]
    agg_times = [item.avg_elapsed_ms or 0.0 for item in aggregates]
    agg_branching = [item.avg_branching_factor or 0.0 for item in aggregates]

    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle(f"Simulacion aleatoria - {maze_path.name}")
    axes[0, 0].bar(agg_labels, agg_lengths, color="#2A9D8F")
    axes[0, 0].set_title("Largo promedio")
    axes[0, 1].bar(agg_labels, agg_nodes, color="#E9C46A")
    axes[0, 1].set_title("Nodos promedio")
    axes[1, 0].bar(agg_labels, agg_times, color="#F4A261")
    axes[1, 0].set_title("Tiempo promedio (ms)")
    axes[1, 1].bar(agg_labels, agg_branching, color="#E76F51")
    axes[1, 1].set_title("Branching promedio")
    for ax in [axes[0, 0], axes[0, 1], axes[1, 0], axes[1, 1]]:
        ax.tick_params(axis="x", labelrotation=20)
    fig.tight_layout()
    out_sim = target_dir / "simulation_metrics.png"
    fig.savefig(out_sim, dpi=160)
    plt.close(fig)
    exported.append(str(out_sim))

    fig, ax = plt.subplots(figsize=(12, 6))
    has_series = False
    for name, dist_map in by_distance.items():
        if not dist_map:
            continue
        has_series = True
        x = list(dist_map.keys())
        y = list(dist_map.values())
        ax.plot(x, y, marker="o", linewidth=1.6, label=name)
    ax.set_title(f"Branching factor por distancia - {maze_path.name}")
    ax.set_xlabel("Distancia Manhattan al objetivo")
    ax.set_ylabel("Branching factor efectivo")
    if has_series:
        ax.legend(fontsize=8)
    ax.grid(alpha=0.25)
    fig.tight_layout()
    out_branch = target_dir / "branching_by_distance.png"
    fig.savefig(out_branch, dpi=160)
    plt.close(fig)
    exported.append(str(out_branch))

    cmap = ListedColormap(["#FFFFFF", "#202020", "#2A9D8F", "#E76F51", "#3A86FF"])
    for result in base_results:
        img = _build_solution_matrix(maze, result)
        fig, ax = plt.subplots(figsize=(6, 6))
        ax.imshow(img, cmap=cmap, interpolation="nearest")
        title = _variant_label(result)
        ax.set_title(f"Ruta encontrada - {title}")
        ax.set_xticks([])
        ax.set_yticks([])
        out_img = target_dir / f"solution_{_slugify(title)}.png"
        fig.tight_layout()
        fig.savefig(out_img, dpi=180)
        plt.close(fig)
        exported.append(str(out_img))

    return exported


def _build_solution_matrix(maze: Maze, result: SearchResult) -> list[list[int]]:
    # 0 libre, 1 pared, 2 camino, 3 salida, 4 inicio.
    matrix = [[1 if cell == "1" else 0 for cell in row] for row in maze.grid]

    for ex_r, ex_c in maze.exits:
        matrix[ex_r][ex_c] = 3

    if result.found and result.goal is not None:
        for row, col in result.path:
            if matrix[row][col] == 0:
                matrix[row][col] = 2

    st_r, st_c = result.start
    matrix[st_r][st_c] = 4

    return matrix
