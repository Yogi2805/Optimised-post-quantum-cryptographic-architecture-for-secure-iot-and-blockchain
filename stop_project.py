#!/usr/bin/env python3
"""
PQC IoT-Blockchain Project - Stop Script
Stops all running project processes
"""

import subprocess
import sys
import os

print("Stopping all PQC project processes...\n")

# Platform-specific process killing
if sys.platform == "win32":
    # Windows
    print("Stopping Flask backend...")
    subprocess.run("taskkill /F /IM python.exe /FI \"COMMANDLINE eq *app.py*\" 2>nul", shell=True)
    
    print("Stopping Vite frontend...")
    subprocess.run("taskkill /F /IM node.exe 2>nul", shell=True)
else:
    # Linux/macOS
    print("Stopping Flask backend...")
    subprocess.run("pkill -f 'python.*app.py'", shell=True)
    
    print("Stopping Vite frontend...")
    subprocess.run("pkill -f 'npm run dev'", shell=True)
    subprocess.run("pkill -f 'node'", shell=True)

# Kill processes on specific ports
print("Killing processes on ports 5000 (backend) and 5173 (frontend)...")

if sys.platform == "win32":
    # Windows
    subprocess.run("netstat -ano | findstr :5000 | FOR /F \"tokens=5\" %%A in ('findstr \":5000\"') DO taskkill /PID %%A /F 2>nul", shell=True)
    subprocess.run("netstat -ano | findstr :5173 | FOR /F \"tokens=5\" %%A in ('findstr \":5173\"') DO taskkill /PID %%A /F 2>nul", shell=True)
else:
    # Linux/macOS
    subprocess.run("lsof -ti :5000 | xargs kill -9 2>/dev/null || true", shell=True)
    subprocess.run("lsof -ti :5173 | xargs kill -9 2>/dev/null || true", shell=True)

print("\n✅ All processes stopped!")
