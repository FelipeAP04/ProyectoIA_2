# Resultados, Discusión e Implementación

## 1. Resultados Obtenidos

### 1.1 Configuración de ejecución

- Laberinto evaluado: examples/maze_ejemplo.txt
- Dimensiones: 64 x 64
- Simulación aleatoria: 30 corridas
- Semilla: 42
- Archivo de salida: reporte_presentacion.json
- Carpeta de gráficas: outputs/maze_ejemplo

### 1.2 Evidencia de resultados y gráficas generadas

Archivos principales generados por la ejecución:

- outputs/maze_ejemplo/base_metrics.png
- outputs/maze_ejemplo/simulation_metrics.png
- outputs/maze_ejemplo/branching_by_distance.png
- outputs/maze_ejemplo/solution_bfs.png
- outputs/maze_ejemplo/solution_dfs.png
- outputs/maze_ejemplo/solution_greedy-manhattan.png
- outputs/maze_ejemplo/solution_greedy-euclidean.png
- outputs/maze_ejemplo/solution_astar-manhattan.png
- outputs/maze_ejemplo/solution_astar-euclidean.png

### 1.3 Caso base (inicio fijo)

| Algoritmo | Heurística | Encontró salida | Largo camino | Nodos visitados | Tiempo (ms) | Branching factor |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| BFS | - | Sí | 128 | 665 | 2.356 | 1.0213 |
| DFS | - | Sí | 128 | 465 | 2.139 | 1.0172 |
| Greedy | Manhattan | Sí | 128 | 240 | 1.708 | 1.0089 |
| Greedy | Euclidiana | Sí | 132 | 402 | 2.587 | 1.0146 |
| A* | Manhattan | Sí | 128 | 547 | 3.062 | 1.0191 |
| A* | Euclidiana | Sí | 128 | 600 | 6.264 | 1.0201 |

### 1.4 Simulación aleatoria (agregados de 30 corridas por algoritmo)

| Algoritmo | Heurística | Corridas | Éxitos | Promedio largo camino | Promedio nodos | Promedio tiempo (ms) | Promedio branching |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| BFS | - | 30 | 12 | 87.33 | 268.37 | 1.207 | 1.0357 |
| DFS | - | 30 | 12 | 106.33 | 327.13 | 1.234 | 1.0443 |
| Greedy | Manhattan | 30 | 12 | 89.00 | 183.30 | 0.986 | 1.0113 |
| Greedy | Euclidiana | 30 | 12 | 91.67 | 197.43 | 1.205 | 1.0208 |
| A* | Manhattan | 30 | 12 | 87.33 | 221.03 | 1.296 | 1.0225 |
| A* | Euclidiana | 30 | 12 | 87.33 | 230.63 | 1.302 | 1.0253 |

## 2. Discusión de implementación y de resultados

### 2.1 ¿Qué desafíos de implementación presentó cada algoritmo?

- BFS:
   - Control correcto de cola y estructura de visitados para evitar ciclos.
   - Mayor consumo de memoria cuando la frontera crece.

- DFS:
   - Alta dependencia del orden de exploración de vecinos.
   - Puede profundizar en ramas poco útiles antes de encontrar salida.

- Greedy Best-First:
   - Alta sensibilidad a la heurística seleccionada.
   - Riesgo de rutas no óptimas si la heurística no representa bien el laberinto real.

- A*:
   - Implementación más compleja por manejo de prioridad y costo acumulado.
   - Si bien orienta mejor la búsqueda, tiene sobrecosto computacional frente a Greedy.

### 2.2 ¿En qué casos es mejor cada algoritmo en comparación con el resto? Justifique.

- BFS:
   - Recomendable cuando la prioridad es garantizar optimalidad en número de pasos sin usar heurística.
   - En caso base logró camino óptimo (128), aunque con mayor exploración (665 nodos).

- DFS:
   - Útil cuando se busca una estrategia simple y rápida de implementar.
   - En este experimento encontró solución en caso base, pero en simulación fue más costoso que BFS en promedio de nodos y longitud.

- Greedy (Manhattan):
   - Mejor cuando importa minimizar tiempo y nodos explorados en la práctica.
   - Fue el mejor en tiempo y nodos en caso base, y también en tiempo promedio de simulación.

- A* (Manhattan):
   - Mejor compromiso cuando se desea combinar optimalidad de ruta con guía heurística.
   - Obtuvo longitud óptima en caso base y buen desempeño global en simulación, aunque más lento que Greedy.

### 2.3 ¿Cómo interpreta los resultados de las métricas obtenidas?

- Nodos visitados:
   - Miden esfuerzo de búsqueda. Menor valor implica mayor eficiencia exploratoria.

- Largo del camino:
   - Mide calidad de solución. Menor valor implica mejor ruta.

- Tiempo de ejecución:
   - Refleja rendimiento real. Depende tanto del número de expansiones como del costo interno del algoritmo.

- Branching factor efectivo:
   - Aproxima el número promedio de decisiones por nivel en el árbol de búsqueda.
   - Valores cercanos a 1 indican exploración bastante canalizada (pocos desvíos efectivos en este laberinto).

### 2.4 ¿Encontró soluciones óptimas?

Sí, en el caso base se encontraron soluciones óptimas de longitud 128 con:

- BFS
- DFS
- Greedy (Manhattan)
- A* (Manhattan)
- A* (Euclidiana)

No óptima en caso base:

- Greedy (Euclidiana), con longitud 132

En simulación aleatoria, no todas las corridas encontraron salida (12/30 para cada variante), por lo que no siempre es posible evaluar optimalidad en cada corrida individual.

## 3. Código

### 3.1 Repositorio público

Link al repositorio público:

- https://github.com/USUARIO/REPOSITORIO

Nota:

- Sustituir el enlace anterior por el URL real del repositorio del proyecto.
- El código debe mantenerse documentado, con estructura clara y nombres legibles para facilitar su evaluación.

## 4. Comando utilizado para generar resultados y gráficas

```powershell
Set-Location "c:\Users\felip\Documents\Studies\Semestre 7\Inteligencia artificial\Proyecto_2\maze_project"
$env:PYTHONPATH = "src"
c:/Users/felip/Documents/Studies/.venv/Scripts/python.exe main.py --mazes "examples/maze_ejemplo.txt" --sim-runs 30 --seed 42 --json-out "reporte_presentacion.json" --plots-dir "outputs"
```

Con este comando se generaron el reporte estructurado y las gráficas utilizadas en esta sección.
