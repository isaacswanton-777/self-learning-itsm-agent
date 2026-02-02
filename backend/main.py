"""
ITSM Learning Agent - FastAPI Backend

Main application entry point with static file serving for the frontend.
"""

import sys
from pathlib import Path

# Add the project root to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware

from backend.routers import tickets, skills
from backend.services.gemini_client import gemini_client
from backend.config import HOST, PORT

app = FastAPI(
    title="ITSM Learning Agent",
    description="A self-improving IT Service Management agent using Skills architecture",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(tickets.router)
app.include_router(skills.router)

# Serve frontend
FRONTEND_DIR = Path(__file__).parent.parent / "frontend"


@app.get("/")
async def serve_frontend():
    """Serve the main frontend HTML"""
    return FileResponse(FRONTEND_DIR / "index.html")


# Mount static files
if FRONTEND_DIR.exists():
    app.mount("/css", StaticFiles(directory=FRONTEND_DIR / "css"), name="css")
    app.mount("/js", StaticFiles(directory=FRONTEND_DIR / "js"), name="js")


@app.get("/api/health")
async def health_check():
    """Health check endpoint"""
    gemini_available = await gemini_client.check_connection()
    return {
        "status": "healthy" if gemini_available else "degraded",
        "gemini_available": gemini_available,
        "message": "Gemini API connected" if gemini_available else "Gemini API not available - check your API key"
    }


if __name__ == "__main__":
    import uvicorn
    print(f"🚀 Starting ITSM Agent V1 (Skills architecture) on {HOST}:{PORT}")
    uvicorn.run(app, host=HOST, port=PORT)

