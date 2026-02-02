#!/usr/bin/env python3
"""
Architecture Comparison Script with Learning Loop

Runs the same test tickets through both backend architectures (V1: Skills, V2: Agents.md)
and includes a third phase where V1 learns from its failures.

Test phases:
1. V1 (Skills) - Initial run
2. V2 (Agents.md) - Initial run
3. V1+ (Skills + Learned) - After accepting proposed skills from failures
"""

import asyncio
import json
import time
import shutil
from pathlib import Path
from dataclasses import dataclass
from typing import List, Dict, Any, Optional

# Add the project root to the path
import sys
sys.path.insert(0, str(Path(__file__).parent))

from backend.models import Ticket, ProcessingResult


@dataclass
class ArchitectureResult:
    """Results from processing with one architecture"""
    architecture: str
    predictions: List[Dict[str, Any]]
    total_time_ms: float
    accuracy: Dict[str, float]
    avg_confidence: Dict[str, float]
    raw_results: Optional[List[ProcessingResult]] = None


async def run_v1_processing(tickets: List[Ticket], delay_seconds: float = 1.0, label: str = "Skills (V1)") -> ArchitectureResult:
    """Process tickets using V1 (Skills architecture)"""
    from backend.services.ticket_processor import ticket_processor
    
    start_time = time.time()
    results = []
    
    for i, ticket in enumerate(tickets):
        result = await ticket_processor.process_ticket(ticket)
        results.append(result)
        # Add delay between requests to avoid rate limiting (except after last ticket)
        if delay_seconds > 0 and i < len(tickets) - 1:
            await asyncio.sleep(delay_seconds)
    
    end_time = time.time()
    total_time_ms = (end_time - start_time) * 1000
    
    # Calculate accuracy
    category_correct = sum(1 for r in results if r.category_correct is True)
    routing_correct = sum(1 for r in results if r.routing_correct is True)
    resolution_correct = sum(1 for r in results if r.resolution_correct is True)
    
    total = len(results)
    accuracy = {
        "category": round(category_correct / total * 100, 1) if total else 0,
        "routing": round(routing_correct / total * 100, 1) if total else 0,
        "resolution": round(resolution_correct / total * 100, 1) if total else 0
    }
    
    # Calculate average confidence
    avg_confidence = {
        "category": round(sum(r.prediction.confidence_scores.get("category", 0) for r in results) / total, 2) if total else 0,
        "routing": round(sum(r.prediction.confidence_scores.get("routing", 0) for r in results) / total, 2) if total else 0,
        "resolution": round(sum(r.prediction.confidence_scores.get("resolution", 0) for r in results) / total, 2) if total else 0
    }
    
    predictions = [
        {
            "ticket_id": r.ticket.id,
            "predicted_category": r.prediction.predicted_category,
            "predicted_routing": r.prediction.predicted_routing,
            "predicted_resolution": r.prediction.predicted_resolution[:100] + "..." if len(r.prediction.predicted_resolution) > 100 else r.prediction.predicted_resolution,
            "category_correct": r.category_correct,
            "routing_correct": r.routing_correct,
            "resolution_correct": r.resolution_correct
        }
        for r in results
    ]
    
    return ArchitectureResult(
        architecture=label,
        predictions=predictions,
        total_time_ms=total_time_ms,
        accuracy=accuracy,
        avg_confidence=avg_confidence,
        raw_results=results
    )


