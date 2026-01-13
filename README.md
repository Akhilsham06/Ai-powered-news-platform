# 🤖 AI Agent News Intelligence Platform (Rag Based)

A fully intelligent news aggregation platform powered by **AI Agents**, **RAG (Retrieval Augmented Generation)**, **RSS Feed Collection**, and **Llama 3.2 LLM**. The system automatically collects real news articles from the internet using AI agents and provides an intelligent chatbot for news queries.

## 🚀 Quick Start

### 1. Clone & Install Dependencies

```bash
# Clone the repository
git clone https://github.com/Akhilsham06/Ai-powered-news-platform.git
cd Ai-powered-news-platform

# Install Backend dependencies
cd Backend && npm install && cd ..

# Install Frontend dependencies
cd Frontend && npm install && cd ..

# Install GenAI service dependencies
cd genai-with-agentic-ai && pip install -r requirements.txt && cd ..
```

### 2. Configure Environment (Optional but Recommended)

Create `.env` file in `genai-with-agentic-ai/` directory:

```bash
# genai-with-agentic-ai/.env
HUGGINGFACE_TOKEN=hf_your_token_here
HF_TOKEN=hf_your_token_here
```

**Get your HuggingFace token:**
1. Go to https://huggingface.co/settings/tokens
2. Create a new token (Read access is sufficient)
3. Copy and paste into `.env` file

> 💡 **Without `.env`**: App falls back to a local Flan-T5 model (slower responses).  
> ✨ **With `HUGGINGFACE_TOKEN` or `HF_TOKEN` set**: App uses Llama 3.2 via the HuggingFace Inference API (serverless, faster). Set either `HUGGINGFACE_TOKEN` or `HF_TOKEN` in `genai-with-agentic-ai/.env` to enable the HF-based model.

### 3. Start All Services

```bash
# Start GenAI, Backend, and Frontend together
bash scripts/start-all.sh
```

**Services will start on:**
- 🤖 GenAI Service: http://localhost:8000
- 🔧 Backend API: http://localhost:5000
- 🎨 Frontend UI: http://localhost:5173

### 4. Trigger News Collection

```bash
# Collect fresh news articles from 60+ RSS feeds
curl -X POST http://localhost:8000/scraper/refresh-news
```

This typically fetches ~21 articles per category (7 sources × ~3 articles per source) across categories — roughly ~120–130 articles in a full refresh.

### 5. Access the Platform

Open **http://localhost:5173** in your browser!

> 💡 **Automated Updates**: News automatically refreshes every 6 hours in the background. A quick initial collection is triggered on service startup to seed the database (it will fall back to sample articles if real scraping fails). To trigger an immediate refresh manually, POST to `http://localhost:8000/scraper/refresh-news`.

**Quick troubleshooting:**
- Check logs to inspect service output: `./logs/genai.log`, `./logs/backend.log`, `./logs/frontend.log`.
- Populate sample articles (useful for local testing): `curl -X POST http://localhost:8000/scraper/populate-samples`.
- Manually ingest a URL: `curl 'http://localhost:8000/agent/ingest?url=<NEWS_URL>'`.
- If a service fails to start, re-run `bash scripts/start-all.sh` and review the log files above.

## ✨ Key Features

### 🌐 Real News Collection
- **RSS Feed Integration**: Automatically collects from TechCrunch, The Verge, BBC, CNBC, ESPN, Variety, and more
- **AI Agent Pipeline**: Manager Agent → News Scraper → Validator → VectorDB
- **Article Discovery**: Intelligent parsing of RSS feeds and homepage article links
- **60+ Sources**: Across Technology, Business, Science, Health, Sports, Entertainment

### 🤖 Intelligent AI Chatbot
- **Always Analytical**: Every query gets AI reasoning from Llama 3.2
- **Top 5 Articles**: Shows related articles with clickable links
- **Category Aware**: Automatically detects topic (tech, health, sports, etc.)
- **Smart Responses**: AI analysis + source articles for every question
- **Auto-scrape fallback**: If the bot can't find recent articles for a "latest"/list query, it will trigger a quick background scrape and retry automatically
- **Powered by Llama 3.2-3B-Instruct** via HuggingFace Inference API

### 🔍 Advanced Features
- **RAG System**: Retrieval Augmented Generation for context-aware responses
- **Vector Search**: Semantic search powered by ChromaDB + Sentence Transformers
- **Real-time Updates**: Automated news collection every 6 hours
- **Smart Categorization**: AI-powered category assignment
- **Beautiful UI**: Modern React + Tailwind CSS design

## 📁 Project Structure

```
Ai-powered-news-platform/
├── Backend/                 # Node.js Express API Gateway
├── Frontend/                # React + TypeScript + Vite
├── genai-with-agentic-ai/  # Python FastAPI with RAG & AI Agents
├── shared/                  # Shared TypeScript schemas
├── scripts/                 # Utility scripts
├── docs/                    # Documentation
└── logs/                    # Application logs
```

## 🛠️ Technology Stack

