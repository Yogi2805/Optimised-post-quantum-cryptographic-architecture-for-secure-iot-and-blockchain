@echo off
echo ====================================================
echo   PQC IoT-Blockchain Architecture - Starter
echo ====================================================

:: Start Backend
echo [1/2] Starting Flask Backend (Port 5000)...
start cmd /k "cd backend && ..\venv\Scripts\python app.py"

:: Wait a moment for backend to initialize
timeout /t 3 /nobreak > nul

:: Start Frontend
echo [2/2] Starting React Frontend (Port 5173)...
start cmd /k "cd frontend && npm run dev"

echo.
echo ====================================================
echo   Both services are starting in new windows.
echo   - Backend: http://localhost:5000
echo   - Frontend: http://localhost:5173
echo ====================================================
pause
