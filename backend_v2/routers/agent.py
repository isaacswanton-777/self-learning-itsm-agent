"""
Agent Router (V2 - Agents.md Architecture)

API endpoints for agent context and update management.
Replaces the skills router with agents.md-based approach.
"""

from typing import List
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from backend_v2.services.agent_orchestrator import agent_orchestrator
from backend_v2.services.learning_engine import learning_engine_v2

router = APIRouter(prefix="/api/agent", tags=["agent"])


class AgentContextResponse(BaseModel):
    summary: str
    sections_count: int
    last_modified: str | None


class ProposedUpdateResponse(BaseModel):
    id: str
    section: str
    change_type: str
    description: str
    evidence: List[str]
    proposed_content: str
    status: str


@router.get("/context")
async def get_agent_context():
    """Get the current agent context from AGENTS.md"""
    context = agent_orchestrator.load_agents_context()
    summary = agent_orchestrator.get_context_summary()
    
    return {
        "summary": summary,
        "content": context,
        "sections_count": context.count('#') if context else 0
    }


@router.get("/proposed-updates")
async def list_proposed_updates():
    """List all pending AGENTS.md update proposals"""
    pending = learning_engine_v2.get_pending_updates()
    return {
        "count": len(pending),
        "updates": [
            ProposedUpdateResponse(
                id=u.id,
                section=u.section,
                change_type=u.change_type,
                description=u.description,
                evidence=u.evidence,
                proposed_content=u.proposed_content,
                status=u.status
            ).model_dump()
            for u in pending
        ]
    }


@router.get("/proposed-updates/{update_id}")
async def get_proposed_update(update_id: str):
    """Get details of a specific proposed update"""
    if update_id not in learning_engine_v2.proposed_updates:
        raise HTTPException(status_code=404, detail="Update not found")
    
    update = learning_engine_v2.proposed_updates[update_id]
    return ProposedUpdateResponse(
        id=update.id,
        section=update.section,
        change_type=update.change_type,
        description=update.description,
        evidence=update.evidence,
        proposed_content=update.proposed_content,
        status=update.status
    )


@router.post("/approve-update/{update_id}")
async def approve_update(update_id: str):
    """Approve a proposed update and apply it to AGENTS.md"""
    if not learning_engine_v2.approve_update(update_id):
        raise HTTPException(status_code=404, detail="Update not found or failed to apply")
    
    return {"message": f"Update {update_id} approved and applied to AGENTS.md"}


@router.delete("/reject-update/{update_id}")
async def reject_update(update_id: str):
    """Reject a proposed update"""
    if not learning_engine_v2.reject_update(update_id):
        raise HTTPException(status_code=404, detail="Update not found")
    
    return {"message": f"Update {update_id} rejected and removed"}


@router.post("/reload")
async def reload_context():
    """Force reload AGENTS.md from disk"""
    agent_orchestrator.check_for_updates()
    return {"message": "Agent context reloaded", "summary": agent_orchestrator.get_context_summary()}
