from typing import TypedDict, List, Dict, Any, Annotated
import operator
from langgraph.graph import StateGraph, END

def merge_dicts(a: Dict[str, Any], b: Dict[str, Any]) -> Dict[str, Any]:
    return {**a, **b}

class AgentState(TypedDict):
    modules: Annotated[Dict[str, Any], merge_dicts]
    scores: Annotated[Dict[str, float], merge_dicts]
    history: Annotated[List[str], operator.add]
    iteration: int
    quality_threshold: float

def orchestrator_node(state: AgentState):
    print(f"--- Iteration {state['iteration']} Starting ---")
    return {
        "history": [f"Iteration {state['iteration']}: Planning phase"]
    }

def frontend_node(state: AgentState):
    print("--- Building Frontend ---")
    return {
        "modules": {"frontend": "Flutter UI Built"}
    }

def backend_node(state: AgentState):
    print("--- Building Backend ---")
    return {
        "modules": {"backend": "FastAPI Backend Built"}
    }

def ai_node(state: AgentState):
    print("--- Building AI Engine ---")
    return {
        "modules": {"ai": "AI reasoning system Built"}
    }

def qa_node(state: AgentState):
    print("--- Evaluating Quality ---")
    # Mock scoring logic
    new_scores = {
        "ui": 9.6 if state['iteration'] > 1 else 8.5,
        "backend": 9.2,
        "ai": 9.1
    }
    return {
        "scores": new_scores
    }

def decide_next_step(state: AgentState):
    avg_score = sum(state['scores'].values()) / len(state['scores'])
    print(f"--- Average Quality Score: {avg_score} ---")
    
    if avg_score >= state['quality_threshold']:
        return "deploy"
    else:
        return "regenerate"

# Define the Graph
workflow = StateGraph(AgentState)

# Add Nodes
workflow.add_node("orchestrator", orchestrator_node)
workflow.add_node("frontend", frontend_node)
workflow.add_node("backend", backend_node)
workflow.add_node("ai", ai_node)
workflow.add_node("qa", qa_node)

# Add Edges
workflow.set_entry_point("orchestrator")
workflow.add_edge("orchestrator", "frontend")
workflow.add_edge("orchestrator", "backend")
workflow.add_edge("orchestrator", "ai")
workflow.add_edge("frontend", "qa")
workflow.add_edge("backend", "qa")
workflow.add_edge("ai", "qa")

workflow.add_conditional_edges(
    "qa",
    decide_next_step,
    {
        "deploy": END,
        "regenerate": "orchestrator"
    }
)

# Compile
app = workflow.compile()
