import React from 'react';
import './MazeCanvas.css';
import { SolutionMatrix, MazeData } from '../services/mazeAPI';

interface Props {
  maze: MazeData;
  solution: SolutionMatrix;
}

export const MazeCanvas: React.FC<Props> = ({ maze, solution }) => {
  const cellSize = 6;
  const colors: Record<number, string> = {
    0: '#FFFFFF', // Libre
    1: '#202020', // Pared
    2: '#3A86FF', // Camino
    3: '#E76F51', // Salida
    4: '#2A9D8F', // Inicio
  };

  return (
    <div className="maze-container">
      <div className="maze-title">
        {solution.algorithm}{solution.heuristic ? ` - ${solution.heuristic}` : ''}
      </div>
      <svg
        width={maze.width * cellSize}
        height={maze.height * cellSize}
        className="maze-svg"
      >
        {solution.solution_matrix.map((row, r) =>
          row.map((cell, c) => (
            <rect
              key={`${r}-${c}`}
              x={c * cellSize}
              y={r * cellSize}
              width={cellSize}
              height={cellSize}
              fill={colors[cell]}
            />
          ))
        )}
      </svg>
      <div className="maze-stats">
        <p><strong>Nodos visitados:</strong> {solution.explored_nodes}</p>
        <p><strong>Largo camino:</strong> {solution.path_length}</p>
        <p><strong>Tiempo:</strong> {solution.elapsed_ms.toFixed(3)} ms</p>
        {solution.branching_factor && (
          <p><strong>Branching factor:</strong> {solution.branching_factor.toFixed(4)}</p>
        )}
      </div>
    </div>
  );
};
