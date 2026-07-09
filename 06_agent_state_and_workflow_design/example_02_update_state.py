"""Example 2: Distinct nodes read and write different fields of the state."""

from typing import TypedDict
from langgraph.graph import StateGraph, START, END


class AgentState(TypedDict, total=False):
    """State for a multi-step diagnostic agent."""

    host: str
    symptom: str
    diagnosis: str
    action: str


def parse(state: AgentState) -> dict:
    """Extract the target host from the symptom description."""
    symptom = state.get("symptom", "")
    host = "unknown"
    if "web-" in symptom:
        host = symptom.split("web-")[1].split()[0]
    return {"host": host}


def diagnose(state: AgentState) -> dict:
    """Diagnose based on host and symptom."""
    symptom = state.get("symptom", "")
    if "slow" in symptom.lower():
        return {"diagnosis": f"{state['host']} is overloaded"}
    if "500" in symptom:
        return {"diagnosis": f"{state['host']} application error"}
    return {"diagnosis": f"{state['host']} needs inspection"}


def plan_action(state: AgentState) -> dict:
    """Recommend an action from the diagnosis."""
    diag = state.get("diagnosis", "")
    if "overloaded" in diag:
        action = "Scale up CPU"
    elif "error" in diag:
        action = "Restart app service"
    else:
        action = "Escalate to on-call"
    return {"action": action}


def main():
    graph = StateGraph(AgentState)
    graph.add_node("parse", parse)
    graph.add_node("diagnose", diagnose)
    graph.add_node("plan_action", plan_action)

    graph.add_edge(START, "parse")
    graph.add_edge("parse", "diagnose")
    graph.add_edge("diagnose", "plan_action")
    graph.add_edge("plan_action", END)

    app = graph.compile()

    initial_state = {"symptom": "web-prod-3 is serving 500 errors"}
    result = app.invoke(initial_state)
    print("Final state:", result)


if __name__ == "__main__":
    main()
