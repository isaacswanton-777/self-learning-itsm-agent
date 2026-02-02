import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Base paths
BASE_DIR = Path(__file__).parent.parent
AGENTS_MD_PATH = BASE_DIR / "AGENTS.md"
DATA_DIR = BASE_DIR / "data"
TICKETS_DIR = DATA_DIR / "tickets"
PROPOSED_UPDATES_DIR = DATA_DIR / "proposed_updates"
REPORTS_DIR = DATA_DIR / "reports"

# Ensure directories exist
for dir_path in [TICKETS_DIR, PROPOSED_UPDATES_DIR, REPORTS_DIR]:
    dir_path.mkdir(parents=True, exist_ok=True)

# Gemini API configuration
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.0-flash")

# Server configuration
HOST = os.getenv("HOST", "0.0.0.0")
PORT = int(os.getenv("PORT_V2", "8001"))  # Different port for v2
