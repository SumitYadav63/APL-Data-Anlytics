# 🏗️ Architecture Documentation

## System Overview

The Cricket Intelligence Platform is a full-stack AI-powered analytics system built with:
- **Backend:** FastAPI (Python) - REST API + AI reasoning
- **Frontend:** Next.js 14 (TypeScript) - Modern React UI
- **AI Layer:** Ollama Cloud (DeepSeek-v4-flash) - Natural language insights
- **Data Source:** CricAPI - Cricket statistics and live data

---

## Architecture Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                         Frontend                             │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  Next.js 14 + TypeScript + TailwindCSS + Shadcn UI  │  │
│  │  - Dashboard                                          │  │
│  │  - Match Cards                                        │  │
│  │  - AI Insight Cards                                   │  │
│  │  - Analytics Charts                                   │  │
│  └──────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
                            ↓ HTTP/REST
┌─────────────────────────────────────────────────────────────┐
│                      Backend API                             │
│  ┌──────────────────────────────────────────────────────┐  │
│  │              FastAPI Application                      │  │
│  │  ┌────────────────────────────────────────────────┐  │  │
│  │  │  API Routes                                     │  │  │
│  │  │  - /api/matches                                 │  │  │
│  │  │  - /api/players                                 │  │  │
│  │  │  - /api/analytics                               │  │  │
│  │  │  - /api/insights                                │  │  │
│  │  └────────────────────────────────────────────────┘  │  │
│  │                                                        │  │
│  │  ┌────────────────────────────────────────────────┐  │  │
│  │  │  Services Layer                                 │  │  │
│  │  │  ┌──────────────┐  ┌──────────────┐           │  │  │
│  │  │  │ CricAPI      │  │ Analytics    │           │  │  │
│  │  │  │ Service      │  │ Service      │           │  │  │
│  │  │  └──────────────┘  └──────────────┘           │  │  │
│  │  │  ┌──────────────┐                              │  │  │
│  │  │  │ Ollama       │                              │  │  │
│  │  │  │ Service      │                              │  │  │
│  │  │  └──────────────┘                              │  │  │
│  │  └────────────────────────────────────────────────┘  │  │
│  └──────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
                ↓                           ↓
    ┌───────────────────┐      ┌───────────────────┐
    │   CricAPI         │      │  Ollama Cloud     │
    │   (External)      │      │  (DeepSeek AI)    │
    └───────────────────┘      └───────────────────┘
```

---

## Component Breakdown

### 1. Frontend Layer

**Technology:** Next.js 14 (App Router) + TypeScript

**Structure:**
```
frontend/src/
├── app/
│   ├── layout.tsx          # Root layout
│   ├── page.tsx            # Home dashboard
│   └── globals.css         # Global styles
├── components/
│   ├── ui/                 # Shadcn UI components
│   │   ├── card.tsx
│   │   ├── badge.tsx
│   │   └── tabs.tsx
│   ├── matches/            # Match-related components
│   │   └── MatchCard.tsx
│   ├── insights/           # AI insight components
│   │   └── InsightCard.tsx
│   └── stats/              # Analytics components
│       └── StatsOverview.tsx
└── lib/
    ├── api-client.ts       # API communication
    └── utils.ts            # Utility functions
```

**Key Features:**
- Server-side rendering (SSR)
- Client-side data fetching
- Responsive design
- Real-time updates
- Interactive visualizations

---

### 2. Backend Layer

**Technology:** FastAPI + Python 3.10+

**Structure:**
```
backend/app/
├── main.py                 # Application entry point
├── core/
│   └── config.py           # Configuration management
├── api/                    # API route handlers
│   ├── matches.py
│   ├── players.py
│   ├── analytics.py
│   └── insights.py
├── services/               # Business logic
│   ├── cricapi_service.py
│   ├── analytics_service.py
│   └── ollama_service.py
└── models/                 # Pydantic schemas
    ├── match.py
    ├── player.py
    ├── analytics.py
    └── insights.py
```

**Design Patterns:**
- **Service Layer Pattern:** Business logic separated from routes
- **Dependency Injection:** Services injected into routes
- **Repository Pattern:** Data access abstraction
- **Singleton Pattern:** Service instances

---

### 3. Services Layer

#### CricAPI Service
**Purpose:** Interface with CricAPI for cricket data

**Responsibilities:**
- Fetch live match data
- Get player information
- Retrieve match scorecards
- Handle API rate limiting
- Error handling and retries

**Key Methods:**
```python
- get_current_matches()
- get_match_info(match_id)
- get_player_info(player_id)
- get_match_scorecard(match_id)
```

#### Analytics Service
**Purpose:** Statistical analysis and calculations

**Responsibilities:**
- Calculate player form scores
- Compute team momentum
- Analyze venue advantages
- Generate win probabilities
- Performance trend analysis

**Key Algorithms:**
- **Form Score:** Weighted average of recent performances
- **Consistency Score:** Standard deviation analysis
- **Momentum:** Exponential moving average of results
- **Win Probability:** Multi-factor statistical model

#### Ollama Service
**Purpose:** AI reasoning and natural language generation

**Responsibilities:**
- Generate match narratives
- Analyze player form with context
- Predict match outcomes with reasoning
- Compare players intelligently
- Explain predictions in simple terms

**AI Prompting Strategy:**
- **System Prompts:** Define AI role and constraints
- **Context Injection:** Provide structured data
- **Output Formatting:** Request specific JSON structures
- **Grounding:** Base responses on statistics, not speculation

---

## Data Flow

### Match Data Flow
```
User Request → Frontend
    ↓
