import axios from 'axios';

const API_BASE = 'http://localhost:8000/api';

const api = axios.create({
  baseURL: API_BASE,
  headers: {
    'Content-Type': 'application/json',
  },
});

export interface Algorithm {
  id: string;
  name: string;
  algorithm: string;
  heuristic: string | null;
}

export interface SolutionMatrix {
  algorithm: string;
  heuristic: string | null;
  found: boolean;
  path_length: number;
  explored_nodes: number;
  elapsed_ms: number;
  branching_factor: number | null;
  path: [number, number][];
  solution_matrix: number[][];
}

export interface MazeData {
  width: number;
  height: number;
  grid: string[];
  starts: [number, number][];
  exits: [number, number][];
}

export interface SolveResponse {
  success: boolean;
  maze: MazeData;
  results: SolutionMatrix[];
  charts?: {
    [key: string]: string;
  };
}

export const mazeAPI = {
  getAlgorithms: async (): Promise<Algorithm[]> => {
    const res = await api.get('/algorithms');
    return res.data.algorithms;
  },

  solveMaze: async (file: File): Promise<SolveResponse> => {
    const formData = new FormData();
    formData.append('file', file);
    
    const res = await api.post('/solve', formData, {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
    });
    return res.data;
  },

  getHealth: async (): Promise<boolean> => {
    try {
      const res = await api.get('/health');
      return res.status === 200;
    } catch {
      return false;
    }
  },
};
