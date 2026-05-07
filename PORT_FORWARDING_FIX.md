# Fix Port Forwarding Error in VS Code

## Problem
You're getting "Error forwarding port" when trying to access the application.

## Solution

### Option 1: Manual Port Forwarding (Quick Fix)

1. **Open VS Code Command Palette** (Ctrl+Shift+P or Cmd+Shift+P)

2. **Type and select:** `Forward a Port`

3. **Enter port 5000** for the backend
   - Port: `5000`
   - Click "Forward"

4. **Repeat for port 5173** for the frontend
   - Port: `5173`
   - Click "Forward"

5. **You should now see notifications** saying the ports are forwarded

6. **Click "Open in Browser"** or access:
   - Backend: http://localhost:5000
   - Frontend: http://localhost:5173

---

### Option 2: Use Ports View (Alternative)

1. **Open the Ports view** (look for the "Ports" tab or use keyboard shortcut)
   - Or go to: **View → Appearance → Ports**

2. **Check if ports 5000 and 5173 appear**

3. **If they don't appear**, right-click in the Ports view and select "Forward a Port"

4. **Enter each port number**

---

### Option 3: Automatic Configuration

The `.devcontainer/devcontainer.json` file has been updated with port forwarding configuration. Rebuild the dev container:

1. Open Command Palette (Ctrl+Shift+P)
2. Select: `Dev Containers: Rebuild Container`
3. This will automatically forward ports 5000 and 5173

---

## Verify Servers Are Running

Run this command in the terminal:
```bash
netstat -tlnp 2>/dev/null | grep -E "5000|5173"
```

You should see both ports listed as `LISTEN`.

---

## Access Your Application

Once ports are forwarded:
- **Frontend**: http://localhost:5173
- **Backend API**: http://localhost:5000

---

## If Still Having Issues

1. **Restart the servers:**
   ```bash
   python stop_project.py
   python run_project.py
   ```

2. **Check if ports are in use:**
   ```bash
   lsof -i :5000
   lsof -i :5173
   ```

3. **Kill and restart:**
   ```bash
   pkill -f "python app.py"
   pkill -f "npm run dev"
   python run_project.py
   ```

---

## Keyboard Shortcuts

- **Forward a Port:** Ctrl+Shift+P → "Forward a Port"
- **Open Ports View:** Ctrl+Shift+P → "Ports: Focus on Ports View"

---

**Your servers are running correctly. You just need to expose the ports in VS Code!**