### Backend Services
- **GenAI Service** (Port 8000): Python FastAPI, LangChain, ChromaDB, Sentence Transformers
- **Backend API** (Port 5000): Node.js, Express (API Gateway)
- **Frontend** (Port 5173): React 18, TypeScript, Vite, TanStack Query, Tailwind CSS

### AI & ML Components
- **LLM**: Llama 3.2-3B-Instruct (HuggingFace Inference API - Serverless)
- **Embeddings**: sentence-transformers/all-MiniLM-L6-v2
- **Vector Database**: ChromaDB for semantic search
- **RAG System**: LangChain for document processing and retrieval
- **News Collection**: BeautifulSoup, feedparser, requests
- **AI Agents**: Manager Agent (orchestrator), News Agent (scraper), Validator Agent

### Data Sources (RSS Feeds)
- **Technology**: TechCrunch, The Verge, ArsTechnica, Wired, BBC Tech
- **Business**: BBC Business, CNBC
- **Science**: Scientific American, Phys.org, Science Daily
- **Health**: BBC Health, Medical News Today
- **Sports**: BBC Sport, ESPN
- **Entertainment**: Variety, Deadline, Hollywood Reporter

## 📚 Architecture & Workflow

### System Architecture
```
┌─────────────┐         ┌──────────────┐         ┌──────────────┐
│  Frontend   │────────>│   Backend    │────────>│   GenAI      │
│  (Port 5173)│         │  (Port 5000) │         │  (Port 8000) │
│  React + UI │<────────│  API Gateway │<────────│  FastAPI     │
└─────────────┘         └──────────────┘         └──────────────┘
                                                          │
                                                          v
                        ┌──────────────────────────────────────┐
                        │  AI Agent Pipeline                   │
                        │  Manager → Scraper → Validator       │
                        └──────────────────────────────────────┘
                                        │
                                        v
                            ┌───────────────────┐
                            │   ChromaDB        │
                            │   Vector Storage  │
                            └───────────────────┘
```

### 📰 Complete News Collection Workflow

#### 1. **Service Startup** (`genai-with-agentic-ai/main.py`)
```
Start GenAI Service → Initialize FastAPI → Load .env (if exists)
                                      ↓
                        Setup Periodic Collection (every 6 hours)
                                      ↓
                        Service Ready on Port 8000
```

#### 2. **News Collection Pipeline** (Manual or Automatic)
```
Trigger: POST /scraper/refresh-news OR Automated 6-hour interval

LangGraph Supervisor (experimental):

- Added a minimal LangGraph-based supervisor to automate decisions between scraping and answering.
- Endpoint: `POST /agent/langgraph/run?query=...` — the supervisor will decide to run the scraper (if query contains keywords like `latest`, `today`, `breaking`, `refresh`) or call the RAG chatbot directly. If scraping runs, the RAG responder is invoked afterward to answer the original query.

Example:
```bash
curl -X POST "http://localhost:8000/agent/langgraph/run?query=latest+technology+news"
```

                                ↓
        Clear Old Articles from VectorDB
                                ↓
    Read NEWS_SOURCES from scraper/sources.py (60+ RSS feeds)
                                ↓
            For each category (Tech, Business, Science, Health, Sports, Entertainment):
                                ↓
            Collect from 7 sources × 3 articles = ~21 articles per category
                                ↓
                    Parse RSS Feed → Extract Article URLs
                                ↓
            For each article URL:
                1. agents/scraper_agent.py: Fetch HTML
                2. extract_main_text_from_html(): Clean content (remove nav, ads)
                3. agents/supervisor_agent.py: Validate & add metadata
                4. rag/vectordb.py: Convert to embeddings
                5. Store in ChromaDB with metadata
                                ↓
        Result: ~126 articles stored across all categories
```

**Key Files:**
- `scraper/sources.py`: RSS feed configuration (60+ sources)
- `agents/scraper_agent.py`: HTML fetching & text extraction
- `agents/supervisor_agent.py`: Orchestration & validation
- `rag/vectordb.py`: Vector storage & semantic search
- `rag/embedder.py`: Text → embeddings conversion

#### 3. **User Access Workflow**

```
User opens http://localhost:5173 (Frontend)
                    ↓
    Frontend requests: GET /api/articles
                    ↓
    Backend (Port 5000) forwards to GenAI (Port 8000)
                    ↓
    GenAI queries ChromaDB → Returns articles
                    ↓
    Articles displayed on homepage with categories
```

### 🤖 Complete Chatbot Workflow

#### User Query Processing

```
User types question in chatbot → Frontend sends POST /api/chat/message
                                            ↓
                    Backend forwards to GenAI /chat/message
                                            ↓
                    api/chat_api.py processes query
                                            ↓
                Detect category (Technology, Health, etc.)
                                            ↓
        Search ChromaDB for top 5 relevant articles
            ↓                                       ↓
    Filter by category                    Semantic similarity search
            ↓                                       ↓
        Get top 5 articles with metadata & source URLs
                                            ↓
            Build context from articles (top 3 for LLM)
                                            ↓
        Call Llama 3.2 API with prompt + context
                                            ↓
        Generate AI Analysis (reasoning & insights)
                                            ↓
    Format Response:
    ┌────────────────────────────────┐
    │ 💡 AI Analysis:                │
    │ [Llama 3.2 reasoning]          │
    │                                │
    │ 📰 Top 5 Related Articles:     │
    │ 1. Title (Category)            │
    │    🔗 [Read full article](url) │
    │ 2. Title (Category)            │
    │    🔗 [Read full article](url) │
    │ ... (5 total)                  │
    └────────────────────────────────┘
                    ↓
    Return to Frontend → Display in chatbot UI
```

