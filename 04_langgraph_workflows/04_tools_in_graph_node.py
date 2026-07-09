"""04 - Calling a mock tool from inside a LangGraph node."""

from typing import TypedDict
from langchain_core.tools import tool
from langgraph.graph import StateGraph, START, END


class State(TypedDict):
    city: str
    weather: str | None


@tool
def get_weather(city: str) -> str:
    """Get the current weather for a city."""
    return f"Sunny, 24°C in {city}"


def fetch_weather(state: State) -> dict:
    result = get_weather.invoke({"city": state["city"]})
    return {"weather": result}


def report(state: State) -> dict:
    print(f"Weather report: {state['weather']}")
    return {}


builder = StateGraph(State)
builder.add_node("fetch_weather", fetch_weather)
builder.add_node("report", report)
builder.add_edge(START, "fetch_weather")
builder.add_edge("fetch_weather", "report")
builder.add_edge("report", END)

graph = builder.compile()


if __name__ == "__main__":
    result = graph.invoke({"city": "Paris", "weather": None})
    print("Final state:", result)
