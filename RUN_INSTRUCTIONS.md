# Running the PQC IoT-Blockchain Project

This guide explains how to run and stop the project using various methods.

## Quick Start

Choose your preferred method below:

### Option 1: Python Script (Recommended - Cross-Platform)

**Run the project:**
```bash
python run_project.py
```

**Stop all processes:**
```bash
python stop_project.py
```

---

### Option 2: Shell Script (Linux/macOS)

**Run the project:**
```bash
./run_project.sh
```

**Stop all processes:**
```bash
./stop_project.sh
```

---

### Option 3: Manual Command Line (Both Windows & Linux/macOS)

**Terminal 1 - Start Backend:**
```bash
cd backend
pip install -r requirements.txt
python app.py
```

**Terminal 2 - Start Frontend (in a new terminal):**
```bash
cd frontend
npm install
npm run dev
```

**To stop:** Press `Ctrl+C` in each terminal individually

---

### Option 4: Windows Batch File

**Run the project:**
```bash
run_all.bat
```

**Stop all processes:**
Press `Ctrl+C` in the command window

---

## Accessing the Application

Once both servers are running:

- **Frontend**: http://localhost:5173
- **Backend API**: http://localhost:5000

## System Requirements

- Python 3.8+
- Node.js 16+
- npm 8+

## Ports Used

- **5000**: Flask Backend (Python)
- **5173**: Vite Frontend (Node.js)

## Troubleshooting

### Port Already in Use

If you get "Address already in use" error:

**Linux/macOS:**
```bash
# Kill process on port 5000
lsof -ti :5000 | xargs kill -9

# Kill process on port 5173
lsof -ti :5173 | xargs kill -9
```

**Windows:**
```bash
netstat -ano | findstr :5000
taskkill /PID <PID> /F

netstat -ano | findstr :5173
taskkill /PID <PID> /F
```

### Dependencies Issues

If you get dependency errors, try:
```bash
python run_project.py
```
This automatically reinstalls all dependencies.

---

## Scripts Details

### run_project.sh / run_project.py
- Installs backend dependencies (`pip install -r requirements.txt`)
- Installs frontend dependencies (`npm install`)
- Starts Flask backend on port 5000
- Starts Vite frontend on port 5173
- Gracefully handles Ctrl+C to stop all processes

### stop_project.sh / stop_project.py
- Terminates Flask backend process
- Terminates Vite/Node.js frontend process
- Kills any remaining processes on ports 5000 and 5173 (platform-specific)

---

## Running Individual Components

### Backend Only
```bash
cd backend
pip install -r requirements.txt
python app.py
```

### Frontend Only
```bash
cd frontend
npm install
npm run dev
```

---

## Production Build

For production deployment:
```bash
# Build frontend
cd frontend
npm run build

# Frontend production files will be in frontend/dist/
```

---

## Environment Variables

If needed, you can set environment variables before running:

```bash
# Linux/macOS
export FLASK_ENV=development
export FLASK_DEBUG=1

# Windows
set FLASK_ENV=development
set FLASK_DEBUG=1
```

---

**Enjoy exploring Post-Quantum Cryptography with IoT and Blockchain! 🚀**
