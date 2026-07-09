"""Example 1: Define a TypedDict state schema and use it in a graph."""

from typing import TypedDict
from langgraph.graph import StateGraph, START, END


class AgentState(TypedDict, total=False):
    """Minimal state schema for an incident triage agent."""

    query: str
    intent: str
    priority: int
    response: str


def classify(state: AgentState) -> dict:
    """Classify the user's query into an intent and priority."""
    query = state.get("query", "")
    if "down" in query.lower() or "outage" in query.lower():
        intent = "incident"
        priority = 1
    elif "status" in query.lower():
        intent = "status"
        priority = 2
    else:
        intent = "general"
        priority = 3
    return {"intent": intent, "priority": priority}


def respond(state: AgentState) -> dict:
    """Produce a response based on the classified intent and priority."""
    return {
        "response": (
            f"[{state['intent'].upper()} | priority {state['priority']}] "
            "Ticket opened and team notified."
        )
    }


def main():
    graph = StateGraph(AgentState)
    graph.add_node("classify", classify)
    graph.add_node("respond", respond)

    graph.add_edge(START, "classify")
    graph.add_edge("classify", "respond")
    graph.add_edge("respond", END)

    app = graph.compile()

    result = app.invoke({"query": "The web server is down"})
    print("Result:", result)


if __name__ == "__main__":
    main()