**Key Files:**
- `Frontend/src/components/chatbot.tsx`: Chat UI component
- `Backend/controllers/chatController.js`: API proxy
- `genai-with-agentic-ai/api/chat_api.py`: Query processing & LLM integration
- `genai-with-agentic-ai/rag/llm.py`: Llama 3.2 API wrapper
- `genai-with-agentic-ai/rag/rag_chain.py`: RAG pipeline
- `genai-with-agentic-ai/rag/vectordb.py`: Semantic search

## 📂 Detailed File Structure & Roles

### Backend (Node.js API Gateway)
```
Backend/
├── server.js                  # Express server entry point
├── app.js                     # App configuration & middleware
├── controllers/
│   ├── articleController.js   # Proxies requests to GenAI service
│   └── chatController.js      # Proxies chat requests to GenAI
├── models/
│   └── articleModel.js        # Article schema (unused, GenAI handles DB)
└── routes/
    ├── articleRoutes.js       # /api/articles endpoints
    └── chatRoutes.js          # /api/chat endpoints
```

**Key Endpoints:**
- `GET /api/articles` → Fetches all articles from GenAI
- `GET /api/articles/:id` → Fetches single article
- `POST /api/chat` → Sends chat message to GenAI chatbot

### Frontend (React + TypeScript)
```
Frontend/
├── src/
│   ├── main.tsx              # App entry point
│   ├── App.tsx               # Main app component with routing
│   ├── components/
│   │   ├── header.tsx        # Navigation bar
│   │   ├── hero-section.tsx  # Homepage banner
│   │   ├── article-card.tsx  # Article display card
│   │   ├── category-tabs.tsx # Category filter tabs
│   │   ├── chatbot.tsx       # AI chatbot interface (DUAL-MODE)
│   │   ├── search-overlay.tsx# Search functionality
│   │   ├── theme-toggle.tsx  # Dark/light mode switcher
│   │   └── ui/               # Shadcn/ui components
│   ├── pages/
│   │   ├── home.tsx          # Homepage with featured articles
│   │   ├── category.tsx      # Category-filtered view
│   │   ├── article.tsx       # Single article page
│   │   └── admin.tsx         # Admin panel (future)
│   ├── lib/
│   │   ├── api.ts            # Axios instance for API calls
│   │   └── queryClient.ts    # React Query configuration
│   └── hooks/
│       ├── use-mobile.tsx    # Mobile detection hook
│       └── use-toast.ts      # Toast notification hook
```

### GenAI Service (Python FastAPI + AI) - **MODULAR STRUCTURE**
```
genai-with-agentic-ai/
├── main.py                   # FastAPI app entry point
├── agents/                   # AI Agent modules
│   ├── supervisor_agent.py   # Orchestrates collection + manager logic
│   ├── scraper_agent.py      # RSS parser + article scraper
│   └── storage_agent.py      # Content validation before storage
├── api/                      # API route handlers
│   ├── chat_api.py           # /chat/message (DUAL-MODE CHATBOT)
│   └── news_api.py           # /news/fetch, /news/featured
├── rag/                      # RAG (Retrieval Augmented Generation)
│   ├── vectordb.py           # ChromaDB wrapper
│   ├── embedder.py           # Sentence transformer embeddings
│   ├── rag_chain.py          # LangChain RAG pipeline
│   ├── retriever.py          # Document retrieval utilities
│   ├── splitter.py           # Text chunking for large docs
│   └── llm.py                # LLM wrappers (HuggingFace + Local)
├── scraper/                  # News scraping utilities
│   ├── sources.py            # RSS feed configurations
│   ├── fetcher.py            # Web scraping functions
│   └── cleaner.py            # Content cleaning utilities
├── app/routes/               # Legacy route imports (for compatibility)
│   ├── rag_routes.py         # /rag/query
│   ├── agent_routes.py       # /agent/ingest
│   └── scraper_routes.py     # /scraper/cron
└── vector_store/             # ChromaDB persistent storage
```

**Key API Endpoints:**
- `GET /news/fetch?category=Technology&limit=20` → Fetch articles by category
- `GET /news/featured` → Get featured article
- `POST /chat/message` → Chatbot (detects mode: list vs analytical)
- `POST /agent/ingest` → Manually ingest URL
- `GET /scraper/cron` → Manually trigger news collection

## 🎯 How Each Component Works

### 1. RSS Feed Collection (`auto_collector.py`)
```python
# Runs on startup
NEWS_SOURCES = {
    "Technology": [
        {"url": "https://techcrunch.com/feed/", "type": "rss"},
        {"url": "https://www.theverge.com/rss/index.xml", "type": "rss"}
    ],
    # ... more categories
}

# Collects ~7 sources per category (varies) → ~21 articles per category → ~120+ articles total
await auto_collect_news(quick_mode=False)
```

