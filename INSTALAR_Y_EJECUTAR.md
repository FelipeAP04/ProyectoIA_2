# Maze Solver - Frontend + Backend

Sistema completo para resolver laberintos usando múltiples algoritmos de búsqueda informada y no informada.

## Estructura

- `api.py`: Backend FastAPI que expone los algoritmos
- `frontend/`: Aplicación React con TypeScript para interfaz de usuario
- `src/`: Backend Python con los algoritmos

## Requerimientos

### Backend

- Python 3.10+
- FastAPI
- Uvicorn
- matplotlib

Instalar dependencias:

```bash
pip install -r requirements.txt
```

### Frontend

- Node.js 18+
- npm o yarn

Instalar dependencias:

```bash
cd frontend
npm install
```

## Ejecución

### 1. Backend API

```bash
# Desde la raíz del proyecto
$env:PYTHONPATH="src"
python api.py
```

La API estará disponible en `http://localhost:8000`

### 2. Frontend (en otra terminal)

```bash
cd frontend
npm run dev
```

El frontend estará en `http://localhost:5173`

## Uso

1. Accede a `http://localhost:5173` en tu navegador
2. Haz clic en "Seleccionar laberinto (.txt)" para cargar un archivo
3. La API procesará el laberinto con todos los algoritmos
4. Verás una tabla de comparación a la izquierda
5. Haz clic en cualquier fila para ver la visualización de la solución
6. Compara nodos visitados, largo del camino y tiempo de ejecución

## Formato del laberinto

Archivo .txt con caracteres:

- `0`: camino libre
- `1`: pared
- `2`: punto de partida
- `3`: punto de salida

Ejemplo: laberinto de 64x64 caracteres

## Algoritmos disponibles

### No informados
- BFS (Breadth-First Search)
- DFS (Depth-First Search)

### Informados
- Greedy Best First Search
  - Con heurística Manhattan
  - Con heurística Euclidiana
- A*
  - Con heurística Manhattan
  - Con heurística Euclidiana

## API Endpoints

- `GET /api/algorithms` - Lista de algoritmos disponibles
- `POST /api/solve` - Procesa un laberinto
- `GET /api/health` - Estado de la API

## Notas

- La visualización usa colores:
  - Blanco: camino libre
  - Negro: pared
  - Azul: camino encontrado
  - Rojo/Naranja: salida
  - Verde: inicio

- El proxy del frontend redirige `/api/*` al backend en `http://localhost:8000`
