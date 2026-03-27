import React from 'react';
import './ComparisonTable.css';
import { SolutionMatrix } from '../services/mazeAPI';

interface Props {
  results: SolutionMatrix[];
  selectedId: string;
  onSelect: (id: string) => void;
}

export const ComparisonTable: React.FC<Props> = ({ results, selectedId, onSelect }) => {
  return (
    <div className="comparison-table">
      <h3>Comparación de Algoritmos</h3>
      <div className="table-container">
        <table>
          <thead>
            <tr>
              <th>Algoritmo</th>
              <th>Heurística</th>
              <th>Nodos</th>
              <th>Largo</th>
              <th>Tiempo (ms)</th>
              <th>Branching</th>
            </tr>
          </thead>
          <tbody>
            {results.map((result, idx) => {
              const id = `${result.algorithm}-${result.heuristic || 'none'}`;
              return (
                <tr
                  key={idx}
                  className={`table-row ${selectedId === id ? 'selected' : ''}`}
                  onClick={() => onSelect(id)}
                >
                  <td>{result.algorithm}</td>
                  <td>{result.heuristic || '-'}</td>
                  <td>{result.explored_nodes}</td>
                  <td>{result.path_length}</td>
                  <td>{result.elapsed_ms.toFixed(3)}</td>
                  <td>{result.branching_factor?.toFixed(4) || '-'}</td>
                </tr>
              );
            })}
          </tbody>
        </table>
      </div>
    </div>
  );
};
