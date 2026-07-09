"""03 - A LangGraph safety node that stops unsafe flows."""

from typing import TypedDict
from langgraph.graph import StateGraph, START, END


class State(TypedDict):
    request: str
    tool_name: str
    args: dict
    decision: str


BLOCKED = {
    "delete_database",
    "drop_table",
    "format_disk",
}


def safety_check(state: State) -> dict:
    if state["tool_name"] in BLOCKED:
        return {"decision": "blocked"}
    return {"decision": "allowed"}


def execute_tool(state: State) -> dict:
    return {"decision": f"executed {state['tool_name']}({state['args']})"}


def notify_block(state: State) -> dict:
    print(f"Safety: blocked {state['tool_name']}({state['args']})")
    return {"decision": "blocked"}


def route(state: State) -> str:
    return "execute_tool" if state["decision"] == "allowed" else "notify_block"


builder = StateGraph(State)
builder.add_node("safety_check", safety_check)
builder.add_node("execute_tool", execute_tool)
builder.add_node("notify_block", notify_block)
builder.add_edge(START, "safety_check")
builder.add_conditional_edges("safety_check", route)
builder.add_edge("execute_tool", END)
builder.add_edge("notify_block", END)

graph = builder.compile()


if __name__ == "__main__":
    for tool_name in ["get_status", "delete_database"]:
        print(f"\nRequest: {tool_name}")
        result = graph.invoke({"request": f"run {tool_name}", "tool_name": tool_name, "args": {}})
        print(result)
