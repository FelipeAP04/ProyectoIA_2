# Proyecto IA - Solucionador de Laberintos

Sistema completo (Backend + Frontend) para resolver y visualizar laberintos usando múltiples algoritmos de búsqueda:

**Algoritmos:**
- BFS (Breadth-First Search)
- DFS (Depth-First Search)
- Greedy Best First Search
- A*

**Heurísticas:**
- Distancia Manhattan
- Distancia Euclidiana

**Interfaz:**
- Frontend interactivo en React con TypeScript
- Backend API REST con FastAPI
- Visualización en tiempo real de soluciones
- Tablas comparativas de métricas

## Metricas reportadas

- Cantidad de nodos visitados
- Largo del camino solucion
- Tiempo de ejecucion
- Branching factor efectivo

## Exportacion de graficos e imagenes

Puedes exportar resultados a PNG usando el parametro `--plots-dir`.
Se generan:

- Graficos de barras del caso base
- Graficos de barras de promedios en simulacion
- Grafico de linea de branching factor por distancia
- Imagen de ruta encontrada por algoritmo

## Estructura

- `main.py`: punto de entrada de consola
- `src/maze_solver/maze.py`: carga y validacion de laberintos
- `src/maze_solver/algorithms.py`: implementaciones BFS, DFS, Greedy, A*
- `src/maze_solver/simulator.py`: caso base y simulacion aleatoria
- `src/maze_solver/metrics.py`: calculo de branching factor
- `src/maze_solver/cli.py`: interfaz de linea de comandos y tablas

## Formato del laberinto

Archivo `.txt` rectangular con caracteres:

- `0`: camino libre
- `1`: pared
- `2`: punto de partida
- `3`: salida

Jerarquia de movimientos aplicada en todos los algoritmos: **Arriba, Derecha, Abajo, Izquierda**.

## Instalación

### Backend

```bash
# Instalar dependencias Python
pip install -r requirements.txt
```

### Frontend

```bash
# Instalar dependencias Node
cd frontend
npm install
```

## Ejecución Rápida

**Opción 1: Con scripts** (Windows)
```powershell
# En PowerShell desde la carpeta raíz
.\start.bat
```

**Opción 2: Manual** (Recomendado para desarrollo)

Terminal 1 - Backend:
```powershell
$env:PYTHONPATH = "src"
python api.py
```

Terminal 2 - Frontend:
```powershell
cd frontend
npm run dev
```

Luego accede a `http://localhost:5173` en tu navegador.

## Uso

1. Abre `http://localhost:5173`
2. Haz clic en "Seleccionar laberinto (.txt)"
3. La API procesará el archivo con todos los algoritmos
4. Compara resultados en la tabla
5. Haz clic en cada fila para visualizar la solución

### CLI (Línea de comandos - alternativa sin frontend)

En PowerShell:

```powershell
$env:PYTHONPATH = "src"
python main.py --mazes "maze1.txt" "maze2.txt" --sim-runs 30 --seed 42 --json-out "reporte.json"
```

Con exportacion de imagenes:

```powershell
$env:PYTHONPATH = "src"
python main.py --mazes "maze1.txt" "maze2.txt" --sim-runs 30 --plots-dir "outputs"
```

La visualizacion del caso base viene activada por defecto. Si deseas desactivarla:

```powershell
$env:PYTHONPATH = "src"
python main.py --mazes "maze1.txt" "maze2.txt" --no-visualize-base
```

Si aun no tienes dos laberintos, puedes correr con uno para validar:

```powershell
$env:PYTHONPATH = "src"
python main.py --mazes "maze_ejemplo.txt" --sim-runs 10
```

## Nota para la presentacion

La salida de consola ya incluye por algoritmo:

- nodos visitados
- largo del camino
- tiempo de ejecucion

Ademas genera un JSON opcional, util para integrarlo luego a frontend.
Si usas `--plots-dir`, tambien guarda archivos PNG por laberinto.

## Visualizacion en consola

Para cada algoritmo en el caso base se imprime el laberinto con este formato:

- `#`: pared
- `.`: camino libre
- `S`: inicio
- `E`: salida
- `*`: camino encontrado
