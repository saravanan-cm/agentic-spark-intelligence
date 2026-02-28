from typing import TypedDict, Dict, Any
from langgraph.graph import StateGraph, END

from app.agents.anomaly_agent import generate_anomaly_analysis
from app.agents.cost_estimation_agent import generate_cost_estimation
from app.agents.data_quality_agent import generate_data_quality_rules
from app.agents.optimization_agent import generate_optimization_recommendations


class GraphState(TypedDict):
    profile: Dict[str, Any]
    quality: Dict[str, Any]
    anomaly: Dict[str, Any]
    optimization: Dict[str, Any]
    cost: Dict[str, Any]
    final_report: Dict[str, Any]
    skip_optimization: bool


def quality_node(state: GraphState):
    profile = state["profile"]
    result = generate_data_quality_rules(profile)
    return {"quality": result}


def anomaly_node(state: GraphState):
    profile = state["profile"]
    result = generate_anomaly_analysis(profile)
    return {"anomaly": result}


def optimization_node(state: GraphState):
    profile = state["profile"]
    result = generate_optimization_recommendations(profile)
    return {"optimization": result}


def cost_node(state: GraphState):
    profile = state["profile"]
    optimization = state.get("optimization", {})
    result = generate_cost_estimation(profile, optimization)
    return {"cost": result}


def final_node(state: GraphState):
    return {
        "final_report": {
            "data_quality": state.get("quality"),
            "anomaly_analysis": state.get("anomaly"),
            "optimization": state.get("optimization"),
            "cost_estimation": state.get("cost"),
        }
    }


def build_graph():

    workflow = StateGraph(GraphState)

    workflow.add_node("quality", quality_node)
    workflow.add_node("anomaly", anomaly_node)
    workflow.add_node("router", router_node)
    workflow.add_node("optimization", optimization_node)
    workflow.add_node("final", final_node)
    workflow.add_node("cost", cost_node)

    workflow.set_entry_point("quality")

    # Linear flow until routing decision
    workflow.add_edge("quality", "anomaly")
    workflow.add_edge("anomaly", "router")

    # Conditional routing
    workflow.add_conditional_edges(
        "router",
        lambda state: "optimization" if not state.get("skip_optimization") else "final",
        {
            "optimization": "optimization",
            "final": "final",
        },
    )

    workflow.add_edge("optimization", "cost")
    workflow.add_edge("cost", "final")
    workflow.add_edge("final", END)

    return workflow.compile()


def router_node(state: GraphState):
    profile = state["profile"]
    row_count = profile["row_count"]

    if row_count < 10000:
        return {"skip_optimization": True}
    else:
        return {"skip_optimization": False}
