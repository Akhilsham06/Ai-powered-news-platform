from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import asyncio
import logging
from dotenv import load_dotenv
import sys
import os

# Add current directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Load environment variables from .env file
load_dotenv()

# Verify HuggingFace token is loaded
hf_token = os.getenv("HUGGINGFACE_TOKEN")
if hf_token:
    print(f"✅ HuggingFace token loaded: {hf_token[:10]}...")
else:
    print("⚠️ No HuggingFace token found - will use free models only")

# Importing our route modules
# Each route file will contain endpoints for RAG, Agents, Scraper
from app.routes import rag_routes, agent_routes, scraper_routes
from api import news_api, chat_api
from agents.supervisor_agent import initialize_news_collection

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Create FastAPI instance
app = FastAPI(
    title="GenAI News Intelligence API",
    description="RAG + Agentic AI + Scraper + VectorDB + News + Chatbot",
    version="1.0.0"
)

# Add CORS middleware for frontend communication
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify your frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include all API routes
app.include_router(rag_routes.router)
app.include_router(agent_routes.router)
app.include_router(scraper_routes.router)
app.include_router(news_api.router)
app.include_router(chat_api.router)


# Startup event - automatically collect news
@app.on_event("startup")
async def startup_event():
    """
    Run on application startup.
    Automatically collects REAL news from internet using AI agents.
    Sets up periodic news collection every 6 hours.
    """
    logger.info("🚀 Starting GenAI News Service...")
    logger.info("📰 AI-powered news collection ready")
    logger.info("🤖 AI Agents: News Scraper → Validator → VectorDB Storage")
    
    # Start periodic collection (every 6 hours) - first run will happen after 6 hours
    from agents.supervisor_agent import periodic_news_collection, initialize_news_collection
    asyncio.create_task(periodic_news_collection(interval_hours=6))

    # Also kick off an initial collection on startup (quick mode), falling back to samples
    # This ensures the UI has articles available immediately without manual intervention
    asyncio.create_task(initialize_news_collection(use_samples=True))
    
    logger.info("✅ Service ready!")
    logger.info("⏰ Automatic news updates every 6 hours (initial run started at boot)")
    logger.info("💡 Trigger manual collection: POST /scraper/refresh-news")


# Root sanity check
@app.get("/")
def home():
    return {
        "status": "GenAI Service Running 🚀", 
        "endpoints": ["/news", "/chat", "/agent", "/scraper", "/rag"],
        "features": ["Auto News Collection", "AI Chatbot", "Agentic Processing"]
    }
