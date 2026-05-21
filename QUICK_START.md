# ⚡ Quick Start Guide

Get the Cricket Intelligence Platform running in **5 minutes**!

---

## 🎯 Prerequisites

Before starting, ensure you have:
- ✅ Python 3.10 or higher
- ✅ Node.js 18 or higher
- ✅ CricAPI key (get from https://www.cricapi.com/)
- ✅ Ollama Cloud API key

---

## 🚀 Setup Steps

### Step 1: Configure API Keys (1 minute)

1. Navigate to the project folder:
```bash
cd cricket-intelligence-platform
```

2. Create `.env` file:
```bash
copy .env.example .env
```

3. Open `.env` and add your keys:
```env
CRICAPI_KEY=your_cricapi_key_here
OLLAMA_API_KEY=your_ollama_api_key_here
OLLAMA_MODEL=deepseek-r1:14b
```

---

### Step 2: Start Backend (2 minutes)

**Option A: Using the batch script (Windows)**
```bash
start-backend.bat
```

**Option B: Manual setup**
```bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

✅ Backend running at: **http://localhost:8000**

---

### Step 3: Start Frontend (2 minutes)

**Open a NEW terminal window**

**Option A: Using the batch script (Windows)**
```bash
start-frontend.bat
```

**Option B: Manual setup**
```bash
cd frontend
npm install
copy .env.local.example .env.local
npm run dev
```

✅ Frontend running at: **http://localhost:3000**

---

## 🎉 You're Ready!

### Access the Platform
- **Dashboard:** http://localhost:3000
- **API Docs:** http://localhost:8000/docs
- **Health Check:** http://localhost:8000/health

### Test It Works

1. **Open browser:** http://localhost:3000
2. **See live matches** on the dashboard
3. **Click "AI Insights"** tab
4. **Explore analytics** tab

---

## 🧪 Quick Tests

### Test Backend API
```bash
# Health check
curl http://localhost:8000/health

# Get matches
curl http://localhost:8000/api/matches/current
```

### Test Frontend
- Open http://localhost:3000
- Should see the dashboard
- Tabs should be clickable
- UI should be responsive

---

## 🐛 Troubleshooting

### Backend Issues

**Port 8000 already in use:**
```bash
# Kill the process using port 8000
netstat -ano | findstr :8000
taskkill /PID <PID> /F
```

**Module not found:**
```bash
# Reinstall dependencies
pip install -r requirements.txt
```

**API key errors:**
- Check `.env` file exists in project root
- Verify no extra spaces around keys
- Restart backend after changing `.env`

### Frontend Issues

**Port 3000 already in use:**
```bash
# Use a different port
npm run dev -- -p 3001
```

**Module not found:**
```bash
# Delete and reinstall
rmdir /s /q node_modules
npm install
```

**API connection errors:**
- Ensure backend is running on port 8000
- Check `.env.local` has correct API URL
- Verify CORS settings in backend

---

## 📚 Next Steps

### Explore Features
1. **Live Matches** - View real-time cricket scores
2. **AI Insights** - See AI-generated match narratives
3. **Analytics** - Explore player performance metrics
4. **Predictions** - Test match outcome predictions

### Read Documentation
- **SETUP.md** - Detailed setup guide
- **FEATURES.md** - Complete feature list
- **ARCHITECTURE.md** - Technical deep-dive
- **DEMO_GUIDE.md** - Hackathon demo script

### Customize
- **Backend:** Modify `backend/app/services/`
- **Frontend:** Edit `frontend/src/components/`
- **AI Prompts:** Update `backend/app/services/ollama_service.py`

---

## 🎯 Common Commands

### Backend
```bash
# Start server
uvicorn app.main:app --reload

# Run with specific host/port
uvicorn app.main:app --host 0.0.0.0 --port 8000

# Check Python version
python --version
```

### Frontend
```bash
# Start dev server
npm run dev

# Build for production
npm run build

# Start production server
npm start

# Check Node version
node --version
```

### Docker (Alternative)
```bash
# Build and start both services
docker-compose up --build

# Stop services
docker-compose down

# View logs
docker-compose logs -f
```

---

## ✅ Verification Checklist

After setup, verify:
- [ ] Backend responds at http://localhost:8000
- [ ] API docs load at http://localhost:8000/docs
- [ ] Frontend loads at http://localhost:3000
- [ ] Dashboard shows UI (even if no matches)
- [ ] No console errors in browser
- [ ] No errors in backend terminal

---

## 🎨 What You Should See

### Backend Terminal
```
INFO:     Uvicorn running on http://0.0.0.0:8000
INFO:     Application startup complete.
```

### Frontend Terminal
```
- ready started server on 0.0.0.0:3000
- Local:        http://localhost:3000
```

### Browser (http://localhost:3000)
- Header: "🏏 Cricket Intelligence"
- Tabs: "Live Matches", "AI Insights", "Analytics"
- Modern gradient background
- Responsive layout

---

## 🚨 Emergency Reset

If everything breaks:

```bash
# Backend reset
cd backend
rmdir /s /q venv
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt

# Frontend reset
cd frontend
rmdir /s /q node_modules
rmdir /s /q .next
npm install
```

---

## 📞 Getting Help

### Check These First
1. **Environment variables** - Are API keys set correctly?
2. **Port conflicts** - Are ports 3000 and 8000 available?
3. **Dependencies** - Are all packages installed?
4. **Python/Node versions** - Are they compatible?

### Debug Mode
```bash
# Backend with debug logging
uvicorn app.main:app --reload --log-level debug

# Frontend with verbose output
npm run dev -- --verbose
```

---

## 🎯 Success Indicators

You're ready to demo when:
- ✅ Both servers running without errors
- ✅ Frontend loads and looks good
- ✅ API docs accessible
- ✅ At least one feature works
- ✅ No console errors

---

## ⏱️ Time Breakdown

- **API Keys:** 1 minute
- **Backend Setup:** 2 minutes
- **Frontend Setup:** 2 minutes
- **Verification:** 1 minute
- **Total:** ~6 minutes

---

## 🎉 You're All Set!

Now you can:
- Explore the platform
- Test all features
- Prepare your demo
- Customize as needed

**Happy Hacking! 🚀**

---

**Need more details?** Check:
- SETUP.md - Comprehensive setup guide
- DEMO_GUIDE.md - How to present
- FEATURES.md - What the platform does
- ARCHITECTURE.md - How it works
