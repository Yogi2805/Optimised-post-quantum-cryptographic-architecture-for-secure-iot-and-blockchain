#!/usr/bin/env python3
"""
PQC IoT-Blockchain Project - Run Script
Starts both backend (Flask) and frontend (Vite) servers
"""

import subprocess
import sys
import os
import signal
import time
from pathlib import Path

# Get project directory
PROJECT_DIR = Path(__file__).parent.absolute()
os.chdir(PROJECT_DIR)

print("=" * 50)
print("PQC IoT-Blockchain Project")
print("=" * 50)

# Install dependencies
print("\n📦 Installing dependencies...")

# Backend dependencies
print("Installing backend dependencies...")
result = subprocess.run(
    [sys.executable, "-m", "pip", "install", "-q", "-r", "backend/requirements.txt"],
    cwd=PROJECT_DIR
)
if result.returncode != 0:
    print("❌ Failed to install backend dependencies")
    sys.exit(1)

# Frontend dependencies
print("Installing frontend dependencies...")
result = subprocess.run(
    ["npm", "install", "-q"],
    cwd=PROJECT_DIR / "frontend"
)
if result.returncode != 0:
    print("❌ Failed to install frontend dependencies")
    sys.exit(1)

print("\n✅ Dependencies installed!")
print("\n🚀 Starting servers...")
print("   Backend:  http://localhost:5000")
print("   Frontend: http://localhost:5173")
print()

# Start backend
print("Starting Flask backend...")
backend_process = subprocess.Popen(
    [sys.executable, "app.py"],
    cwd=PROJECT_DIR / "backend"
)
print(f"Backend PID: {backend_process.pid}")

# Wait a moment for backend to start
time.sleep(2)

# Start frontend
print("Starting Vite frontend...")
frontend_process = subprocess.Popen(
    ["npm", "run", "dev"],
    cwd=PROJECT_DIR / "frontend"
)
print(f"Frontend PID: {frontend_process.pid}")

print("\n✅ Both servers are running!")
print("Press Ctrl+C to stop all servers.")
print()

# Handle graceful shutdown
def signal_handler(sig, frame):
    print('\n\nStopping servers...')
    backend_process.terminate()
    frontend_process.terminate()
    
    try:
        backend_process.wait(timeout=5)
        frontend_process.wait(timeout=5)
    except subprocess.TimeoutExpired:
        backend_process.kill()
        frontend_process.kill()
    
    print('✅ All processes stopped.')
    sys.exit(0)

signal.signal(signal.SIGINT, signal_handler)
signal.signal(signal.SIGTERM, signal_handler)

# Keep the script running
try:
    backend_process.wait()
    frontend_process.wait()
except KeyboardInterrupt:
    signal_handler(None, None)