### 2. Dual-Mode Chatbot (`chat_routes.py`)
```python
def detect_query_type(message):
    # List mode keywords
    if any(word in msg for word in ['latest', 'recent', 'top', 'show me']):
        return "list"
    # Analytical mode for reasoning questions
    return "analytical"

# List Mode: Returns articles directly
if query_type == "list":
    results = vectordb.similarity_search(query, k=10, filter={"category": cat})
    return [{"title": doc.title, "url": doc.url} for doc in results]

# Analytical Mode: Uses Llama 3.2 LLM
else:
    # Get relevant articles
    docs = vectordb.similarity_search(query, k=3)
    context = "\n\n".join([doc.page_content for doc in docs])
    
    # Call Llama via HuggingFace API
    llm = HuggingFaceAPILLM(model="meta-llama/Llama-3.2-3B-Instruct")
    answer = llm.invoke(prompt_with_context)
    return {"answer": answer, "sources": docs}
```

### 3. Vector Search (`vectordb.py`)
```python
# Convert text to embeddings using sentence-transformers
embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

# Store in ChromaDB with metadata
vectordb.add_documents([
    Document(
        page_content=article_text,
        metadata={
            "title": title,
            "category": "Technology",
            "source": url,
            "publishDate": datetime.now().isoformat()
        }
    )
])

# Semantic search
results = vectordb.similarity_search(
    query="AI innovations",
    k=10,
    filter={"category": "Technology"}
)
```

## 🔧 Configuration & Environment Variables

### GenAI Service (`.env`) - **OPTIONAL**

> ⚠️ **Important**: The `.env` file is **optional**! The application will work without it.
> - **Without token**: Chatbot uses Flan-T5-base (smaller, faster, but weaker responses)
> - **With token**: Chatbot uses Llama 3.2-3B-Instruct (better reasoning and analytical answers)

**To enable Llama 3.2** (optional but recommended):
1. Create `.env` file in `genai-with-agentic-ai/` directory
2. Add your HuggingFace token:
```bash
HUGGINGFACE_TOKEN=hf_your_token_here  # Get free token from huggingface.co/settings/tokens
HF_TOKEN=hf_your_token_here           # Same token (either variable works)
```

