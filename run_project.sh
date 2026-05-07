#!/bin/bash

# PQC IoT-Blockchain Project - Run Script
# This script starts both backend and frontend servers

PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$PROJECT_DIR"

echo "=== PQC IoT-Blockchain Project ===="
echo "Installing dependencies..."

# Install backend dependencies
echo "Installing backend dependencies..."
cd backend
pip install -q -r requirements.txt
cd ..

# Install frontend dependencies
echo "Installing frontend dependencies..."
cd frontend
npm install -q
cd ..

echo ""
echo "✅ Dependencies installed!"
echo ""
echo "🚀 Starting servers..."
echo "   Backend: http://localhost:5000"
echo "   Frontend: http://localhost:5173"
echo ""

# Start backend in background
cd backend
python app.py &
BACKEND_PID=$!
echo "Backend PID: $BACKEND_PID"

# Start frontend in background
cd ../frontend
npm run dev &
FRONTEND_PID=$!
echo "Frontend PID: $FRONTEND_PID"

cd ..

# Trap to kill both processes on script exit
trap "echo ''; echo 'Stopping servers...'; kill $BACKEND_PID $FRONTEND_PID 2>/dev/null; echo 'All processes stopped.'; exit 0" SIGINT SIGTERM

echo ""
echo "✅ Both servers are running!"
echo "Press Ctrl+C to stop all servers."
echo ""

# Wait for both processes
wait $BACKEND_PID $FRONTEND_PID
