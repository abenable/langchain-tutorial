"""
Loop with state updates.

A counter node increments the state until a maximum count is reached,
then the graph routes to END. This pattern is common for retries, polling,
or iterative refinement.
"""

from typing import TypedDict
from langgraph.graph import StateGraph, START, END


class State(TypedDict):
    counter: int
    total: int


def add_one(state: State):
    """Increment counter and add it to the running total."""
    return {
        "counter": state["counter"] + 1,
        "total": state["total"] + state["counter"],
    }


def check_done(state: State):
    """Route back to add_one or to END depending on the counter."""
    if state["counter"] < 5:
        return "continue"
    return "done"


def build_graph():
    graph = StateGraph(State)
    graph.add_node("add_one", add_one)

    graph.add_edge(START, "add_one")
    graph.add_conditional_edges(
        "add_one",
        check_done,
        {"continue": "add_one", "done": END},
    )

    return graph.compile()


if __name__ == "__main__":
    app = build_graph()

    print("Streaming the loop:")
    for step in app.stream({"counter": 0, "total": 0}):
        print(step)

    print("\nFinal result:", app.invoke({"counter": 0, "total": 0}))