async def run_v2_processing(tickets: List[Ticket], delay_seconds: float = 1.0) -> ArchitectureResult:
    """Process tickets using V2 (Agents.md architecture)"""
    from backend_v2.services.ticket_processor import ticket_processor_v2
    
    start_time = time.time()
    results = []
    
    for i, ticket in enumerate(tickets):
        result = await ticket_processor_v2.process_ticket(ticket)
        results.append(result)
        # Add delay between requests to avoid rate limiting (except after last ticket)
        if delay_seconds > 0 and i < len(tickets) - 1:
            await asyncio.sleep(delay_seconds)
    
    end_time = time.time()
    total_time_ms = (end_time - start_time) * 1000
    
    # Calculate accuracy
    category_correct = sum(1 for r in results if r.category_correct is True)
    routing_correct = sum(1 for r in results if r.routing_correct is True)
    resolution_correct = sum(1 for r in results if r.resolution_correct is True)
    
    total = len(results)
    accuracy = {
        "category": round(category_correct / total * 100, 1) if total else 0,
        "routing": round(routing_correct / total * 100, 1) if total else 0,
        "resolution": round(resolution_correct / total * 100, 1) if total else 0
    }
    
    # Calculate average confidence
    avg_confidence = {
        "category": round(sum(r.prediction.confidence_scores.get("category", 0) for r in results) / total, 2) if total else 0,
        "routing": round(sum(r.prediction.confidence_scores.get("routing", 0) for r in results) / total, 2) if total else 0,
        "resolution": round(sum(r.prediction.confidence_scores.get("resolution", 0) for r in results) / total, 2) if total else 0
    }
    
    predictions = [
        {
            "ticket_id": r.ticket.id,
            "predicted_category": r.prediction.predicted_category,
            "predicted_routing": r.prediction.predicted_routing,
            "predicted_resolution": r.prediction.predicted_resolution[:100] + "..." if len(r.prediction.predicted_resolution) > 100 else r.prediction.predicted_resolution,
            "category_correct": r.category_correct,
            "routing_correct": r.routing_correct,
            "resolution_correct": r.resolution_correct
        }
        for r in results
    ]
    
    return ArchitectureResult(
        architecture="Agents.md (V2)",
        predictions=predictions,
        total_time_ms=total_time_ms,
        accuracy=accuracy,
        avg_confidence=avg_confidence,
        raw_results=results
    )


async def analyze_and_accept_skills(results: List[ProcessingResult]) -> int:
    """Analyze failures, propose skills, and accept all proposed skills. Returns count of accepted skills."""
    from backend.services.learning_engine import learning_engine
    from backend.services.skill_loader import skill_loader
    
    print("\n  📚 Analyzing failures and proposing new skills...")
    
    # Analyze failures and get proposed skills
    proposed_skills = await learning_engine.analyze_failures(results)
    
    if not proposed_skills:
        print("  ⚠️  No skills proposed (not enough failures or patterns)")
        return 0
    
    print(f"  📝 Proposed {len(proposed_skills)} new skill(s):")
    
    accepted_count = 0
    for skill in proposed_skills:
        print(f"     - {skill.name}: {skill.description[:60]}...")
        
        # Accept the skill
        success = learning_engine.approve_skill(skill.id)
        if success:
            accepted_count += 1
            print(f"       ✅ Accepted and deployed")
        else:
            print(f"       ❌ Failed to accept")
    
    # Reload skills to pick up the new ones
    if accepted_count > 0:
        skill_loader.discover_skills()
        print(f"\n  🔄 Reloaded skill library ({len(skill_loader._skill_cache)} skills now available)")
    
    return accepted_count


