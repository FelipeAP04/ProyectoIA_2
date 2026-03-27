# GUIA DE PRESENTACIÓN DEL PROYECTO

## Estructura General

```
├── main.py                          # CLI para línea de comandos
├── api.py                           # Backend API REST con FastAPI
├── requirements.txt                 # Dependencias Python
├── src/maze_solver/                 # Core del proyecto
│   ├── maze.py                      # Parser de laberintos
│   ├── algorithms.py                # Implementación de algoritmos
│   ├── heuristics.py                # Heurísticas (Manhattan, Euclidiana)
│   ├── metrics.py                   # Cálculo de branching factor
│   ├── simulator.py                 # Simulación y agregación
│   └── cli.py                       # Interfaz línea de comandos
├── frontend/                        # Frontend React + TypeScript
│   ├── src/
│   │   ├── App.tsx                  # Componente principal
│   │   ├── components/              # Componentes reutilizables
│   │   │   ├── MazePicker.tsx       # Cargador de archivos
│   │   │   ├── MazeCanvas.tsx       # Visualizador
│   │   │   └── ComparisonTable.tsx  # Tabla de resultados
│   │   └── services/
│   │       └── mazeAPI.ts           # Cliente HTTP
│   └── package.json                 # Dependencias Node
├── examples/
│   └── maze_ejemplo.txt             # Laberinto de ejemplo 64x64
├── start.bat                        # Script inicialización (Windows)
└── start.sh                         # Script inicialización (Linux/Mac)
```

## Características Implementadas

### ✅ Backend (Python)

1. **Algoritmos de Búsqueda:**
   - BFS (Breadth-First Search) - No informado
   - DFS (Depth-First Search) - No informado
   - Greedy Best First Search - Informado
   - A* - Informado

2. **Heurísticas:**
   - Distancia Manhattan
   - Distancia Euclidiana

3. **Métricas:**
   - Cantidad de nodos visitados
   - Largo del camino solución
   - Tiempo de ejecución (ms)
   - Branching factor efectivo
   - Branching factor por distancia

4. **API REST (FastAPI):**
   - `GET /api/algorithms` - Lista de algoritmos disponibles
   - `POST /api/solve` - Procesa laberinto
   - `GET /api/health` - Estado del servidor

5. **Exportación:**
   - Resultados en JSON
   - Gráficos en PNG (matplotlib)
   - Visualización ASCII en consola

### ✅ Frontend (React)

1. **Interfaz de Usuario:**
   - Carga de laberintos mediante drag-and-drop o navegador
   - Tabla interactiva con todos los algoritmos
   - Selección por clic en fila para visualizar solución
   - Respuesta en tiempo real

2. **Visualizacion:**
   - Canvas SVG con zoom y renderizado eficiente
   - Código de colores (pared, libre, camino, inicio, salida)
   - Estadísticas por algoritmo

3. **Responsivo:**
   - Diseño adaptable a diferentes pantallas
   - Paleta de colores profesional

## Cómo Ejecutar

### Requisitos
- Python 3.10+
- Node.js 18+
- npm

### Setup Inicial

```powershell
# 1. Instalar dependencias Python
pip install -r requirements.txt

# 2. Instalar dependencias Node
cd frontend
npm install
cd ..
```

### Ejecución

**Opción A: Scripts automáticos**
```powershell
# Windows
.\start.bat

# Linux/Mac
bash start.sh
```

**Opción B: Manual (recomendado)**

Terminal 1:
```powershell
$env:PYTHONPATH = "src"
python api.py
```

Terminal 2:
```powershell
cd frontend
npm run dev
```

Luego abre: `http://localhost:5173`

## Flujo del Proyecto

1. **Usuario carga laberinto** → Frontend
2. **Frontend envía archivo a API** → POST /api/solve
3. **Backend procesa con todos los algoritmos** → Python
4. **API retorna resultados en JSON**
5. **Frontend visualiza:**
   - Tabla con comparación de todos los algoritmos
   - Matriz de solución por algoritmo seleccionado
   - Estadísticas (nodos, tiempo, branching)

## Orden de Movimientos

Todos los algoritmos respetan esta jerarquía:
1. Arriba (fila - 1)
2. Derecha (columna + 1)
3. Abajo (fila + 1)
4. Izquierda (columna - 1)

## Formato de Laberinto

Archivo `.txt` rectangular con caracteres:
- `0` = Camino libre
- `1` = Pared
- `2` = Punto de partida (start)
- `3` = Punto de salida (exit)

Ejemplo: 64x64 caracteres

## Casos de Uso para Presentación

### Demo 1: Interfaz Básica
1. Abre `http://localhost:5173`
2. Haz clic en "Seleccionar laberinto"
3. Carga `examples/maze_ejemplo.txt`
4. Muestra cómo se procesan automáticamente

### Demo 2: Comparación
1. Explora la tabla de comparación
2. Haz clic en diferentes algoritmos
3. Nota las diferencias en nodos explorados
4. Contrasta BFS vs Greedy vs A*

### Demo 3: CLI (si necesitas datos para informe)
```powershell
$env:PYTHONPATH = "src"
python main.py --mazes "examples/maze_ejemplo.txt" --sim-runs 30 --plots-dir "outputs"
```

Esto genera:
- Imágenes PNG con métricas
- Imágenes PNG con soluciones por algoritmo
- Gráficos comparativos

## Claves de Implementación

1. **Split Backend/Frontend** → Fácil de escalar
2. **Conexión en tiempo real** → Resultados inmediatos
3. **Visualización dual** → ASCII + SVG
4. **Métricas completas** → Para análisis exhaustivo
5. **Code profesional** → Comentarios en español

## Problemas Comunes

### API no responde
```powershell
# Verifica que esté corriendo:
curl http://localhost:8000/api/health
```

### Frontend no conecta
- Abre DevTools (F12) → Console
- Verifica que el proxy esté funcionando
- Los requests a `/api/*` deben ir a `localhost:8000`

### Archivo laberinto inválido
- Asegúrate que es `.txt` puro
- Todas las filas deben tener el mismo ancho
- Solo caracteres 0, 1, 2, 3
- Debe tener al menos un `2` (start) y un `3` (exit)

## Siguiente Fase (Opcional)

Para mejorar en futuro:
1. Agregar autenticación de usuarios
2. Guardar historial de laberintos resueltos
3. Permitir descarga de resultados en PDF
4. Agregar animación de búsqueda paso a paso
5. Estadísticas comparativas avanzadas

---

**Listo para presentar. El sistema está completamente funcional y listo para demostración.**
