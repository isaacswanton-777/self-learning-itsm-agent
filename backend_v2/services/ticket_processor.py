"""
Ticket Processor Service (V2 - Agents.md Architecture)

Orchestrates ticket processing using the agents.md pattern:
1. Load unified agent context from AGENTS.md
2. Process tickets with full context injection
3. No separate skill loading - single source of truth
"""

from typing import List, Optional, Dict, Any
from backend.models import Ticket, TicketPrediction, ProcessingResult
from backend_v2.services.agent_orchestrator import agent_orchestrator
from backend_v2.services.gemini_client import gemini_client


class TicketProcessorV2:
    """Processes tickets using agents.md architecture"""
    
    def __init__(self):
        self.orchestrator = agent_orchestrator
    
    async def process_ticket(self, ticket: Ticket) -> ProcessingResult:
        """Process a single ticket through the unified agent"""
        
        # Check for AGENTS.md updates (hot reload)
        self.orchestrator.check_for_updates()
        
        # Get the unified system prompt from AGENTS.md
        system_prompt = self.orchestrator.get_system_prompt()
        
        # Build ticket prompt
        prompt = self._build_ticket_prompt(ticket)
        
        # Get prediction from LLM
        prediction_data = await gemini_client.generate_json(
            prompt=prompt,
            system_prompt=system_prompt
        )
        
        # Helper to safely extract string values
        def safe_string(value, default="Unknown"):
            if value is None:
                return default
            if isinstance(value, str):
                return value
            if isinstance(value, dict):
                for key in ['value', 'text', 'name', 'suggested_resolution', 'primary_team', 'category']:
                    if key in value:
                        return str(value[key])
                return str(value)
            return str(value)
        
        def safe_float(value, default=0.5):
            if value is None:
                return default
            if isinstance(value, (int, float)):
                return float(value)
            if isinstance(value, dict):
                for key in ['value', 'score', 'confidence']:
                    if key in value:
                        try:
                            return float(value[key])
                        except:
                            pass
                return default
            try:
                return float(value)
            except:
                return default
        
        prediction = TicketPrediction(
            ticket_id=ticket.id,
            predicted_category=safe_string(prediction_data.get("category"), "Unknown"),
            predicted_routing=safe_string(prediction_data.get("routing", prediction_data.get("primary_team")), "General Support"),
            predicted_resolution=safe_string(prediction_data.get("resolution", prediction_data.get("suggested_resolution")), "Further investigation required"),
            confidence_scores={
                "category": safe_float(prediction_data.get("category_confidence", prediction_data.get("confidence"))),
                "routing": safe_float(prediction_data.get("routing_confidence")),
                "resolution": safe_float(prediction_data.get("resolution_confidence"))
            }
        )
        
        # Compare with actual values if available
        result = ProcessingResult(
            ticket=ticket,
            prediction=prediction
        )
        
        if ticket.actual_category:
            result.category_correct = self._compare_values(
                prediction.predicted_category,
                ticket.actual_category
            )
        
        if ticket.actual_routing:
            result.routing_correct = self._compare_values(
                prediction.predicted_routing,
                ticket.actual_routing
            )
        
        if ticket.actual_resolution:
            result.resolution_correct = self._compare_resolution(
                prediction.predicted_resolution,
                ticket.actual_resolution
            )
        
        return result
    
    async def process_batch(self, tickets: List[Ticket]) -> List[ProcessingResult]:
        """Process a batch of tickets"""
        results = []
        for ticket in tickets:
            result = await self.process_ticket(ticket)
            results.append(result)
        return results
    
    def _build_ticket_prompt(self, ticket: Ticket) -> str:
        """Build the prompt for a specific ticket"""
        return f"""Analyze the following ITSM ticket and provide category, routing, and resolution:

**Ticket ID**: {ticket.id}
**Title**: {ticket.title}
**Description**: {ticket.description}
**Created**: {ticket.created_at or 'Not specified'}

Provide your analysis as JSON following the Output Format in AGENTS.md."""
    
    def _compare_values(self, predicted: str, actual: str) -> bool:
        """Compare predicted and actual values (fuzzy match)"""
        pred_lower = predicted.lower().strip()
        actual_lower = actual.lower().strip()
        
        if pred_lower == actual_lower:
            return True
        
        if pred_lower in actual_lower or actual_lower in pred_lower:
            return True
        
        return False
    
    def _compare_resolution(self, predicted: str, actual: str) -> bool:
        """Compare resolution using keyword overlap"""
        if not predicted or not actual:
            return False
        
        pred_lower = predicted.lower().strip()
        actual_lower = actual.lower().strip()
        
        if pred_lower == actual_lower:
            return True
        
        if pred_lower in actual_lower or actual_lower in pred_lower:
            return True
        
        # Extract keywords
        stop_words = {
            'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for',
            'of', 'with', 'by', 'from', 'as', 'is', 'was', 'are', 'were', 'been',
            'be', 'have', 'has', 'had', 'do', 'does', 'did', 'will', 'would',
            'could', 'should', 'may', 'might', 'must', 'shall', 'can', 'need',
            'it', 'its', 'this', 'that', 'these', 'those', 'i', 'you', 'he',
            'she', 'we', 'they', 'them', 'their', 'please', 'try', 'check'
        }
        
        def get_keywords(text):
            words = set()
            for word in text.split():
                word = ''.join(c for c in word if c.isalnum())
                if word and word not in stop_words and len(word) > 2:
                    words.add(word)
            return words
        
        pred_keywords = get_keywords(pred_lower)
        actual_keywords = get_keywords(actual_lower)
        
        if not pred_keywords or not actual_keywords:
            return False
        
        intersection = pred_keywords & actual_keywords
        union = pred_keywords | actual_keywords
        
        jaccard = len(intersection) / len(union) if union else 0
        
        return jaccard >= 0.4 or len(intersection) >= 2


# Singleton instance
ticket_processor_v2 = TicketProcessorV2()