def generate_report(
    v1_result: ArchitectureResult, 
    v2_result: ArchitectureResult, 
    v1_learned_result: Optional[ArchitectureResult],
    tickets: List[Ticket],
    skills_accepted: int
) -> str:
    """Generate a comprehensive 3-way comparison report"""
    
    # Build the summary table based on whether we have learning results
    if v1_learned_result:
        improvement_cat = v1_learned_result.accuracy['category'] - v1_result.accuracy['category']
        improvement_rout = v1_learned_result.accuracy['routing'] - v1_result.accuracy['routing']
        improvement_res = v1_learned_result.accuracy['resolution'] - v1_result.accuracy['resolution']
        
        summary_table = f"""| Metric | V1 (Skills) | V2 (Agents.md) | V1+ (Learned) | V1→V1+ Improvement |
|--------|-------------|----------------|---------------|-------------------|
| **Processing Time** | {v1_result.total_time_ms:.0f}ms | {v2_result.total_time_ms:.0f}ms | {v1_learned_result.total_time_ms:.0f}ms | - |
| **Category Accuracy** | {v1_result.accuracy['category']}% | {v2_result.accuracy['category']}% | {v1_learned_result.accuracy['category']}% | {improvement_cat:+.1f}% |
| **Routing Accuracy** | {v1_result.accuracy['routing']}% | {v2_result.accuracy['routing']}% | {v1_learned_result.accuracy['routing']}% | {improvement_rout:+.1f}% |
| **Resolution Accuracy** | {v1_result.accuracy['resolution']}% | {v2_result.accuracy['resolution']}% | {v1_learned_result.accuracy['resolution']}% | {improvement_res:+.1f}% |"""
        
        confidence_table = f"""| Metric | V1 (Skills) | V2 (Agents.md) | V1+ (Learned) |
|--------|-------------|----------------|---------------|
| Category | {v1_result.avg_confidence['category']} | {v2_result.avg_confidence['category']} | {v1_learned_result.avg_confidence['category']} |
| Routing | {v1_result.avg_confidence['routing']} | {v2_result.avg_confidence['routing']} | {v1_learned_result.avg_confidence['routing']} |
| Resolution | {v1_result.avg_confidence['resolution']} | {v2_result.avg_confidence['resolution']} | {v1_learned_result.avg_confidence['resolution']} |"""
    else:
        summary_table = f"""| Metric | V1 (Skills) | V2 (Agents.md) | Difference |
|--------|-------------|----------------|------------|
| **Processing Time** | {v1_result.total_time_ms:.0f}ms | {v2_result.total_time_ms:.0f}ms | {v2_result.total_time_ms - v1_result.total_time_ms:+.0f}ms |
| **Category Accuracy** | {v1_result.accuracy['category']}% | {v2_result.accuracy['category']}% | {v2_result.accuracy['category'] - v1_result.accuracy['category']:+.1f}% |
| **Routing Accuracy** | {v1_result.accuracy['routing']}% | {v2_result.accuracy['routing']}% | {v2_result.accuracy['routing'] - v1_result.accuracy['routing']:+.1f}% |
| **Resolution Accuracy** | {v1_result.accuracy['resolution']}% | {v2_result.accuracy['resolution']}% | {v2_result.accuracy['resolution'] - v1_result.accuracy['resolution']:+.1f}% |"""
        
        confidence_table = f"""| Metric | V1 (Skills) | V2 (Agents.md) |
|--------|-------------|----------------|
| Category | {v1_result.avg_confidence['category']} | {v2_result.avg_confidence['category']} |
| Routing | {v1_result.avg_confidence['routing']} | {v2_result.avg_confidence['routing']} |
| Resolution | {v1_result.avg_confidence['resolution']} | {v2_result.avg_confidence['resolution']} |"""
    
    report = f"""# Architecture Comparison Report (with Learning Loop)

Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}
Tickets Processed: {len(tickets)}
Skills Accepted During Learning: {skills_accepted}

---

## Summary

{summary_table}

### Average Confidence Scores

{confidence_table}

---

## Test Methodology

This comparison tests three scenarios:

1. **V1 (Skills)**: Initial run with the existing modular skill files
2. **V2 (Agents.md)**: Run with unified AGENTS.md context
3. **V1+ (Learned)**: V1 re-run after accepting skills proposed from the initial failures

This demonstrates the **self-learning capability** of the Skills architecture.

---

## Architectural Differences

### Skills Architecture (V1 / V1+)
- **Pattern**: Multiple SKILL.md files in `.agent/skills/` directories
- **Context Loading**: Skills are loaded on-demand based on task type
- **Learning**: Proposes new SKILL.md files for failures, accepts them for V1+
- **Pros**: Modular, learns from mistakes
- **Cons**: Multiple files to maintain

### Agents.md Architecture (V2)
- **Pattern**: Single AGENTS.md file at repository root
- **Context Loading**: Full context loaded once
- **Learning**: Would propose edits to AGENTS.md (not tested here)
- **Pros**: Single source of truth
- **Cons**: File can grow large

---

## Detailed Results

### V1 (Skills Architecture - Initial)

"""
    
    for pred in v1_result.predictions:
        report += f"""
#### Ticket: {pred['ticket_id']}
- **Category**: {pred['predicted_category']} {"✅" if pred['category_correct'] else "❌" if pred['category_correct'] is False else "⚪"}
- **Routing**: {pred['predicted_routing']} {"✅" if pred['routing_correct'] else "❌" if pred['routing_correct'] is False else "⚪"}
- **Resolution**: {pred['predicted_resolution']} {"✅" if pred['resolution_correct'] else "❌" if pred['resolution_correct'] is False else "⚪"}
"""
    
    report += """

### V2 (Agents.md Architecture)

"""
    
    for pred in v2_result.predictions:
        report += f"""
#### Ticket: {pred['ticket_id']}
- **Category**: {pred['predicted_category']} {"✅" if pred['category_correct'] else "❌" if pred['category_correct'] is False else "⚪"}
- **Routing**: {pred['predicted_routing']} {"✅" if pred['routing_correct'] else "❌" if pred['routing_correct'] is False else "⚪"}
- **Resolution**: {pred['predicted_resolution']} {"✅" if pred['resolution_correct'] else "❌" if pred['resolution_correct'] is False else "⚪"}
"""
    
    if v1_learned_result:
        report += """

### V1+ (Skills Architecture - After Learning)

"""
        
        for pred in v1_learned_result.predictions:
            report += f"""
#### Ticket: {pred['ticket_id']}
- **Category**: {pred['predicted_category']} {"✅" if pred['category_correct'] else "❌" if pred['category_correct'] is False else "⚪"}
- **Routing**: {pred['predicted_routing']} {"✅" if pred['routing_correct'] else "❌" if pred['routing_correct'] is False else "⚪"}
- **Resolution**: {pred['predicted_resolution']} {"✅" if pred['resolution_correct'] else "❌" if pred['resolution_correct'] is False else "⚪"}
"""
    
    report += """

---

## Conclusions

"""
    
    if v1_learned_result:
        total_improvement = (
            (v1_learned_result.accuracy['category'] - v1_result.accuracy['category']) +
            (v1_learned_result.accuracy['routing'] - v1_result.accuracy['routing']) +
            (v1_learned_result.accuracy['resolution'] - v1_result.accuracy['resolution'])
        ) / 3
        
        if total_improvement > 0:
            report += f"""
### Learning Loop Effectiveness

The V1 architecture successfully learned from its failures:
- **{skills_accepted} new skill(s)** were proposed and accepted
- **Average improvement**: {total_improvement:+.1f}% across all metrics

This demonstrates the **self-improving** nature of the Skills architecture.
"""
        else:
            report += """
### Learning Loop Results

Skills were accepted but did not improve accuracy on this test set.
This may indicate the proposed skills need refinement or more training data.
"""
    
    report += """

### Recommendations

1. **For Continuous Improvement**: Use V1 (Skills) - the learning loop allows iterative improvement
2. **For Quick Setup**: Use V2 (Agents.md) - simpler to configure initially
3. **For Production**: Run both and compare on your specific ticket patterns

"""
    
    return report


