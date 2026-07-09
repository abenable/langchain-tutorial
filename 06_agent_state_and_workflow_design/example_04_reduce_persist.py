"""Example 4: Limit unbounded state growth and persist state to disk."""

import json
import os
import tempfile
from typing import Annotated, TypedDict
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage
from langgraph.graph import StateGraph, START, END


load_dotenv()

MAX_HISTORY = 3  # ponytail: trim window; raise if longer context needed


def trim_history(existing: list, update: list) -> list:
    """Reducer: keep only the latest MAX_HISTORY items."""
    return (existing or []) + update[-MAX_HISTORY:]


class AgentState(TypedDict, total=False):
    """State with reduced history and an optional LLM summary."""

    user_input: str
    history: Annotated[list, trim_history]
    iterations: int
    summary: str


def gather(state: AgentState) -> dict:
    """Append new input to the rolling history window."""
    return {
        "history": [state.get("user_input", "")],
        "iterations": state.get("iterations", 0) + 1,
    }


def summarize(state: AgentState) -> dict:
    """Summarise the rolling history. Mock by default; use LLM if configured."""
    history = state.get("history", [])
    if not history:
        return {"summary": "(no input)"}

    if os.getenv("OPENAI_API_KEY"):
        llm = ChatOpenAI(
            model="gpt-3.5-turbo",
            temperature=0,
            openai_api_key=os.getenv("OPENAI_API_KEY"),
            base_url=os.getenv("OPENAI_BASE_URL") or None,
        )
        messages = [
            SystemMessage(content="Summarize the following user inputs in one sentence."),
            HumanMessage(content="\n".join(history)),
        ]
        summary = llm.invoke(messages).content
    else:
        # Degrade gracefully to a mock summary.
        summary = f"Last {len(history)} inputs: " + " | ".join(history)

    return {"summary": summary}


def persist(state: AgentState, path: str | None = None) -> None:
    """Write the final state to a JSON file for inspection or recovery."""
    if path is None:
        path = os.path.join(tempfile.gettempdir(), "agent_state.json")
    serializable = {k: v for k, v in state.items()}
    with open(path, "w", encoding="utf-8") as f:
        json.dump(serializable, f, indent=2)
    print(f"State persisted to {path}")


def main():
    graph = StateGraph(AgentState)
    graph.add_node("gather", gather)
    graph.add_node("summarize", summarize)

    graph.add_edge(START, "gather")
    graph.add_edge("gather", "summarize")
    graph.add_edge("summarize", END)

    app = graph.compile()

    result = app.invoke(
        {
            "user_input": "Disk usage alert on db-prod-1",
            "iterations": 0,
        }
    )
    print("Final state:", result)
    persist(result)


if __name__ == "__main__":
    main()
