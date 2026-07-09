"""Example 3: Conditional routing based on state."""

from typing import TypedDict, Literal
from langgraph.graph import StateGraph, START, END


class AgentState(TypedDict, total=False):
    """State carrying the classified user intent."""

    query: str
    intent: str
    confidence: float
    output: str


def classify(state: AgentState) -> dict:
    """Classify query and assign confidence."""
    query = state.get("query", "")
    lowered = query.lower()
    if "reboot" in lowered or "restart" in lowered:
        intent = "action"
        confidence = 0.9
    elif "status" in lowered or "health" in lowered:
        intent = "query"
        confidence = 0.8
    else:
        intent = "unknown"
        confidence = 0.3
    return {"intent": intent, "confidence": confidence}


def handle_action(state: AgentState) -> dict:
    return {"output": "Action requested. Routing to authorized executor."}


def handle_query(state: AgentState) -> dict:
    return {"output": "Status queried. All services reported green."}


def handle_unclear(state: AgentState) -> dict:
    return {"output": "Could not determine intent. Please rephrase."}


def route(state: AgentState) -> Literal["handle_action", "handle_query", "handle_unclear"]:
    """Choose next node from classifed intent and confidence."""
    if state["confidence"] < 0.5:
        return "handle_unclear"
    if state["intent"] == "action":
        return "handle_action"
    return "handle_query"


def main():
    graph = StateGraph(AgentState)
    graph.add_node("classify", classify)
    graph.add_node("handle_action", handle_action)
    graph.add_node("handle_query", handle_query)
    graph.add_node("handle_unclear", handle_unclear)

    graph.add_edge(START, "classify")
    graph.add_conditional_edges("classify", route)
    graph.add_edge("handle_action", END)
    graph.add_edge("handle_query", END)
    graph.add_edge("handle_unclear", END)

    app = graph.compile()

    for query in [
        "Please reboot the web server",
        "What is the health of the database?",
        "Something seems off, can you check?",
    ]:
        result = app.invoke({"query": query})
        print(f"Query: {query!r}")
        print("Result:", result["output"], "\n")


if __name__ == "__main__":
    main()
