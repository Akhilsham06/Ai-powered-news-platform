# AI-Powered News Platform — Architecture & Interview Guide

This document summarizes how the project works, how to run it locally, which files implement which features, typical runtime flows (scraping, RAG, chat), common pitfalls, and suggested short answers you can use in an interview.

---

## Quick Summary
- Name: AI Agent News Intelligence Platform (RAG + Agentic pipelines)
- Components: Frontend (React + Vite), Backend (Node.js Express API gateway), GenAI Service (Python FastAPI with RAG, VectorDB, Agents)
- Purpose: Collect news from RSS and URLs, index articles into Chroma, provide a RAG-powered chatbot (Llama 3.2 via HF or local Flan‑T5 fallback).

---

## Quick Start (run on a fresh machine)
1. Clone & install:

```bash
git clone https://github.com/Akhilsham06/Ai-powered-news-platform.git
cd Ai-powered-news-platform
# Backend
cd Backend && npm install && cd ..
# Frontend
cd Frontend && npm install && cd ..
# GenAI
cd genai-with-agentic-ai && python -m venv .venv && .venv/bin/python -m pip install -r requirements.txt && cd ..
```

2. (Optional) Add HuggingFace token to `genai-with-agentic-ai/.env`:
```
HUGGINGFACE_TOKEN=hf_your_token_here
# or
HF_TOKEN=hf_your_token_here
```
- If set: Chat uses Llama 3.2 via HF Inference API (serverless).
- If not set: fallback local model (Flan‑T5).

3. Start services:
```bash
bash scripts/start-all.sh
# or run services individually (GenAI / Backend / Frontend)
```
4. Check UI at http://localhost:5173

---

## Top-level architecture & file mapping
- Frontend/
  - `src/main.tsx`, `App.tsx`: app entry and routing
  - `src/components/chatbot.tsx`: Chat UI (sends messages to `/api/chat/message`)
  - `src/lib/api.ts`: API wrappers used by UI
  - `src/components/article-card.tsx`: shows articles returned from backend

- Backend/
  - `server.js`, `app.js`: express server, health check
  - `controllers/articleController.js`: proxies `/api/articles` → GenAI `/news/fetch`
  - `controllers/chatController.js`: proxies `/api/chat/message` → GenAI `/chat/message`
  - `routes/*`: route registration

- GenAI (genai-with-agentic-ai/)
  - `main.py`: FastAPI app startup, loads env, starts periodic collection, and now runs an initial collection on startup
  - `agents/`
    - `supervisor_agent.py`: Manager + auto collector, ingest logic, sample population, periodic task
    - `scraper_agent.py`: RSS parsing & HTML extraction
    - `storage_agent.py`: article validation logic
    - `langgraph_supervisor.py`: lightweight optional supervisor that runs `run_langgraph(query)` to decide scrape vs chat
  - `api/`
    - `news_api.py`: `/news/*` endpoints (fetch, featured, trending, search)
    - `chat_api.py`: `/chat/message` endpoint — handles list vs analytical queries, constructs context, calls LLM
  - `rag/`
    - `vectordb.py`: Chroma wrapper, persistent storage in `vector_store/`
    - `embedder.py`: creates embedding model (sentence-transformers/all-MiniLM-L6-v2)
    - `llm.py`: LLM wrappers (HuggingFace API or local fallback)
    - `rag_chain.py`: RAG logic
  - `scraper/`: feed sources, fetcher and cleaner utilities

---

## Runtime flows (what happens on startup & during use)

### Startup
1. `main.py` loads `.env`, initializes models and vector DB.
2. A periodic job (`periodic_news_collection`) is scheduled to run every 6 hours.
3. An **initial collection** (`initialize_news_collection(use_samples=True)`) is triggered at boot so UI is not empty. If real scraping fails, samples are populated.

### News Collection (manual / automatic)
- Manual: `POST /scraper/refresh-news` or `POST /scraper/collect-news` or `GET /scraper/cron` (legacy).
- Automatic: periodic collection runs every 6 hours and clears old articles then re-ingests.
- Each article is fetched, cleaned, optionally validated, embedded, and stored in Chroma with metadata.

