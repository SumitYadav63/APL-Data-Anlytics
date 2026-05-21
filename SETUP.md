# 🚀 Cricket Intelligence Platform - Setup Guide

## Prerequisites

- **Python 3.10+** installed
- **Node.js 18+** installed
- **CricAPI Key** (get from https://www.cricapi.com/)
- **Ollama Cloud API Key** (for DeepSeek-v4-flash)

---

## 🔧 Quick Setup (Recommended)

### Step 1: Clone and Navigate
```bash
cd cricket-intelligence-platform
```

### Step 2: Configure Environment Variables

Create `.env` file in the root directory:

```bash
# Copy example file
copy .env.example .env
```

Edit `.env` and add your API keys:
```env
CRICAPI_KEY=your_actual_cricapi_key_here
OLLAMA_API_KEY=your_actual_ollama_api_key_here
OLLAMA_MODEL=deepseek-r1:14b
```

### Step 3: Backend Setup

```bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

### Step 4: Frontend Setup

```bash
cd ..\frontend
npm install
copy .env.local.example .env.local
```

Edit `frontend\.env.local`:
```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

### Step 5: Run the Platform

**Terminal 1 - Backend:**
```bash
cd backend
venv\Scripts\activate
uvicorn app.main:app --reload
```

**Terminal 2 - Frontend:**
```bash
cd frontend
npm run dev
```

### Step 6: Access the Platform

- **Frontend:** http://localhost:3000
- **Backend API:** http://localhost:8000
- **API Docs:** http://localhost:8000/docs

---

## 🐳 Docker Setup (Alternative)

If you have Docker installed:

```bash
# Build and run
docker-compose up --build

# Access
# Frontend: http://localhost:3000
# Backend: http://localhost:8000
```

---

## 🧪 Testing the Setup

### Test Backend API

```bash
# Health check
curl http://localhost:8000/health

# Get current matches
curl http://localhost:8000/api/matches/current
```

### Test AI Integration

```bash
# Test match narrative generation
curl -X GET "http://localhost:8000/api/insights/match/{match_id}/narrative"
```

---

## 📊 API Endpoints Overview

### Matches
- `GET /api/matches/current` - Current/live matches
- `GET /api/matches/{match_id}` - Match details
- `GET /api/matches/{match_id}/scorecard` - Match scorecard

### Players
- `GET /api/players` - List players
- `GET /api/players/{player_id}` - Player details

### Analytics
- `GET /api/analytics/player/{player_id}/performance` - Player analytics
- `POST /api/analytics/match/predict` - Match prediction

### AI Insights
- `GET /api/insights/match/{match_id}/narrative` - AI match narrative
- `GET /api/insights/player/{player_id}/form-analysis` - AI player analysis
- `POST /api/insights/match/predict-with-reasoning` - AI match prediction

---

## 🎯 Demo Flow

1. **Start both servers** (backend + frontend)
2. **Open** http://localhost:3000
3. **View live matches** on the dashboard
4. **Click on a match** to see AI insights
5. **Explore analytics** tab for statistics
6. **Test predictions** with match predictor

---

## 🐛 Troubleshooting

### Backend won't start
- Check Python version: `python --version` (should be 3.10+)
- Verify virtual environment is activated
- Check if port 8000 is available

### Frontend won't start
- Check Node version: `node --version` (should be 18+)
- Delete `node_modules` and run `npm install` again
- Check if port 3000 is available

### API Keys not working
- Verify keys are correctly copied to `.env`
- No extra spaces or quotes around keys
- Restart servers after changing `.env`

### CORS errors
- Ensure backend is running on port 8000
- Check `ALLOWED_ORIGINS` in backend config
- Verify `NEXT_PUBLIC_API_URL` in frontend `.env.local`

---

## 📈 Next Steps

1. **Get CricAPI Key:** Visit https://www.cricapi.com/ and sign up
2. **Get Ollama API Key:** Visit Ollama Cloud and get API access
3. **Customize:** Modify components in `frontend/src/components`
4. **Extend:** Add new analytics in `backend/app/services/analytics_service.py`
5. **Deploy:** Use Docker for production deployment

---

## 🎨 Customization

### Change AI Model
Edit `backend/app/core/config.py`:
```python
OLLAMA_MODEL: str = "deepseek-r1:14b"  # Change to your preferred model
```

### Modify UI Theme
Edit `frontend/src/app/globals.css` for color schemes

### Add New Features
- Backend: Add routes in `backend/app/api/`
- Frontend: Add components in `frontend/src/components/`

---

## 📞 Support

For issues or questions:
1. Check API documentation: http://localhost:8000/docs
2. Review error logs in terminal
3. Verify all environment variables are set

---

**Built for Vibe Coding Hackathon** 🏆
