# 🏏 Cricket Intelligence Platform

<div align="center">

![Cricket Intelligence](https://img.shields.io/badge/Cricket-Intelligence-blue?style=for-the-badge&logo=cricket)
![AI Powered](https://img.shields.io/badge/AI-Powered-purple?style=for-the-badge&logo=openai)
![Real-time](https://img.shields.io/badge/Real--time-Analytics-green?style=for-the-badge)

**Next-Generation Cricket Analytics Platform with AI-Powered Insights**

[Features](#-features) • [Demo](#-demo) • [Installation](#-installation) • [Architecture](#-architecture) • [API](#-api-documentation) • [Contributing](#-contributing)

</div>

---

## 🌟 Overview

Cricket Intelligence Platform is a cutting-edge, full-stack web application that revolutionizes how cricket fans experience live matches. By combining real-time data from Cricbuzz API with advanced AI analysis powered by DeepSeek, we deliver insights that go beyond traditional scorecards.

### 🎯 What Makes Us Different?

- **🤖 AI-Powered Analysis**: Deep learning models analyze player performances, tactical patterns, and match dynamics in real-time
- **📊 Real-Time Data**: Live match updates, scores, and statistics from Cricbuzz API
- **🎨 Premium UI/UX**: Glassmorphism design with smooth animations and responsive layouts
- **⚡ Lightning Fast**: Optimized performance with Next.js 14 and FastAPI
- **🔮 Predictive Insights**: AI-driven match predictions and player form analysis
- **📱 Fully Responsive**: Seamless experience across desktop, tablet, and mobile devices

---

## ✨ Features

### 🏆 Core Features

#### 1. **Live Match Tracking**
- Real-time score updates every 30 seconds
- Live match status with animated indicators
- Team scores with detailed innings breakdown
- Venue and match format information

#### 2. **AI-Powered Deep Insights**
- **Match Summary**: AI-generated narrative of match progression
- **Key Players Identification**: Automatic detection of match-winning performances
- **Tactical Analysis**: Strategic insights based on strike rates, boundaries, and bowling economy
- **Match Predictions**: AI-driven outcome predictions with confidence scores
- **Performance Stats**: Top batting and bowling performances with detailed metrics

#### 3. **Player Analytics**
- Comprehensive player statistics
- Batting performance: Runs, balls, strike rate, boundaries
- Bowling performance: Wickets, economy, overs bowled
- Impact assessment (High/Medium/Low)

#### 4. **Premium User Interface**
- Glassmorphism design with animated backgrounds
- Smooth transitions and hover effects
- Color-coded team scores and status badges
- Expandable insight cards with rich content
- Dark mode optimized for extended viewing

### 🔧 Technical Features

- **Hybrid AI Approach**: Rule-based analysis + AI enhancement for reliability
- **Graceful Degradation**: Works even if AI service is unavailable
- **Error Handling**: Robust error handling with user-friendly messages
- **API Rate Limiting**: Smart retry logic for API calls
- **Caching Strategy**: Optimized data fetching to reduce API calls
- **Type Safety**: Full TypeScript implementation in frontend

---

## 🎬 Demo

### Screenshots

#### Home Dashboard
![Dashboard](https://via.placeholder.com/800x400/1e293b/ffffff?text=Live+Matches+Dashboard)

#### AI Insights Panel
![AI Insights](https://via.placeholder.com/800x400/1e293b/ffffff?text=AI+Powered+Insights)

#### Player Performance
![Player Stats](https://via.placeholder.com/800x400/1e293b/ffffff?text=Player+Performance+Analytics)

### Live Demo
🚀 **[View Live Demo](#)** *(Coming Soon)*

---

## 🛠️ Tech Stack

### Frontend
- **Framework**: Next.js 14 (App Router)
- **Language**: TypeScript
- **Styling**: TailwindCSS
- **UI Components**: Shadcn UI
- **State Management**: React Hooks
- **HTTP Client**: Fetch API

### Backend
- **Framework**: FastAPI (Python 3.11+)
- **API Integration**: RapidAPI (Cricbuzz)
- **AI Engine**: Ollama Cloud (DeepSeek-R1:14B)
- **HTTP Client**: httpx
- **Logging**: Loguru
- **Validation**: Pydantic

### DevOps
- **Containerization**: Docker & Docker Compose
- **Environment Management**: Python venv, npm
- **Version Control**: Git

---

## 📦 Installation

### Prerequisites

Before you begin, ensure you have the following installed:
- **Node.js** (v18 or higher) - [Download](https://nodejs.org/)
- **Python** (v3.11 or higher) - [Download](https://www.python.org/)
- **Git** - [Download](https://git-scm.com/)
- **Docker** (Optional) - [Download](https://www.docker.com/)

### 🚀 Quick Start (5 Minutes)

#### 1. Clone the Repository
```bash
git clone https://github.com/SumitYadav63/APL-Data-Anlytics.git
cd APL-Data-Anlytics
```

#### 2. Backend Setup

```bash
# Navigate to backend directory
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Configure environment variables
copy .env.example .env
# Edit .env and add your API keys (see Configuration section)

# Start backend server
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Backend will be running at: **http://localhost:8000**

#### 3. Frontend Setup

Open a new terminal:

```bash
# Navigate to frontend directory
cd frontend

# Install dependencies
npm install

# Configure environment variables
copy .env.local.example .env.local
# Edit .env.local if needed

# Start development server
npm run dev
```

Frontend will be running at: **http://localhost:3000**

### 🐳 Docker Setup (Alternative)

```bash
# Build and start all services
docker-compose up --build

# Run in detached mode
docker-compose up -d

# Stop services
docker-compose down
```

---

## ⚙️ Configuration

### Backend Environment Variables

Create `backend/.env` file:

```env
# RapidAPI Cricbuzz Configuration
RAPIDAPI_KEY=your_rapidapi_key_here
RAPIDAPI_HOST=cricbuzz-cricket.p.rapidapi.com
RAPIDAPI_BASE_URL=https://cricbuzz-cricket.p.rapidapi.com

# Ollama Cloud Configuration (Optional - for AI enhancement)
OLLAMA_API_KEY=your_ollama_api_key_here
OLLAMA_BASE_URL=https://api.ollama.com
OLLAMA_MODEL=deepseek-r1:14b

# Application Configuration
ENVIRONMENT=development
DEBUG=true
LOG_LEVEL=INFO
```

### Frontend Environment Variables

Create `frontend/.env.local` file:

```env
# API Configuration
NEXT_PUBLIC_API_URL=http://localhost:8000
```

### 🔑 Getting API Keys

#### RapidAPI (Required)
1. Sign up at [RapidAPI](https://rapidapi.com/)
2. Subscribe to [Cricbuzz Cricket API](https://rapidapi.com/cricketapilive/api/cricbuzz-cricket)
3. Copy your API key from the dashboard
4. Add to `backend/.env` as `RAPIDAPI_KEY`

#### Ollama Cloud (Optional - for AI Enhancement)
1. Sign up at [Ollama](https://ollama.com/)
2. Generate an API key
3. Add to `backend/.env` as `OLLAMA_API_KEY`

**Note**: The platform works without Ollama API key using intelligent rule-based analysis. AI enhancement is optional.

---

## 🏗️ Architecture

### System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                         Frontend                             │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  Next.js 14 + TypeScript + TailwindCSS              │  │
│  │  - Live Match Dashboard                              │  │
│  │  - AI Insights UI                                    │  │
│  │  - Responsive Components                             │  │
│  └──────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
                            ↕ HTTP/REST
┌─────────────────────────────────────────────────────────────┐
│                      Backend API                             │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  FastAPI + Python                                    │  │
│  │  ┌────────────┐  ┌────────────┐  ┌────────────┐    │  │
│  │  │  Matches   │  │  Players   │  │  Insights  │    │  │
│  │  │  API       │  │  API       │  │  API       │    │  │
│  │  └────────────┘  └────────────┘  └────────────┘    │  │
│  └──────────────────────────────────────────────────────┘  │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  Services Layer                                      │  │
│  │  ┌──────────┐  ┌──────────┐  ┌──────────────────┐  │  │
│  │  │Cricbuzz  │  │ Ollama   │  │   Analytics      │  │  │
│  │  │Service   │  │ Service  │  │   Service        │  │  │
│  │  └──────────┘  └──────────┘  └──────────────────┘  │  │
│  └──────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
                ↕                           ↕
┌──────────────────────┐      ┌──────────────────────────┐
│   RapidAPI           │      │   Ollama Cloud           │
│   Cricbuzz API       │      │   DeepSeek AI            │
└──────────────────────┘      └──────────────────────────┘
```

### Project Structure

```
cricket-intelligence-platform/
├── backend/
│   ├── app/
│   │   ├── api/              # API route handlers
│   │   │   ├── matches.py    # Match endpoints
│   │   │   ├── players.py    # Player endpoints
│   │   │   ├── insights.py   # AI insights endpoints
│   │   │   └── analytics.py  # Analytics endpoints
│   │   ├── core/             # Core configuration
│   │   │   └── config.py     # Settings management
│   │   ├── models/           # Pydantic models
│   │   │   ├── match.py
│   │   │   ├── player.py
│   │   │   └── insights.py
│   │   ├── services/         # Business logic
│   │   │   ├── cricbuzz_service.py
│   │   │   ├── ollama_service.py
│   │   │   └── analytics_service.py
│   │   └── main.py           # FastAPI application
│   ├── requirements.txt      # Python dependencies
│   ├── Dockerfile
│   └── .env
├── frontend/
│   ├── src/
│   │   ├── app/              # Next.js app directory
│   │   │   ├── page.tsx      # Home page
│   │   │   ├── layout.tsx    # Root layout
│   │   │   └── globals.css   # Global styles
│   │   ├── components/       # React components
│   │   │   ├── matches/
│   │   │   │   └── MatchCard.tsx
│   │   │   ├── insights/
│   │   │   │   └── InsightCard.tsx
│   │   │   └── ui/           # Shadcn UI components
│   │   └── lib/              # Utilities
│   │       ├── api-client.ts # API client
│   │       └── utils.ts      # Helper functions
│   ├── package.json
│   ├── Dockerfile
│   └── .env.local
├── docker-compose.yml
├── README.md
├── ARCHITECTURE.md
├── FEATURES.md
└── .gitignore
```

---

## 📡 API Documentation

### Base URL
```
http://localhost:8000
```

### Endpoints

#### Matches

##### Get Live Matches
```http
GET /api/matches/live
```

**Response:**
```json
{
  "typeMatches": [
    {
      "seriesMatches": [
        {
          "seriesAdWrapper": {
            "matches": [
              {
                "matchInfo": {
                  "matchId": "152229",
                  "team1": {"teamName": "India"},
                  "team2": {"teamName": "Australia"},
                  "status": "India won by 5 wickets"
                }
              }
            ]
          }
        }
      ]
    }
  ]
}
```

##### Get Match Scorecard
```http
GET /api/matches/{match_id}/scorecard
```

#### Insights

##### Get Deep AI Insights
```http
GET /api/insights/match/{match_id}/deep-insights
```

**Response:**
```json
{
  "match_id": "152229",
  "teams": "India vs Australia",
  "insights": {
    "match_summary": "AI-generated match narrative...",
    "key_players": [
      {
        "name": "Virat Kohli",
        "role": "Top Scorer",
        "performance": "89(47) SR: 189.4",
        "impact": "High"
      }
    ],
    "tactical_analysis": "Strategic insights...",
    "prediction": "Match outcome prediction..."
  },
  "batting_performances": [...],
  "bowling_performances": [...]
}
```

#### Players

##### Search Players
```http
GET /api/players/search?name=virat
```

##### Get Player Stats
```http
GET /api/players/{player_id}/stats
```

### Interactive API Docs

Once the backend is running, visit:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

---

## 🎨 UI Components

### Design System

#### Colors
- **Primary**: Purple (#9333ea) to Blue (#3b82f6) gradients
- **Accent**: Pink (#ec4899), Green (#10b981), Yellow (#f59e0b)
- **Background**: Dark slate (#0f172a) with gradient overlays
- **Glass**: Semi-transparent white with backdrop blur

#### Animations
- **Float**: Smooth floating motion for decorative elements
- **Pulse Glow**: Pulsing glow effect for live indicators
- **Slide Up**: Entry animation for cards
- **Shimmer**: Shimmer effect for premium elements
- **Hover Lift**: Elevation on hover

#### Typography
- **Headings**: Bold, gradient text
- **Body**: Clean, readable sans-serif
- **Monospace**: For statistics and scores

---

## 🧪 Testing

### Backend Tests
```bash
cd backend
pytest tests/ -v
```

### Frontend Tests
```bash
cd frontend
npm run test
```

### E2E Tests
```bash
npm run test:e2e
```

---

## 🚀 Deployment

### Backend Deployment (Railway/Render)

1. Create account on [Railway](https://railway.app/) or [Render](https://render.com/)
2. Connect your GitHub repository
3. Set environment variables
4. Deploy!

### Frontend Deployment (Vercel)

```bash
# Install Vercel CLI
npm i -g vercel

# Deploy
cd frontend
vercel
```

Or connect your GitHub repo to [Vercel](https://vercel.com/) for automatic deployments.

### Docker Deployment

```bash
# Build images
docker-compose build

# Push to registry
docker tag cricket-backend your-registry/cricket-backend
docker push your-registry/cricket-backend

# Deploy to your server
docker-compose -f docker-compose.prod.yml up -d
```

---

## 🤝 Contributing

We welcome contributions! Here's how you can help:

### Development Workflow

1. **Fork the repository**
2. **Create a feature branch**
   ```bash
   git checkout -b feature/amazing-feature
   ```
3. **Make your changes**
4. **Commit with conventional commits**
   ```bash
   git commit -m "feat: add amazing feature"
   ```
5. **Push to your fork**
   ```bash
   git push origin feature/amazing-feature
   ```
6. **Open a Pull Request**

### Commit Convention

- `feat:` New feature
- `fix:` Bug fix
- `docs:` Documentation changes
- `style:` Code style changes (formatting)
- `refactor:` Code refactoring
- `test:` Adding tests
- `chore:` Maintenance tasks

### Code Style

- **Python**: Follow PEP 8, use Black formatter
- **TypeScript**: Follow Airbnb style guide, use Prettier
- **Commits**: Use conventional commits

---

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 👥 Authors

**Sumit Yadav**
- GitHub: [@SumitYadav63](https://github.com/SumitYadav63)
- LinkedIn: [Your LinkedIn](#)

---

## 🙏 Acknowledgments

- **Cricbuzz API** for providing real-time cricket data
- **Ollama** for AI inference capabilities
- **DeepSeek** for powerful language models
- **Shadcn UI** for beautiful UI components
- **Vercel** for Next.js framework and hosting

---

## 📞 Support

Having issues? We're here to help!

- 📧 Email: your.email@example.com
- 🐛 [Report Bug](https://github.com/SumitYadav63/APL-Data-Anlytics/issues)
- 💡 [Request Feature](https://github.com/SumitYadav63/APL-Data-Anlytics/issues)
- 💬 [Discussions](https://github.com/SumitYadav63/APL-Data-Anlytics/discussions)

---

## 🗺️ Roadmap

### Phase 1 (Current)
- [x] Live match tracking
- [x] AI-powered insights
- [x] Player statistics
- [x] Premium UI/UX

### Phase 2 (Coming Soon)
- [ ] User authentication
- [ ] Favorite teams/players
- [ ] Match notifications
- [ ] Historical data analysis
- [ ] Fantasy cricket integration

### Phase 3 (Future)
- [ ] Mobile app (React Native)
- [ ] Social features (comments, sharing)
- [ ] Advanced analytics dashboard
- [ ] Video highlights integration
- [ ] Multi-language support

---

## 📊 Project Stats

![GitHub stars](https://img.shields.io/github/stars/SumitYadav63/APL-Data-Anlytics?style=social)
![GitHub forks](https://img.shields.io/github/forks/SumitYadav63/APL-Data-Anlytics?style=social)
![GitHub issues](https://img.shields.io/github/issues/SumitYadav63/APL-Data-Anlytics)
![GitHub pull requests](https://img.shields.io/github/issues-pr/SumitYadav63/APL-Data-Anlytics)

---

<div align="center">

**Made with ❤️ and 🏏 by cricket enthusiasts**

[⬆ Back to Top](#-cricket-intelligence-platform)

</div>