### Chat Flow (user asks a question)
1. Frontend sends message → Backend `/api/chat/message` → GenAI `/chat/message`.
2. `chat_api` detects query type: `list` vs `analytical`.
   - List: perform vector search and return top article listings.
   - Analytical: builds context (top articles), calls LLM and returns analysis plus sources.
3. For `list` queries that return no documents, the chat now triggers a quick `auto_collect_news(quick_mode=True)` to fetch recent articles and retries the search (automated Scrape-on-demand behavior).

### LangGraph Supervisor
- `agents/langgraph_supervisor.py` is an optional, minimal LangGraph-based supervisor used by the `POST /agent/langgraph/run` endpoint. It can:
  - Decide to `scrape` (then run scraper → rag) when query contains keywords like `latest`, `today`, `breaking`, `refresh`.
  - Otherwise run RAG directly.
- The system includes a small internal runner so LangGraph is optional (not required to run the system).

---

## Embeddings & LLM behavior
- Embeddings: `sentence-transformers/all-MiniLM-L6-v2` via LangChain embeddings wrapper.
  - If loading fails due to local PyTorch/env mismatch, the system may throw errors like "Cannot copy out of meta tensor". Common fixes: correct `torch` wheel for platform, or use `SentenceTransformer` directly.
- LLMs: If `HUGGINGFACE_TOKEN` or `HF_TOKEN` present, the HF Inference API is used to access Llama 3.2; otherwise a local `google/flan-t5-base` fallback is used.

---

## Common troubleshooting & commands
- Logs: `./logs/genai.log`, `./logs/backend.log`, `./logs/frontend.log` — check these first.
- Seed samples: `curl -X POST http://localhost:8000/scraper/populate-samples`
- Force full refresh: `curl -X POST http://localhost:8000/scraper/refresh-news`
- Check chatbot health: `curl http://localhost:8000/chat/health`
- If embedding/loading errors appear, try reinstalling or pinning `torch`, `transformers`, `sentence-transformers` in the GenAI venv.

---

## Interview Q&A cheat sheet (short answers you can use)

Q: "Is this agentic AI?"
A: "Yes—it's an agentic-inspired pipeline: manager/scraper/validator agents orchestrate news collection, and there's an optional LangGraph supervisor for decision logic. RAG + LLM handles reasoning and response generation."

Q: "How does the news collection work?"
A: "RSS feeds are parsed, article URLs discovered and fetched, significant content is extracted and cleaned, validated, converted to embeddings, and stored in Chroma. The GenAI service exposes endpoints to trigger manual or scheduled collection."

Q: "How do users get answers?"
A: "Frontend requests go to the Backend API which proxies to GenAI. GenAI retrieves relevant docs via vector search, constructs context, and asks the LLM to produce an analysis or returns the top articles directly."

Q: "What happens if you don't have a HF token?"
A: "The system falls back to a local Flan-T5 model for analytical answers; it works offline but is less capable and slower than Llama 3.2 via HF."

Q: "Where would you add monitoring or scale this?"
A: "Add persistent storage (managed Chroma or Milvus), background workers (Celery/RQ), health checks and monitoring (Prometheus/Grafana), and use a managed LLM service for production traffic."

---

## How to demo quickly
1. Start services: `bash scripts/start-all.sh`.
2. Visit http://localhost:5173 — the initial collection seeds articles on startup.
3. Open Chat widget and ask "What are the latest technology news?" — this will show list-mode results or trigger a quick auto-scrape if needed.
4. Show logs to demonstrate scraping, indexing, and the RAG + LLM call.

---

## Where to look in code for features
- Scraper / auto-collection flow: `agents/supervisor_agent.py`, `scraper/` folder
- LangGraph supervisor: `agents/langgraph_supervisor.py`
- Chat + RAG logic: `api/chat_api.py`, `rag/rag_chain.py`, `rag/llm.py`
- Vector DB / embeddings: `rag/vectordb.py`, `rag/embedder.py`
- Frontend chat UI: `Frontend/src/components/chatbot.tsx`

---

If you'd like, I can convert this into a short slide-deck or a one-page cheat-sheet specifically tailored for interviews (2–3 slides). Would you like that next?
