#!/bin/bash

# PQC IoT-Blockchain Project - Stop Script
# This script stops all running project processes

echo "Stopping all PQC project processes..."

# Kill Flask backend processes
echo "Stopping Flask backend..."
pkill -f "python app.py" || echo "No Flask process found"

# Kill Vite frontend processes  
echo "Stopping Vite frontend..."
pkill -f "npm run dev" || echo "No npm process found"

# Kill any remaining node processes on port 5173
pkill -f "node" || echo "No node processes found"

# Kill any Python processes on port 5000
pkill -f "python" || echo "No python processes found"

echo "✅ All processes stopped!"
