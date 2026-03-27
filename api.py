from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from pathlib import Path
import tempfile
import json
import io
import base64
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

from maze_solver.maze import Maze
from maze_solver.simulator import build_algorithm_variants, run_base_case
from maze_solver.types import SearchResult

app = FastAPI(title="Maze Solver API", version="1.0")

# Permitir CORS para el frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/api/algorithms")
def get_algorithms():
    """Retorna lista de algoritmos disponibles con sus heurísticas."""
    variants = build_algorithm_variants()
    algorithms = []
    for variant in variants:
        algorithms.append({
            "id": variant.name,
            "name": variant.name,
            "algorithm": variant.algorithm,
            "heuristic": variant.heuristic,
        })
    return {"algorithms": algorithms}


@app.post("/api/solve")
async def solve_maze(file: UploadFile = File(...)):
    """Carga un laberinto, resuelve con todos los algoritmos y retorna resultados."""
    try:
        # Leer contenido del archivo
        contents = await file.read()
        
        # Guardar temporalmente
        with tempfile.NamedTemporaryFile(mode="w+b", delete=False, suffix=".txt") as tmp:
            tmp.write(contents)
            tmp_path = tmp.name
        
        try:
            maze = Maze.from_file(tmp_path)
            
            if not maze.starts:
                raise ValueError("El laberinto no tiene punto de partida (2)")
            if not maze.exits:
                raise ValueError("El laberinto no tiene punto de salida (3)")
            
            variants = build_algorithm_variants()
            results = run_base_case(maze, variants)
            
            # Convertir resultados a JSON
            maze_data = {
                "width": maze.width,
                "height": maze.height,
                "grid": maze.grid,
                "starts": maze.starts,
                "exits": maze.exits,
            }
            
            results_data = [_result_to_json(res, maze) for res in results]
            
            # Generar gráficos
            charts = _generate_charts(results)
            
            return {
                "success": True,
                "maze": maze_data,
                "results": results_data,
                "charts": charts,
            }
        finally:
            Path(tmp_path).unlink()
    
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


def _result_to_json(res: SearchResult, maze: Maze) -> dict:
    """Convierte SearchResult a JSON incluyendo la matriz de solución."""
    matrix = _build_solution_matrix(maze, res)
    return {
        "algorithm": res.algorithm,
        "heuristic": res.heuristic,
        "found": res.found,
        "path_length": res.path_length,
        "explored_nodes": res.explored_nodes,
        "elapsed_ms": round(res.elapsed_ms, 3),
        "branching_factor": round(res.branching_factor, 4) if res.branching_factor else None,
        "path": [[r, c] for r, c in res.path],
        "solution_matrix": matrix,
    }


def _build_solution_matrix(maze: Maze, result: SearchResult) -> list[list[int]]:
    """
    Crea matriz numérica: 0=libre, 1=pared, 2=camino, 3=salida, 4=inicio.
    """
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


def _generate_charts(results: list[SearchResult]) -> dict:
    """Genera gráficos y los retorna como base64."""
    charts = {}
    
    try:
        labels = [_variant_label(item) for item in results]
        explored = [item.explored_nodes for item in results]
        lengths = [item.path_length if item.path_length is not None else 0 for item in results]
        times = [item.elapsed_ms if item.elapsed_ms is not None else 0 for item in results]
        
        # Gráfico de barras - 3 subplots
        fig, axes = plt.subplots(3, 1, figsize=(10, 10))
        fig.suptitle("Comparación de Algoritmos - Caso Base")
        
        axes[0].bar(labels, explored, color="#355070")
        axes[0].set_ylabel("Nodos visitados")
        axes[0].tick_params(axis="x", labelrotation=45)
        
        axes[1].bar(labels, lengths, color="#6D597A")
        axes[1].set_ylabel("Largo del camino")
        axes[1].tick_params(axis="x", labelrotation=45)
        
        axes[2].bar(labels, times, color="#B56576")
        axes[2].set_ylabel("Tiempo (ms)")
        axes[2].tick_params(axis="x", labelrotation=45)
        
        fig.tight_layout()
        charts["base_metrics"] = _fig_to_base64(fig)
        plt.close(fig)
        
        # Gráfico comparativo lado a lado
        fig, ax = plt.subplots(figsize=(12, 5))
        x = range(len(labels))
        width = 0.25
        
        ax.bar([i - width for i in x], explored, width, label="Nodos", color="#3A86FF")
        ax.bar(x, lengths, width, label="Largo", color="#FB5607")
        ax.bar([i + width for i in x], times, width, label="Tiempo (ms)", color="#FFBE0B")
        
        ax.set_ylabel("Valor")
        ax.set_title("Comparación General de Algoritmos")
        ax.set_xticks(x)
        ax.set_xticklabels(labels, rotation=45, ha="right")
        ax.legend()
        fig.tight_layout()
        charts["comparison"] = _fig_to_base64(fig)
        plt.close(fig)
        
        return charts
    except Exception as e:
        print(f"Error generating charts: {e}")
        return {}


def _variant_label(result: SearchResult) -> str:
    """Retorna etiqueta legible del algorithm."""
    if result.heuristic is None:
        return result.algorithm
    return f"{result.algorithm}-{result.heuristic}"


def _slugify(text: str) -> str:
    """Convierte texto a slug válido."""
    import re
    text = text.lower().replace("*", "star")
    text = re.sub(r"[^a-z0-9_-]+", "_", text)
    return text.strip("_")


def _fig_to_base64(fig) -> str:
    """Convierte figura de matplotlib a base64 data URL."""
    buffer = io.BytesIO()
    fig.savefig(buffer, format='png', dpi=100, bbox_inches='tight')
    buffer.seek(0)
    image_base64 = base64.b64encode(buffer.read()).decode()
    buffer.close()
    return f"data:image/png;base64,{image_base64}"


@app.get("/api/health")
def health():
    """Health check."""
    return {"status": "ok"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
