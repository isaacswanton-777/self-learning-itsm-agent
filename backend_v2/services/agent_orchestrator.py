"""
Agent Orchestrator Service

Implements the agents.md architecture pattern:
1. Load AGENTS.md file from repository root
2. Inject full context into LLM system prompt
3. Process tickets with unified agent context
4. No separate skill files - all instructions in AGENTS.md
"""

from pathlib import Path
from typing import Optional
from backend_v2.config import AGENTS_MD_PATH


class AgentOrchestrator:
    """Manages agent context from AGENTS.md file"""
    
    def __init__(self):
        self._agents_md_content: Optional[str] = None
        self._last_load_time: Optional[float] = None
    
    def load_agents_context(self) -> str:
        """Load the full AGENTS.md content for LLM context injection"""
        if self._agents_md_content is None:
            self._reload()
        return self._agents_md_content or ""
    
    def _reload(self):
        """Reload AGENTS.md from disk"""
        try:
            if AGENTS_MD_PATH.exists():
                self._agents_md_content = AGENTS_MD_PATH.read_text(encoding='utf-8')
                self._last_load_time = AGENTS_MD_PATH.stat().st_mtime
            else:
                print(f"Warning: AGENTS.md not found at {AGENTS_MD_PATH}")
                self._agents_md_content = ""
        except Exception as e:
            print(f"Error loading AGENTS.md: {e}")
            self._agents_md_content = ""
    
    def check_for_updates(self) -> bool:
        """Check if AGENTS.md has been modified and reload if necessary"""
        try:
            if AGENTS_MD_PATH.exists():
                current_mtime = AGENTS_MD_PATH.stat().st_mtime
                if self._last_load_time is None or current_mtime > self._last_load_time:
                    self._reload()
                    return True
            return False
        except Exception:
            return False
    
    def get_system_prompt(self) -> str:
        """Build the complete system prompt from AGENTS.md"""
        agents_context = self.load_agents_context()
        
        return f"""You are an ITSM (IT Service Management) agent.
Your behavior and capabilities are defined in the following AGENTS.md file:

{agents_context}

---

When processing tickets, follow the guidelines above exactly.
Respond ONLY with valid JSON as specified in the Output Format section.
"""
    
    def get_context_summary(self) -> str:
        """Get a brief summary of the loaded agent context"""
        if self._agents_md_content:
            lines = self._agents_md_content.split('\n')
            # Extract headings as summary
            headings = [line for line in lines if line.startswith('#')]
            return f"Loaded AGENTS.md with {len(headings)} sections"
        return "No agent context loaded"


# Singleton instance
agent_orchestrator = AgentOrchestrator()
