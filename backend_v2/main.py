"""
Self-Learning ITSM Agent - Backend V2 (Agents.md Architecture)

FastAPI server using the agents.md pattern for context management.
Runs on port 8001 by default to allow side-by-side comparison with V1.
"""

import sys
from pathlib import Path

# Add the project root to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from backend_v2.config import HOST, PORT
from backend_v2.routers import tickets, agent

# Create FastAPI app
app = FastAPI(
    title="Self-Learning ITSM Agent V2",
    description="ITSM ticket processing using agents.md architecture",
    version="2.0.0"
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
app.include_router(agent.router)


@app.get("/api/health")
async def health_check():
    """Health check endpoint"""
    from backend_v2.services.gemini_client import gemini_client
    from backend_v2.services.agent_orchestrator import agent_orchestrator
    
    gemini_ok = await gemini_client.check_connection()
    context_summary = agent_orchestrator.get_context_summary()
    
    return {
        "status": "healthy" if gemini_ok else "degraded",
        "version": "2.0.0",
        "architecture": "agents.md",
        "gemini_connected": gemini_ok,
        "agent_context": context_summary
    }


@app.get("/api/info")
async def info():
    """API information"""
    return {
        "name": "Self-Learning ITSM Agent V2",
        "version": "2.0.0",
        "architecture": "agents.md",
        "description": "Uses a single AGENTS.md file for all agent context and instructions"
    }


# Mount static files for frontend
frontend_path = Path(__file__).parent.parent / "frontend"
if frontend_path.exists():
    app.mount("/", StaticFiles(directory=str(frontend_path), html=True), name="static")


def main():
    """Run the server"""
    print(f"🚀 Starting ITSM Agent V2 (agents.md architecture) on {HOST}:{PORT}")
    uvicorn.run(app, host=HOST, port=PORT)


if __name__ == "__main__":
    main()