async def main():
    """Main comparison function with learning loop"""
    print("=" * 60)
    print("ITSM Agent Architecture Comparison (with Learning Loop)")
    print("=" * 60)
    
    # Load test tickets
    sample_file = Path(__file__).parent / "data" / "sample_tickets.json"
    
    if not sample_file.exists():
        print(f"Error: Sample tickets file not found at {sample_file}")
        return
    
    # Load tickets
    ticket_data = json.loads(sample_file.read_text(encoding='utf-8'))
    
    # Handle both list format and dict format (with 'tickets' key)
    if isinstance(ticket_data, dict):
        ticket_list = ticket_data.get('tickets', [])
    else:
        ticket_list = ticket_data
    
    # Process all 20 tickets
    tickets = [Ticket(**t) for t in list(ticket_list)[:20]]
    
    print(f"\nLoaded {len(tickets)} tickets for comparison\n")
    
    # Phase 1: Run V1 initial
    print("=" * 40)
    print("PHASE 1: V1 (Skills Architecture) - Initial")
    print("=" * 40)
    try:
        v1_result = await run_v1_processing(tickets, label="Skills (V1)")
        print(f"  ✅ V1 completed in {v1_result.total_time_ms:.0f}ms")
        print(f"     Category: {v1_result.accuracy['category']}% | Routing: {v1_result.accuracy['routing']}% | Resolution: {v1_result.accuracy['resolution']}%")
    except Exception as e:
        print(f"  ❌ V1 failed: {e}")
        import traceback
        traceback.print_exc()
        return
    
    # Phase 2: Run V2
    print("\n" + "=" * 40)
    print("PHASE 2: V2 (Agents.md Architecture)")
    print("=" * 40)
    try:
        v2_result = await run_v2_processing(tickets)
        print(f"  ✅ V2 completed in {v2_result.total_time_ms:.0f}ms")
        print(f"     Category: {v2_result.accuracy['category']}% | Routing: {v2_result.accuracy['routing']}% | Resolution: {v2_result.accuracy['resolution']}%")
    except Exception as e:
        print(f"  ❌ V2 failed: {e}")
        import traceback
        traceback.print_exc()
        return
    
    # Phase 3: Learning loop - analyze V1 failures, accept skills, re-run
    print("\n" + "=" * 40)
    print("PHASE 3: Learning Loop")
    print("=" * 40)
    
    skills_accepted = 0
    v1_learned_result = None
    
    try:
        # Analyze failures and accept proposed skills
        skills_accepted = await analyze_and_accept_skills(v1_result.raw_results)
        
        if skills_accepted > 0:
            print(f"\n  🔄 Re-running V1 with {skills_accepted} new skill(s)...")
            
            # Re-run V1 with the new skills
            v1_learned_result = await run_v1_processing(tickets, label="Skills (V1+)")
            print(f"  ✅ V1+ completed in {v1_learned_result.total_time_ms:.0f}ms")
            print(f"     Category: {v1_learned_result.accuracy['category']}% | Routing: {v1_learned_result.accuracy['routing']}% | Resolution: {v1_learned_result.accuracy['resolution']}%")
            
            # Show improvement
            cat_imp = v1_learned_result.accuracy['category'] - v1_result.accuracy['category']
            rout_imp = v1_learned_result.accuracy['routing'] - v1_result.accuracy['routing']
            res_imp = v1_learned_result.accuracy['resolution'] - v1_result.accuracy['resolution']
            print(f"\n  📈 Improvement from learning:")
            print(f"     Category: {cat_imp:+.1f}% | Routing: {rout_imp:+.1f}% | Resolution: {res_imp:+.1f}%")
        else:
            print("  ⏭️  Skipping re-run (no skills to add)")
            
    except Exception as e:
        print(f"  ⚠️  Learning loop error: {e}")
        import traceback
        traceback.print_exc()
    
    # Generate report
    report = generate_report(v1_result, v2_result, v1_learned_result, tickets, skills_accepted)
    
    # Save report
    report_path = Path(__file__).parent / "data" / "reports" / "architecture_comparison.md"
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text(report, encoding='utf-8')
    
    print(f"\n📊 Report saved to: {report_path}")
    print("\n" + "=" * 60)
    print("QUICK SUMMARY")
    print("=" * 60)
    print(f"V1 (Skills):    Category {v1_result.accuracy['category']}% | Routing {v1_result.accuracy['routing']}% | Resolution {v1_result.accuracy['resolution']}%")
    print(f"V2 (Agents.md): Category {v2_result.accuracy['category']}% | Routing {v2_result.accuracy['routing']}% | Resolution {v2_result.accuracy['resolution']}%")
    if v1_learned_result:
        print(f"V1+ (Learned):  Category {v1_learned_result.accuracy['category']}% | Routing {v1_learned_result.accuracy['routing']}% | Resolution {v1_learned_result.accuracy['resolution']}%")


if __name__ == "__main__":
    asyncio.run(main())
