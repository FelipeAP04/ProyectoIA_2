@echo off
REM Script para iniciar ambos servidores en Windows

echo Iniciando Maze Solver...
echo.

REM Backend
echo Iniciando Backend API en puerto 8000...
start cmd /k "cd /d %cd% && set PYTHONPATH=src && c:/Users/felip/Documents/Studies/.venv/Scripts/python.exe api.py"

REM Esperar a que la API esté lista
timeout /t 3 /nobreak

REM Frontend
echo Iniciando Frontend en puerto 5173...
start cmd /k "cd /d %cd%\frontend && npm run dev"

echo.
echo ================================
echo Servicios levantados:
echo   Backend:  http://localhost:8000
echo   Frontend: http://localhost:5173
echo ================================
echo.
pause
