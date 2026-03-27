import { useState, useEffect } from 'react';
import './App.css';
import { MazePicker } from './components/MazePicker';
import { MazeCanvas } from './components/MazeCanvas';
import { ComparisonTable } from './components/ComparisonTable';
import { ChartViewer } from './components/ChartViewer';
import { mazeAPI, MazeData, SolutionMatrix } from './services/mazeAPI';

interface AppState {
  loading: boolean;
  error: string | null;
  maze: MazeData | null;
  results: SolutionMatrix[];
  charts: { [key: string]: string };
  selectedAlgorithm: string;
}

function App() {
  const [state, setState] = useState<AppState>({
    loading: false,
    error: null,
    maze: null,
    results: [],
    charts: {},
    selectedAlgorithm: '',
  });

  const [apiHealth, setApiHealth] = useState(false);

  useEffect(() => {
    mazeAPI.getHealth().then(setApiHealth);
  }, []);

  const handleFileSelected = async (file: File) => {
    setState(prev => ({ ...prev, loading: true, error: null }));
    try {
      const response = await mazeAPI.solveMaze(file);
      setState(prev => ({
        ...prev,
        maze: response.maze,
        results: response.results,
        charts: response.charts || {},
        selectedAlgorithm: response.results[0]
          ? `${response.results[0].algorithm}-${response.results[0].heuristic || 'none'}`
          : '',
        loading: false,
      }));
    } catch (err: any) {
      setState(prev => ({
        ...prev,
        error: err.response?.data?.detail || 'Error al procesar el laberinto',
        loading: false,
      }));
    }
  };

  const handleSelectAlgorithm = (id: string) => {
    setState(prev => ({ ...prev, selectedAlgorithm: id }));
  };

  const selectedResult = state.results.find(
    r => `${r.algorithm}-${r.heuristic || 'none'}` === state.selectedAlgorithm
  );

  return (
    <div className="app">
      <header className="header">
        <h1>Solucionador de Laberintos</h1>
        <p>Compara algoritmos de búsqueda informada y no informada</p>
      </header>

      <main className="main">
        {!apiHealth && (
          <div className="error-banner">
            API no disponible. Asegúrate de ejecutar: python api.py
          </div>
        )}

        <MazePicker onFileSelected={handleFileSelected} loading={state.loading} />

        {state.error && (
          <div className="error-message">{state.error}</div>
        )}

        {state.maze && state.results.length > 0 && (
          <div className="results-container">
            <div className="results-top">
              <div className="col-left">
                <ComparisonTable
                  results={state.results}
                  selectedId={state.selectedAlgorithm}
                  onSelect={handleSelectAlgorithm}
                />
              </div>

              <div className="col-middle">
                {selectedResult ? (
                  <MazeCanvas maze={state.maze} solution={selectedResult} />
                ) : (
                  <div className="placeholder">Selecciona un algoritmo</div>
                )}
              </div>
            </div>

            <div className="charts-section">
              {Object.keys(state.charts).length > 0 ? (
                <ChartViewer charts={state.charts} />
              ) : (
                <div className="placeholder">Gráficos</div>
              )}
            </div>
          </div>
        )}

        {!state.maze && !state.loading && (
          <div className="welcome-message">
            <h2>Bienvenido</h2>
            <p>Carga un laberinto en formato .txt para comenzar</p>
            <div className="format-info">
              <strong>Formato esperado:</strong>
              <ul>
                <li>0 = camino libre</li>
                <li>1 = pared</li>
                <li>2 = punto de partida</li>
                <li>3 = punto de salida</li>
              </ul>
            </div>
          </div>
        )}
      </main>
    </div>
  );
}

export default App;