**Get your free token**: Visit [huggingface.co/settings/tokens](https://huggingface.co/settings/tokens) and create a new token.

### Customizing News Sources
Edit `genai-with-agentic-ai/scraper/sources.py`:
```python
NEWS_SOURCES = {
    "YourCategory": [
        {"url": "https://example.com/feed/", "type": "rss"},
        {"url": "https://example.com/news", "type": "discover"}  # HTML parsing
    ]
}
```

## 🚀 How to Run the Application

### Method 1: Quick Start (Recommended)
```bash
# Start all services at once
./scripts/start-all.sh

# Check if all services are running
./scripts/check-status.sh
```

### Method 2: Manual Start (Individual Services)
```bash
# Terminal 1 - Start GenAI Service (Port 8000)
cd genai-with-agentic-ai
uvicorn app.main:app --host 0.0.0.0 --port 8000

# Terminal 2 - Start Backend (Port 5000)
cd Backend
node server.js

# Terminal 3 - Start Frontend (Port 5173)
cd Frontend
npm run dev
```

### Method 3: Background Start (Production-like)
```bash
# Start in background with logs
cd genai-with-agentic-ai
nohup uvicorn app.main:app --host 0.0.0.0 --port 8000 > ../logs/genai.log 2>&1 &

cd Backend
nohup node server.js > ../logs/backend.log 2>&1 &

cd Frontend
nohup npm run dev > ../logs/frontend.log 2>&1 &

# Monitor logs
tail -f logs/*.log
```

## 🔍 Verifying Installation

### Check Service Status
```bash
# Check all services
./scripts/check-status.sh

# Or check individually:
curl http://localhost:8000/              # GenAI: {"status": "GenAI Service Running"}
curl http://localhost:5000/              # Backend: {"status": "Backend Running"}
curl http://localhost:5173/              # Frontend: HTML response
```

### Test News Collection
```bash
# Check collected articles
curl "http://localhost:8000/news/fetch?limit=5" | python3 -m json.tool

# Trigger manual collection
curl http://localhost:8000/scraper/cron

# Check by category
curl "http://localhost:8000/news/fetch?category=Technology&limit=10"
```

### Test Chatbot
```bash
# List mode query
curl -X POST http://localhost:8000/chat/message \
  -H "Content-Type: application/json" \
  -d '{"message": "Show me latest technology news"}'

# Analytical mode query
curl -X POST http://localhost:8000/chat/message \
  -H "Content-Type: application/json" \
  -d '{"message": "Will AI replace human jobs?"}'
```

## 📝 Development Guide

### Prerequisites
- **Node.js** 18+ (for Backend & Frontend)
- **Python** 3.10+ (for GenAI service)
- **Git** (for cloning)
- **8GB RAM** minimum (for embedding models)

### Initial Setup
```bash
# 1. Clone repository
git clone https://github.com/PavankumarPkeshwa/ML-Powered-AI-News-Platform.git
cd ML-Powered-AI-News-Platform

# 2. Install Backend dependencies
cd Backend
npm install
cd ..

# 3. Install Frontend dependencies
cd Frontend
npm install
cd ..

# 4. Install GenAI dependencies
cd genai-with-agentic-ai
pip install -r requirements.txt
cd ..

# 5. Configure HuggingFace token (optional, for better LLM)
cd genai-with-agentic-ai
echo "HUGGINGFACE_TOKEN=your_hf_token_here" > .env
cd ..

# 6. Make scripts executable
chmod +x scripts/*.sh

# 7. Start all services
./scripts/start-all.sh
```

### Getting HuggingFace Token (Optional)
1. Go to https://huggingface.co/settings/tokens
2. Create a new token (read access)
3. Add to `genai-with-agentic-ai/.env`:
   ```bash
   HUGGINGFACE_TOKEN=hf_YourTokenHere
   HF_TOKEN=hf_YourTokenHere
   ```

## 🌟 What Makes This Platform Special

### ✅ Real News Collection
- **No Hardcoded Data**: All articles scraped from real news sources
- **30+ RSS Feeds**: TechCrunch, BBC, ESPN, Scientific American, etc.
- **Auto-Updates**: Collects fresh articles every startup
- **AI-Powered**: Intelligent agent pipeline validates and categorizes

### ✅ Advanced Chatbot
- **Dual-Mode Intelligence**: Switches between list and analytical modes automatically
- **Llama 3.2 LLM**: State-of-the-art language model via HuggingFace API
- **Context-Aware**: Uses RAG to answer based on actual article content
- **Category Detection**: "Show me health news" → filters by Health category

### ✅ Vector-Powered Search
- **Semantic Search**: Finds articles by meaning, not just keywords
- **ChromaDB**: Fast, persistent vector storage
- **Sentence Transformers**: High-quality embeddings (384 dimensions)
- **Metadata Filtering**: Search within specific categories

### ✅ Production-Ready Architecture
- **Microservices**: Separate Frontend, Backend, GenAI services
- **Error Handling**: Comprehensive logging and error recovery
- **Scalable**: Can add more news sources easily
- **Documented**: Extensive inline comments and documentation

## 🐛 Troubleshooting

### ✅ "Will I Get Errors on Next Run?"
**No! The application will run successfully without any `.env` file.** Here's what happens:

- ✅ **All services start normally** (Frontend, Backend, GenAI)
- ✅ **News collection works** (RSS feeds, AI agents, VectorDB)
- ✅ **Chatbot list mode works** ("show me latest news" → returns articles)
- ⚠️ **Chatbot analytical mode** uses Flan-T5 (weaker model) instead of Llama 3.2
  - Still works, but answers may be shorter/less sophisticated
  - To upgrade: Create `.env` file with your HuggingFace token (see Configuration section)

**No errors, no crashes** - just different LLM quality depending on token availability.

### Services Not Starting
```bash
# Check if ports are already in use
lsof -i :5173  # Frontend
lsof -i :5000  # Backend  
lsof -i :8000  # GenAI

# Kill processes if needed
kill -9 <PID>

# Or use the stop script
pkill -f "uvicorn app.main"
pkill -f "node server.js"
pkill -f "vite"
```

### No Articles Showing
```bash
# Manually trigger news collection
curl http://localhost:8000/scraper/cron

# Check GenAI logs
tail -f logs/genai.log

# Verify VectorDB has articles
curl "http://localhost:8000/news/fetch?limit=5" | python3 -m json.tool
```

### Chatbot Not Responding
```bash
# Check if GenAI service is running
curl http://localhost:8000/

# Test chat endpoint
curl -X POST http://localhost:8000/chat/message \
  -H "Content-Type: application/json" \
  -d '{"message": "test"}'

# Check for errors in logs
tail -50 logs/genai.log | grep -i error
```

### Dependencies Issues
```bash
# Backend
cd Backend && npm install --force

# Frontend
cd Frontend && npm install --force

# GenAI - Reinstall with specific versions
cd genai-with-agentic-ai
pip install --upgrade pip
pip install -r requirements.txt --force-reinstall
```

## ⚙️ Complete Configuration Guide

### Environment Variables (.env)

**Location**: `genai-with-agentic-ai/.env`

**Required**: No (optional, but recommended for better chatbot performance)

**Content**:
```bash
# HuggingFace Token for Llama 3.2 API
HUGGINGFACE_TOKEN=hf_your_actual_token_here
HF_TOKEN=hf_your_actual_token_here

# Note: Both variables point to the same token
# The system checks both for compatibility
```

**How to get HuggingFace Token:**
1. Visit https://huggingface.co/
2. Sign up for free account
3. Go to Settings → Access Tokens
4. Create new token (Read access sufficient)
5. Copy token and paste in `.env` file

**Impact of .env file:**
- ✅ **With Token**: Uses Llama 3.2-3B-Instruct via API (fast, intelligent, analytical responses)
- ⚠️ **Without Token**: Uses local Flan-T5-base model (slower, basic responses)

### News Sources Configuration

**File**: `genai-with-agentic-ai/scraper/sources.py`

Currently configured with **60+ RSS feeds**:
- Technology: 10 sources (TechCrunch, Verge, Wired, etc.)
- Business: 10 sources (BBC, CNBC, Bloomberg, etc.)
- Science: 10 sources (Scientific American, Nature, etc.)
- Health: 10 sources (Medical News Today, Mayo Clinic, etc.)
- Sports: 10 sources (ESPN, BBC Sport, etc.)
- Entertainment: 10 sources (Variety, Deadline, etc.)

**Collection Settings**:
- Sources per category: 7
- Articles per source: 3
- Total per category: ~21 articles
- Total across platform: ~126 articles

**To customize**, edit `NEWS_SOURCES` dictionary in `scraper/sources.py`.

### Service Ports

- **Frontend**: 5173 (Vite dev server)
- **Backend**: 5000 (Express API)
- **GenAI**: 8000 (FastAPI service)

To change ports, edit:
- Frontend: `Frontend/vite.config.ts`
- Backend: `Backend/server.js`
- GenAI: `genai-with-agentic-ai/main.py`

## 📊 Project Statistics

- **Lines of Code**: ~5,000+
- **Services**: 3 (Frontend, Backend, GenAI)
- **API Endpoints**: 15+
- **News Sources**: 60+ RSS feeds
- **Categories**: 6 (Technology, Business, Science, Health, Sports, Entertainment)
- **Average Collection**: ~126 articles (21 per category)
- **Automated Refresh**: Every 6 hours
- **Technologies Used**: 15+ (React, FastAPI, ChromaDB, LangChain, Llama 3.2, etc.)

## 🚀 Free Deployment Options

Deploy your platform **100% FREE** with these cloud providers:

### 🏆 Recommended: Render.com (Easiest)

**Free Tier:**
- 750 hours/month per service
- Automatic GitHub deployments
- Custom domains
- Free SSL certificates

**Deploy All Services:**
1. Create account at [render.com](https://render.com)
2. Connect GitHub repository
3. Create 3 services:
   - **GenAI**: Python web service (Root: `genai-with-agentic-ai`, Start: `uvicorn main:app --host 0.0.0.0 --port $PORT`)
   - **Backend**: Node.js web service (Root: `Backend`, Start: `node server.js`)
   - **Frontend**: Static site (Root: `Frontend`, Build: `npm run build`, Publish: `dist`)
4. Add environment variable `HUGGINGFACE_TOKEN` to GenAI service
5. Deploy!

**Cost:** $0/month (services sleep after 15min inactivity)

### ⚡ Alternative: Vercel + HuggingFace Spaces

**Best for Production:**

**Frontend on Vercel (Unlimited Free):**
```bash
cd Frontend
npm install -g vercel
vercel --prod
```

**GenAI on HuggingFace Spaces (Free, 16GB RAM):**
1. Create Space at [huggingface.co/spaces](https://huggingface.co/spaces)
2. Upload `genai-with-agentic-ai` folder
3. Add `HUGGINGFACE_TOKEN` secret
4. Deploy with Docker or Gradio

**Backend on Render (Free):**
- Deploy as web service
- Point to HuggingFace Spaces URL for GenAI

**Cost:** $0/month (no sleep, better performance)

### 🔧 Other Free Options

| Platform | Frontend | Backend | GenAI | Notes |
|----------|----------|---------|-------|-------|
| **Railway.app** | ✅ | ✅ | ✅ | $5/month credit (enough for light usage) |
| **Fly.io** | ✅ | ✅ | ✅ | 3 VMs free, 160GB bandwidth |
| **Netlify** | ✅ | ❌ | ❌ | Frontend only, 100GB bandwidth |
| **GitHub Pages** | ✅ | ❌ | ❌ | Static only, custom domain support |

### ⚠️ Important Notes

**Cold Starts:** Free services sleep after 15min inactivity (30-60s startup time)

**Keep Alive:** Use [cron-job.org](https://cron-job.org) to ping every 14 minutes:
```bash
# Ping URLs every 14 minutes
https://your-backend.onrender.com/
https://your-genai.onrender.com/
```

**VectorDB Persistence:** Free tiers may lose data on restart. Consider:
- Use persistent volumes (Render paid tier: $7/month)
- Rebuild VectorDB on cold start
- Use managed vector DB (Pinecone free tier: 100K vectors)

**Memory Limits:** Free tiers typically 512MB-1GB RAM. May struggle with embeddings. Solutions:
- Use smaller embedding model
- Upgrade to paid tier ($7-15/month)
- Split services across multiple free accounts

### 📋 Quick Deploy to Render

Create `render.yaml` in project root:

```yaml
services:
  - type: web
    name: ml-news-genai
    env: python
    buildCommand: pip install -r requirements.txt
    startCommand: uvicorn main:app --host 0.0.0.0 --port $PORT
    rootDir: genai-with-agentic-ai
    envVars:
      - key: HUGGINGFACE_TOKEN
        sync: false

  - type: web
    name: ml-news-backend
    env: node
    buildCommand: npm install
    startCommand: node server.js
    rootDir: Backend

  - type: web
    name: ml-news-frontend
    env: static
    buildCommand: npm install && npm run build
    staticPublishPath: ./dist
    rootDir: Frontend
```

Then: **Dashboard → New → Blueprint → Connect Repo → Deploy**

**Deployment complete in ~5 minutes!** 🎉

## 🤝 Contributing

Contributions are welcome! Please follow these guidelines:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/YourFeature`)
3. Commit changes (`git commit -m 'Add YourFeature'`)
4. Push to branch (`git push origin feature/YourFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License.

## 👨‍💻 Author

**Pavankumar Pkeshwa**
- GitHub: [@PavankumarPkeshwa](https://github.com/PavankumarPkeshwa)
- Repository: [ML-Powered-AI-News-Platform](https://github.com/PavankumarPkeshwa/ML-Powered-AI-News-Platform)

## 🙏 Acknowledgments

- **HuggingFace** for Llama 3.2 and embedding models
- **LangChain** for RAG framework
- **ChromaDB** for vector storage
- **FastAPI** for modern Python API framework
- **React Team** for the awesome frontend library
- **TanStack Query** for efficient data fetching
- **Tailwind CSS** for beautiful styling
- **Shadcn/ui** for component library

## 📚 Additional Documentation

- [Setup Guide](docs/SETUP_GUIDE.md) - Detailed installation steps
- [Quick Reference](docs/QUICK_REFERENCE.md) - Commands and shortcuts
- [System Flow](docs/SYSTEM_FLOW.md) - Architecture diagrams
- [Chatbot Modes](genai-with-agentic-ai/CHATBOT_MODES.md) - How dual-mode works
- [Implementation Summary](IMPLEMENTATION_SUMMARY.md) - Feature overview

## 🚀 Future Enhancements

### Core Features
- [ ] User authentication and saved articles
- [ ] Social media sharing
- [ ] Article bookmarking
- [ ] Email notifications for new articles
- [ ] Advanced filters (date range, source)
- [ ] Multi-language support
- [ ] Mobile app (React Native)
- [ ] Article summarization
- [ ] Trending topics detection
- [ ] Personalized recommendations

### Traffic Growth Features
- [ ] Newsletter signup and email list building
- [ ] RSS feed for content syndication
- [ ] Social share buttons on articles
- [ ] Public API for developers (free tier)
- [ ] SEO optimization (meta tags, sitemap, schema markup)
- [ ] Analytics integration (Google Analytics/Plausible)
- [ ] "Trending topics" widget to increase engagement
- [ ] User comments and discussions
- [ ] Referral/invite system
- [ ] Browser extension for quick news access

---

**⭐ If you find this project helpful, please give it a star on GitHub!**

## 📈 Traffic & Marketing Strategy

### Phase 1: Initial Launch (Week 1-2)
**Goal**: 500-1,000 visitors

**Actions**:
- ✅ Deploy to production (Vercel + Render)
- 📱 Create social media accounts (Twitter, LinkedIn)
- 🚀 Launch on Product Hunt
- 📝 Share on Reddit (r/SideProject, r/artificial, r/programming)
- 💬 Post in Discord/Slack AI communities
- 📧 Email personal network

**Quick Wins**:
```bash
# Add these to your deployment:
- Google Analytics tracking
- Open Graph meta tags for social sharing
- Sitemap.xml for SEO
- robots.txt configuration
```

### Phase 2: Content Marketing (Month 1)
**Goal**: 5,000-10,000 visitors

**Content Ideas**:
1. **Technical Blog Posts**:
   - "How I Built a News Platform with RAG and Llama 3.2"
   - "Implementing Vector Search with ChromaDB: A Complete Guide"
   - "Building AI Agents for News Collection"
   - "From Zero to Production: Deploying a FastAPI + React App"

2. **Tutorial Videos** (YouTube):
   - Platform walkthrough and demo
   - "How to build your own AI news aggregator"
   - Technical deep-dive into RAG implementation

3. **Platforms to Publish**:
   - Dev.to (tag: #ai #python #react)
   - Hashnode
   - Medium
   - HackerNoon
   - Personal blog

### Phase 3: Community & Growth (Month 2-3)
**Goal**: 50,000+ visitors

**Strategies**:
- 🎯 **SEO Optimization**: Target keywords like "AI news", "tech news aggregator"
- 🤝 **Partnerships**: Collaborate with tech bloggers, newsletters
- 🎁 **Free API Access**: Attract developers with free tier
- 📹 **Guest Posts**: Write for popular tech blogs
- 🎤 **Podcast Appearances**: Share your building journey
- 🏆 **Hackathons**: Showcase at AI/ML competitions
- 📊 **Weekly Stats**: Share "This Week in AI News" summaries

### Traffic Sources to Target

**1. Social Media** (30-40% of traffic)
- Twitter/X: Use hashtags #AI #MachineLearning #NewsAggregator
- LinkedIn: Professional network, technical posts
- Reddit: r/MachineLearning, r/artificial, r/programming, r/webdev
- HackerNews: Submit "Show HN" posts

**2. Search Engines** (20-30% of traffic)
- Target long-tail keywords: "AI-powered news platform", "semantic news search"
- Create category landing pages for SEO
- Add structured data (schema.org)
- Build backlinks through guest posting

**3. Developer Community** (15-25% of traffic)
- GitHub README visibility (add topics/tags)
- Stack Overflow answers linking to your project
- Dev.to and Hashnode articles
- API documentation for developers

**4. Direct & Referral** (10-20% of traffic)
- Email newsletter
- Browser extension
- Partner websites and tech directories
- Product directories (Product Hunt, BetaList, Indie Hackers)

### Viral Growth Features to Add

**1. Social Proof**:
```html
<!-- Add to homepage -->
- "Join 10,000+ readers staying updated with AI-curated news"
- Display real-time article count
- Show trending topics badge
```

**2. Share Incentives**:
- "Share 3 articles, unlock premium features"
- Referral program: Invite friends → Get early access

**3. Gamification**:
- Reading streaks
- Category explorer badges
- "News expert" levels

**4. Content Virality**:
- One-click Twitter/LinkedIn sharing
- Auto-generate share images with article highlights
- "Most shared articles" section

### Metrics to Track

**Week 1-4**:
- ✅ Page views: 1,000+
- ✅ Unique visitors: 500+
- ✅ Avg. session duration: 2+ minutes
- ✅ Bounce rate: <70%

**Month 2-3**:
- 🎯 Page views: 10,000+
- 🎯 Unique visitors: 5,000+
- 🎯 Returning visitors: 20%+
- 🎯 Newsletter subscribers: 500+

**Month 6+**:
- 🚀 Page views: 100,000+
- 🚀 Unique visitors: 50,000+
- 🚀 API users: 100+
- 🚀 Daily active users: 1,000+

### Quick Launch Checklist

**Before Going Live**:
- [ ] Deploy to production (Vercel/Render)
- [ ] Add Google Analytics or Plausible
- [ ] Create social media accounts
- [ ] Add Open Graph meta tags
- [ ] Set up email for newsletters
- [ ] Create Product Hunt listing
- [ ] Prepare demo video/GIF
- [ ] Write launch announcement

**Launch Day**:
- [ ] Post on Product Hunt (Tuesday-Thursday, 12:01 AM PST)
- [ ] Share on Twitter with demo GIF
- [ ] Post on Reddit (r/SideProject, r/artificial)
- [ ] Share on LinkedIn with story
- [ ] Email personal network
- [ ] Post in Discord/Slack communities

**Week 1 Follow-up**:
- [ ] Respond to all comments/feedback
- [ ] Fix reported bugs
- [ ] Write technical blog post
- [ ] Submit to startup directories
- [ ] Reach out to tech journalists/bloggers

### Resources for Traffic Growth

**Free Tools**:
- **Analytics**: Plausible, Google Analytics, Umami
- **SEO**: Google Search Console, Ubersuggest, AnswerThePublic
- **Social Media**: Buffer (scheduling), Canva (graphics)
- **Email**: Mailchimp free tier, ConvertKit
- **Monitoring**: UptimeRobot, StatusCake

**Directories to Submit**:
- Product Hunt
- BetaList
- Indie Hackers
- Hacker News
- AlternativeTo
- SaaSHub
- Startup Stash
- Launching Next

**Communities to Join**:
- Indie Hackers community
- Reddit: r/startups, r/Entrepreneur
- Discord: AI/ML servers, startup communities
- Slack: Tech startup workspaces
- Twitter Spaces: #BuildInPublic community

### Expected Timeline

**Month 1**: Foundation
- 500-1,000 visitors
- Core features stable
- Initial user feedback

**Month 2**: Growth
- 5,000-10,000 visitors  
- Content marketing kicks in
- SEO starts working

**Month 3**: Scale
- 20,000-50,000 visitors
- Community building
- Partnerships formed

**Month 6**: Established
- 100,000+ visitors
- Steady organic traffic
- Revenue opportunities (ads/API)

## 📊 Quick Stats

- Total Articles: 18
- Categories: 6
- Average Read Time: 1-2 minutes per article
- Update Frequency: On-demand (configurable for real-time)

## 🔮 Future Enhancements

- [ ] Real-time news scraping from live sources
- [ ] User authentication and personalization
- [ ] Article bookmarking and favorites
- [ ] Social sharing features
- [ ] Advanced search filters
- [ ] Mobile app

## 🤝 Contributing

This is a portfolio/demo project showcasing AI integration in a news platform.

## 📄 License

MIT License - Feel free to use for learning and portfolio purposes.

## �� Acknowledgments

Built with modern AI technologies:
- LangChain for RAG implementation
- ChromaDB for vector storage
- HuggingFace for embeddings
- React ecosystem for beautiful UI

---

**Status**: ✅ Fully Operational | **Version**: 2.0 | **Last Updated**: December 2025