API Client → Backend API (/api/matches/current)
    ↓
CricAPI Service → External CricAPI
    ↓
Data Normalization → Pydantic Models
    ↓
Response → Frontend → UI Rendering
```

### AI Insight Flow
```
User Request → Frontend
    ↓
API Client → Backend API (/api/insights/match/{id}/narrative)
    ↓
CricAPI Service → Fetch Match Data
    ↓
Ollama Service → Generate AI Narrative
    ↓
Response → Frontend → Insight Card
```

### Analytics Flow
```
User Request → Frontend
    ↓
API Client → Backend API (/api/analytics/player/{id}/performance)
    ↓
CricAPI Service → Fetch Player Data
    ↓
Analytics Service → Calculate Metrics
    ↓
Response → Frontend → Charts/Visualizations
```

---

## Key Design Decisions

### 1. Why FastAPI?
- **Performance:** Async support for concurrent requests
- **Type Safety:** Pydantic validation
- **Auto Documentation:** Swagger UI out of the box
- **Modern:** Python 3.10+ features

### 2. Why Next.js 14?
- **App Router:** Modern React patterns
- **SSR/SSG:** Better performance and SEO
- **TypeScript:** Type safety in frontend
- **Developer Experience:** Hot reload, fast refresh

### 3. Why Ollama Cloud?
- **Speed:** Cloud models faster than local
- **Quality:** DeepSeek-v4-flash for superior reasoning
- **Scalability:** No local resource constraints
- **Reliability:** Managed infrastructure

### 4. Why Shadcn UI?
- **Customizable:** Full control over components
- **Accessible:** ARIA compliant
- **Modern:** Latest React patterns
- **Lightweight:** No heavy dependencies

---

## Scalability Considerations

### Current Architecture (MVP)
- Single backend instance
- Client-side data fetching
- No caching layer
- Direct API calls

### Future Enhancements
1. **Caching Layer:** Redis for frequently accessed data
2. **Database:** PostgreSQL for historical data
3. **Load Balancing:** Multiple backend instances
4. **CDN:** Static asset delivery
5. **WebSockets:** Real-time match updates
6. **Message Queue:** Background job processing

---

## Security Considerations

### Current Implementation
- Environment variable management
- CORS configuration
- Input validation (Pydantic)
- Error handling

### Production Requirements
- **Authentication:** JWT tokens
- **Rate Limiting:** Prevent API abuse
- **HTTPS:** Encrypted communication
- **API Key Rotation:** Regular key updates
- **Input Sanitization:** Prevent injection attacks

---

## Performance Optimization

### Backend
- Async/await for I/O operations
- Connection pooling for HTTP clients
- Response caching (future)
- Database indexing (future)

### Frontend
- Code splitting
- Image optimization
- Lazy loading
- Memoization

---

## Testing Strategy

### Backend Testing
- Unit tests for services
- Integration tests for API routes
- Mock external API calls
- Test AI prompt responses

### Frontend Testing
- Component unit tests
- Integration tests
- E2E tests with Playwright
- Visual regression tests

---

## Deployment Architecture

### Development
```
Local Machine
├── Backend (localhost:8000)
└── Frontend (localhost:3000)
```

### Production (Recommended)
```
Cloud Provider (AWS/GCP/Azure)
├── Backend
│   ├── Container (Docker)
│   ├── Load Balancer
│   └── Auto-scaling
├── Frontend
│   ├── Vercel/Netlify
│   └── CDN
└── Database (Optional)
    └── Managed PostgreSQL
```

---

## Monitoring & Observability

### Metrics to Track
- API response times
- Error rates
- AI inference latency
- User engagement
- Cache hit rates

### Tools (Future)
- **Logging:** Loguru (backend), Console (frontend)
- **Monitoring:** Prometheus + Grafana
- **Error Tracking:** Sentry
- **Analytics:** Google Analytics

---

## API Rate Limiting

### CricAPI Limits
- Check your plan limits
- Implement exponential backoff
- Cache responses when possible

### Ollama Cloud Limits
- Monitor token usage
- Implement request queuing
- Optimize prompt length

---

**This architecture is designed for:**
✅ Fast development (hackathon-friendly)
✅ Production-grade patterns
✅ Easy scaling
✅ Maintainability
✅ Demo impact
