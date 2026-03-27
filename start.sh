#!/bin/bash
# Script para iniciar ambos servidores en paralelo (Linux/Mac)

echo "Dando inicio a Maze Solver..."

# Backend
echo "Iniciando Backend API en puerto 8000..."
export PYTHONPATH=src
python api.py &
BACKEND_PID=$!

# Esperar a que la API esté lista
sleep 3

# Frontend
echo "Iniciando Frontend en puerto 5173..."
cd frontend
npm run dev &
FRONTEND_PID=$!

echo ""
echo "================================"
echo "✅ Servicios levantados:"
echo "  Backend:  http://localhost:8000"
echo "  Frontend: http://localhost:5173"
echo "================================"
echo ""
echo "Presiona Ctrl+C para detener todos los servicios"

# Detener ambos procesos al salir
trap "kill $BACKEND_PID $FRONTEND_PID 2>/dev/null; exit" SIGINT SIGTERM

wait
