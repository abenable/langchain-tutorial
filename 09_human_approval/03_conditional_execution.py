"""03_conditional_execution.py

After human input the graph branches: approved operations go to execution,
denied operations go to a safe cleanup / notify node.
"""

from typing import Literal, TypedDict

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


def route_decision(state: State) -> Literal["execute_operation", "notify_denied"]:
    """Choose the next node based on the human's answer."""
    if state.get("decision") == "approve":
        return "execute_operation"
    return "notify_denied"


def execute_operation(state: State):
    """Mock the approved sensitive operation."""
    print(f"\n>>> Executing deletion of {state['user_id']}")
    return {"result": f"MOCK: user {state['user_id']} deleted"}


def notify_denied(state: State):
    """Mock the denial path: log and notify."""
    print(f"\n>>> Deletion of {state['user_id']} was denied; logging audit event")
    return {"result": "MOCK: denial logged and operator notified"}


builder = StateGraph(State)
builder.add_node("ask_human", ask_human)
builder.add_node("execute_operation", execute_operation)
builder.add_node("notify_denied", notify_denied)
builder.add_edge(START, "ask_human")
builder.add_conditional_edges("ask_human", route_decision)
builder.add_edge("execute_operation", END)
builder.add_edge("notify_denied", END)

graph = builder.compile(checkpointer=MemorySaver())


def main():
    user_id = input("Enter user id to delete [u-999]: ").strip() or "u-999"

    print("\n-- Stream until interrupt --")
    for chunk in graph.stream({"user_id": user_id}, config=THREAD_CONFIG):
        print(chunk)

    decision = input("\nResume with [approve/deny]: ").strip().lower()
    if decision not in ("approve", "deny"):
        decision = "deny"

    print("-- Resuming graph --")
    for chunk in graph.stream(Command(resume=decision), config=THREAD_CONFIG):
        print(chunk)


if __name__ == "__main__":
    main()
