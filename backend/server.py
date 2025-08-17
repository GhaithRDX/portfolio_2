from fastapi import FastAPI, APIRouter
from fastapi.staticfiles import StaticFiles
from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware
import os
import logging
from pathlib import Path

# Import our modules  
import database
from database import init_database
import routes.auth_routes as auth
import routes.portfolio_routes as portfolio

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# Create the main app
app = FastAPI(
    title="Portfolio API",
    description="Backend API for portfolio website",
    version="1.0.0"
)

# Create a router with the /api prefix
api_router = APIRouter(prefix="/api")

# Health check endpoint
@api_router.get("/")
async def root():
    return {"message": "Portfolio API is running", "status": "healthy"}

# Include routers  
from routes.auth_routes import router as auth_router
from routes.portfolio_routes import router as portfolio_router

api_router.include_router(auth_router)
api_router.include_router(portfolio_router)

# Include the main router
app.include_router(api_router)

# Create static files directory if it doesn't exist
static_dir = ROOT_DIR / "static"
static_dir.mkdir(exist_ok=True)
uploads_dir = static_dir / "uploads"
uploads_dir.mkdir(exist_ok=True)

# Mount static files
app.mount("/static", StaticFiles(directory=str(static_dir)), name="static")

app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=os.environ.get('CORS_ORIGINS', '*').split(','),
    allow_methods=["*"],
    allow_headers=["*"],
)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

@app.on_event("startup")
async def startup_db():
    """Initialize database on startup."""
    await init_database()
    logger.info("✅ Database initialized successfully")


