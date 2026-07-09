"""
Basic state graph with START/END.

Nodes run in order and update a shared state dictionary.
No LLM is required; this example is safe to run without API keys.
"""

from typing import TypedDict
from langgraph.graph import StateGraph, START, END


class State(TypedDict):
    value: int
    message: str


def greet(state: State):
    """Add a greeting message."""
    return {"message": f"Starting with value={state['value']}"}


def double(state: State):
    """Double the numeric value."""
    return {"value": state["value"] * 2}


def finish(state: State):
    """Record the final message."""
    return {"message": f"{state['message']} -> final value={state['value']}"}


def build_graph():
    graph = StateGraph(State)
    graph.add_node("greet", greet)
    graph.add_node("double", double)
    graph.add_node("finish", finish)

    graph.add_edge(START, "greet")
    graph.add_edge("greet", "double")
    graph.add_edge("double", "finish")
    graph.add_edge("finish", END)

    return graph.compile()


if __name__ == "__main__":
    app = build_graph()

    print("Streaming each step:")
    for step in app.stream({"value": 3, "message": ""}):
        print(step)

    print("\nFinal result:")
    result = app.invoke({"value": 3, "message": ""})
    print(result)
