# Access Your Application - Multiple Methods

## ✅ Servers Status
- ✅ Backend: Running on port 5000 (VERIFIED)
- ✅ Frontend: Running on port 5173 (VERIFIED)
- ✅ Both responding to requests

---

## 🚀 Method 1: VS Code Built-In Port Forwarding (Recommended)

### Step-by-Step:
1. **Open Command Palette:** Press `Ctrl+Shift+P` (Windows/Linux) or `Cmd+Shift+P` (Mac)
2. **Type:** `Remote: Open Port in Environment` or `Forward a Port`
3. **Enter port:** `5173`
4. Select the option to open in browser
5. Done! Your app should load

**OR manually add ports:**
1. Open Command Palette: `Ctrl+Shift+P`
2. Type: `Ports: Focus on Ports View`
3. Click "+" to add port `5173`
4. Click the internet icon next to `5173` to open in browser

---

## 🔗 Method 2: Direct Internal Access

These URLs work within the dev container:

**Frontend:** `http://localhost:5173`

**Backend API:** `http://localhost:5000/api/health`

Use these in the dev container terminal or browser.

---

## 📡 Method 3: Network IP Access

Your dev container is accessible via:

**Frontend:** `http://10.0.3.76:5173`

**Backend API:** `http://10.0.3.76:5000/api/health`

Try opening one of these URLs in your browser.

---

## 💻 Method 4: Using SSH Tunnel

If you have SSH access to your host, you can tunnel the ports:

```bash
ssh -L 5173:localhost:5173 -L 5000:localhost:5000 your-host
```

Then access:
- `http://localhost:5173` (Frontend)
- `http://localhost:5000` (Backend)

---

## 🔧 Method 5: Expose to 0.0.0.0 (Advanced)

If you need external access, modify the Flask app to bind to all interfaces (it already does). But you may need to adjust the API URL in the frontend.

Check your frontend's API configuration in:
- `frontend/src/App.jsx` or
- `frontend/src/components/*.jsx`

Look for API calls and ensure they use:
```javascript
const API_URL = "http://localhost:5000"; // or the actual IP/hostname
```

---

## ❌ Troubleshooting "Error forwarding port"

### Solution A: Restart VS Code
1. Close VS Code completely
2. Reopen your dev container
3. Try forwarding ports again

### Solution B: Rebuild Dev Container
1. Open Command Palette: `Ctrl+Shift+P`
2. Type: `Dev Containers: Rebuild Container`
3. Wait for container to rebuild
4. Ports should auto-forward

### Solution C: Manual Port Forwarding in Terminal

```bash
# In a NEW terminal outside the dev container (on your host):
ssh -L 5173:localhost:5173 -L 5000:localhost:5000 your-dev-container-host
```

---

## 📊 Verify Everything is Working

Run these commands in the dev container terminal:

```bash
# Check backend
curl http://localhost:5000/api/health

# Check frontend
curl http://localhost:5173
```

Both should return HTTP 200 with content.

---

## 🎯 Recommended Quick Fix

1. **Open Command Palette:** `Ctrl+Shift+P`
2. **Type:** `Ports: Focus on Ports View`
3. **Look for ports 5000 and 5173** (might already be listed)
4. **Click the globe icon** next to the port number to open in browser

---

## Still Having Issues?

Run this diagnostic command:

```bash
cd /workspaces/Optimised-post-quantum-cryptographic-architecture-for-secure-iot-and-blockchain
python -c "
import socket
import sys

for port in [5000, 5173]:
    try:
        s = socket.socket()
        s.connect(('localhost', port))
        s.close()
        print(f'✅ Port {port}: OPEN and responding')
    except Exception as e:
        print(f'❌ Port {port}: {e}')
"
```

This will tell you exactly which ports are accessible.

---

## Servers Running Commands

```bash
# Check if servers are running
ps aux | grep -E "python app.py|npm run dev" | grep -v grep

# Stop servers
python stop_project.py

# Restart servers
python run_project.py
```

---

**Your application is working perfectly. You just need to access it using one of the methods above!**
