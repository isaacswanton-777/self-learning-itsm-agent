# Self Learning ITSM Agent

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.109+-green.svg)](https://fastapi.tiangolo.com/)

A **self-improving IT Service Management agent** that uses a modular skills architecture to learn from historical ticket data and proposes new skills for human approval.

## ✨ Features

- **🎫 Ticket Processing** - Parse, categorize, route, and suggest resolutions for ITSM tickets
- **📚 Dual Architecture** - Choose between Skills (V1) or Agents.md (V2) patterns
- **🧠 Learning Loop** - Automatically proposes improvements when it identifies patterns
- **👤 Human-in-the-Loop** - Review and approve proposed changes before deployment
- **🖥️ Web Dashboard** - Real-time ticket processing and management UI

## 🏗️ Architecture Options

This project supports two architectural patterns for comparison:

| Architecture | Description | Best For |
|-------------|-------------|----------|
| **Skills (V1)** | Modular SKILL.md files in `.agent/skills/` | Large teams, complex projects |
| **Agents.md (V2)** | Single AGENTS.md file at repo root | Solo devs, simpler projects |

## 🚀 Quick Start

### Prerequisites

- Python 3.10+
- [Gemini API Key](https://aistudio.google.com/apikey) from Google AI Studio

### Installation

```bash
# Clone the repository
git clone https://github.com/isaacswanton-777/self-learning-itsm-agent.git
cd self-learning-itsm-agent

# Create virtual environment (recommended)
python -m venv .venv
.venv\Scripts\activate  # Windows
# source .venv/bin/activate  # Linux/Mac

# Install dependencies
pip install -r requirements.txt

# Set up environment
cp .env.example .env
# Edit .env and add your GEMINI_API_KEY
```

### Running

```bash
# Start V1 (Skills Architecture) on port 8000
python backend/main.py

# OR Start V2 (Agents.md Architecture) on port 8001
python backend-v2/main.py

# Open the UI in your browser
# Navigate to http://localhost:8000 (V1) or http://localhost:8001 (V2)
```

### Compare Architectures

```bash
# Run both architectures on the same tickets and generate comparison report
python compare_architectures.py
```

## 📁 Project Structure

```
self-learning-itsm-agent/
├── AGENTS.md             # V2: Unified agent instructions
├── .agent/skills/        # V1: Agent Skills (SKILL.md files)
│   ├── categorization/   # Ticket categorization skill
│   ├── resolution/       # Resolution suggestion skill
│   ├── routing/          # Ticket routing skill
│   └── ticket-parser/    # Ticket parsing skill
├── backend/              # V1: Skills-based FastAPI backend
│   ├── main.py           # Application entry point
│   ├── models.py         # Pydantic models
│   ├── routers/          # API routes
│   └── services/         # Business logic (skill_loader, etc.)
├── backend-v2/           # V2: Agents.md-based FastAPI backend
│   ├── main.py           # Application entry point (port 8001)
│   ├── routers/          # API routes (agent.py, tickets.py)
│   └── services/         # Business logic (agent_orchestrator, etc.)
├── frontend/             # Web UI
│   ├── index.html        # Main dashboard
│   ├── css/              # Stylesheets
│   └── js/               # JavaScript
├── data/                 # Data storage
│   ├── sample_tickets.json
│   ├── proposed_skills/  # V1: Runtime-generated skill proposals
│   ├── proposed_updates/ # V2: Runtime-generated AGENTS.md updates
│   └── reports/          # Processing reports
└── compare_architectures.py  # Run both and compare results
```

## 🔌 API Endpoints

### V1 (Skills Architecture)

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/api/tickets/upload` | Upload tickets (JSON/CSV) |
| `POST` | `/api/tickets/process/{run_id}` | Process uploaded tickets |
| `GET` | `/api/skills` | List all available skills |
| `GET` | `/api/skills/proposed` | List proposed skills pending approval |
| `POST` | `/api/skills/approve/{id}` | Approve a proposed skill |

### V2 (Agents.md Architecture)

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/api/tickets/upload` | Upload tickets (JSON/CSV) |
| `POST` | `/api/tickets/process/{run_id}` | Process uploaded tickets |
| `GET` | `/api/agent/context` | View current AGENTS.md content |
| `GET` | `/api/agent/proposed-updates` | List proposed AGENTS.md updates |
| `POST` | `/api/agent/approve-update/{id}` | Apply update to AGENTS.md |
| `POST` | `/api/agent/reload` | Hot-reload AGENTS.md |

## 🧠 How Learning Works

### V1 (Skills)
1. **Process Tickets** - Agent uses loaded SKILL.md files
2. **Detect Patterns** - Failures are analyzed for patterns
3. **Propose Skills** - New SKILL.md files are generated
4. **Human Review** - Approve/reject proposed skills
5. **Deploy** - Approved skills added to `.agent/skills/`

### V2 (Agents.md)
1. **Process Tickets** - Agent uses AGENTS.md context
2. **Detect Patterns** - Failures are analyzed for patterns
3. **Propose Updates** - Edits to AGENTS.md are proposed
4. **Human Review** - Approve/reject proposed updates
5. **Deploy** - Approved updates appended to AGENTS.md

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Built with [FastAPI](https://fastapi.tiangolo.com/)
- Powered by [Google Gemini API](https://ai.google.dev/) for LLM inference

