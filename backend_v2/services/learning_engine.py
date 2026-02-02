"""
Learning Engine Service (V2 - Agents.md Architecture)

Implements the learning loop:
1. Analyze cases where agent was incorrect
2. Identify patterns in failures
3. Propose updates to AGENTS.md (not separate skill files)
4. Queue proposals for human review
"""

import json
import uuid
from datetime import datetime
from pathlib import Path
from typing import List, Dict, Any
from backend_v2.config import PROPOSED_UPDATES_DIR, AGENTS_MD_PATH
from backend.models import ProcessingResult
from backend_v2.services.gemini_client import gemini_client
from pydantic import BaseModel


class ProposedUpdate(BaseModel):
    """A proposed update to AGENTS.md"""
    id: str
    section: str  # categorization, routing, resolution
    change_type: str  # add_rule, modify_rule, add_example
    description: str
    evidence: List[str]  # ticket IDs
    proposed_content: str
    status: str = "pending"
    created_at: datetime = datetime.utcnow()


class LearningEngineV2:
    """Proposes updates to AGENTS.md from processing failures"""
    
    def __init__(self):
        self.proposed_updates: Dict[str, ProposedUpdate] = {}
        self._load_existing_proposals()
    
    def _load_existing_proposals(self):
        """Load existing proposed updates from disk"""
        PROPOSED_UPDATES_DIR.mkdir(parents=True, exist_ok=True)
        for update_file in PROPOSED_UPDATES_DIR.glob("pending_*.json"):
            try:
                data = json.loads(update_file.read_text(encoding='utf-8'))
                update = ProposedUpdate(**data)
                self.proposed_updates[update.id] = update
            except Exception as e:
                print(f"Error loading proposed update {update_file}: {e}")
    
    async def analyze_failures(self, results: List[ProcessingResult]) -> List[ProposedUpdate]:
        """Analyze failed predictions and propose AGENTS.md updates"""
        
        # Collect failures by type
        category_failures = []
        routing_failures = []
        resolution_failures = []
        
        for result in results:
            if result.category_correct is False:
                category_failures.append(result)
            if result.routing_correct is False:
                routing_failures.append(result)
            if result.resolution_correct is False:
                resolution_failures.append(result)
        
        print(f"[Learning Engine V2] Analyzing {len(results)} results:")
        print(f"  - Category failures: {len(category_failures)} tickets")
        print(f"  - Routing failures: {len(routing_failures)} tickets")
        print(f"  - Resolution failures: {len(resolution_failures)} tickets")
        
        proposed = []
        
        # Require at least 2 failures to propose an update
        if len(category_failures) >= 2:
            update = await self._propose_update(category_failures, "categorization")
            if update:
                proposed.append(update)
        
        if len(routing_failures) >= 2:
            update = await self._propose_update(routing_failures, "routing")
            if update:
                proposed.append(update)
        
        if len(resolution_failures) >= 2:
            update = await self._propose_update(resolution_failures, "resolution")
            if update:
                proposed.append(update)
        
        print(f"[Learning Engine V2] Total proposed updates: {len(proposed)}")
        return proposed
    
    async def _propose_update(
        self,
        failures: List[ProcessingResult],
        section: str
    ) -> ProposedUpdate | None:
        """Propose an update to AGENTS.md"""
        
        examples = self._format_failure_examples(failures, section)
        
        prompt = f"""Analyze these ITSM ticket {section} mistakes and propose an update to AGENTS.md:

{examples}

Based on these failures, provide a proposed update in JSON format:
{{
    "change_type": "add_rule|modify_rule|add_example",
    "description": "What should change in AGENTS.md",
    "proposed_content": "The exact markdown content to add or modify"
}}"""
        
        system_prompt = """You are an expert at improving ITSM agent instructions.
Analyze the failures and propose specific, actionable updates to the AGENTS.md file.
Respond with ONLY valid JSON."""
        
        response = await gemini_client.generate_json(
            prompt=prompt,
            system_prompt=system_prompt
        )
        
        update_id = f"update-{section}-{uuid.uuid4().hex[:8]}"
        ticket_ids = [r.ticket.id for r in failures]
        
        if "error" in response:
            print(f"[Learning Engine V2] Failed to generate update proposal")
            return None
        
        update = ProposedUpdate(
            id=update_id,
            section=section,
            change_type=response.get('change_type', 'add_rule'),
            description=response.get('description', f'Learned {section} improvement'),
            evidence=ticket_ids,
            proposed_content=response.get('proposed_content', ''),
        )
        
        self._save_proposal(update)
        self.proposed_updates[update.id] = update
        
        return update
    
    def _format_failure_examples(
        self,
        failures: List[ProcessingResult],
        section: str
    ) -> str:
        """Format failure examples for the prompt"""
        examples = []
        for i, result in enumerate(failures[:5], 1):
            ticket = result.ticket
            prediction = result.prediction
            
            if section == "categorization":
                predicted = prediction.predicted_category
                actual = ticket.actual_category
            elif section == "routing":
                predicted = prediction.predicted_routing
                actual = ticket.actual_routing
            else:
                predicted = prediction.predicted_resolution
                actual = ticket.actual_resolution
            
            examples.append(f"""
**Ticket {ticket.id}**: {ticket.title}
- Description: {ticket.description[:200]}...
- Predicted: {predicted}
- Correct answer: {actual}
""")
        
        return "\n".join(examples)
    
    def _save_proposal(self, update: ProposedUpdate):
        """Save a proposed update to disk"""
        file_path = PROPOSED_UPDATES_DIR / f"pending_{update.id}.json"
        file_path.write_text(
            json.dumps(update.model_dump(), indent=2, default=str),
            encoding='utf-8'
        )
    
    def get_pending_updates(self) -> List[ProposedUpdate]:
        """Get all pending update proposals"""
        return [u for u in self.proposed_updates.values() if u.status == "pending"]
    
    def approve_update(self, update_id: str) -> bool:
        """Approve a proposed update and apply it to AGENTS.md"""
        if update_id not in self.proposed_updates:
            return False
        
        update = self.proposed_updates[update_id]
        update.status = "approved"
        
        # Append the update to AGENTS.md
        try:
            current_content = AGENTS_MD_PATH.read_text(encoding='utf-8')
            
            # Add the learned content as a new section
            new_section = f"""

## Learned {update.section.title()} Pattern (Auto-generated)

{update.proposed_content}

*Source tickets: {', '.join(update.evidence)}*
"""
            updated_content = current_content + new_section
            AGENTS_MD_PATH.write_text(updated_content, encoding='utf-8')
            
            # Remove the pending file
            pending_path = PROPOSED_UPDATES_DIR / f"pending_{update_id}.json"
            if pending_path.exists():
                pending_path.unlink()
            
            return True
        except Exception as e:
            print(f"Error applying update: {e}")
            return False
    
    def reject_update(self, update_id: str) -> bool:
        """Reject a proposed update"""
        if update_id not in self.proposed_updates:
            return False
        
        update = self.proposed_updates[update_id]
        update.status = "rejected"
        
        pending_path = PROPOSED_UPDATES_DIR / f"pending_{update_id}.json"
        if pending_path.exists():
            pending_path.unlink()
        
        del self.proposed_updates[update_id]
        return True


# Singleton instance
learning_engine_v2 = LearningEngineV2()
