"""02_langgraph_interrupt.py

A LangGraph node asks the user for approval by calling interrupt().
The graph pauses at that node. Resume later with Command(resume=...).
"""

from typing import TypedDict

from dotenv import load_dotenv
from langgraph.graph import END, START, StateGraph
from langgraph.types import Command, interrupt
from langgraph.checkpoint.memory import MemorySaver

load_dotenv()

THREAD_CONFIG = {"configurable": {"thread_id": "demo-thread"}}


class State(TypedDict):
    user_id: str
    decision: str | None
    result: str | None


def ask_human(state: State):
    """Pause execution and ask the operator for a decision."""
    decision = interrupt(
        {
            "message": f"Approve deletion of user {state['user_id']}?",
            "options": ["approve", "deny"],
        }
    )
    return {"decision": decision}


def run_sensitive_operation(state: State):
    """Mock the sensitive operation based on the human's decision."""
    if state.get("decision") == "approve":
        result = f"MOCK: deleted user {state['user_id']}"
    else:
        result = "MOCK: operation denied"
    print(f"\n*** {result} ***")
    return {"result": result}


builder = StateGraph(State)
builder.add_node("ask_human", ask_human)
builder.add_node("run_sensitive_operation", run_sensitive_operation)
builder.add_edge(START, "ask_human")
builder.add_edge("ask_human", "run_sensitive_operation")
builder.add_edge("run_sensitive_operation", END)

graph = builder.compile(checkpointer=MemorySaver())


def main():
    user_id = input("Enter user id to delete [u-123]: ").strip() or "u-123"

    # First stream: the graph runs until it hits the interrupt.
    print("\n-- First stream (pauses for human approval) --")
    for chunk in graph.stream({"user_id": user_id}, config=THREAD_CONFIG):
        print(chunk)

    # In a real app this input could come from a UI button, Slack, ticket, etc.
    decision = input("\nResume with [approve/deny]: ").strip().lower()
    if decision not in ("approve", "deny"):
        decision = "deny"

    print("-- Resuming graph --")
    for chunk in graph.stream(Command(resume=decision), config=THREAD_CONFIG):
        print(chunk)

    print(f"\nFinal state chunk: {chunk}")


if __name__ == "__main__":
    main()
