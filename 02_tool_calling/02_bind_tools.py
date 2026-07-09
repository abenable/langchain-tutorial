"""02 - Binding tools to a chat model."""

import os
from dotenv import load_dotenv

from langchain_core.messages import AIMessage, HumanMessage
from langchain_core.tools import tool
from langchain_openai import ChatOpenAI

load_dotenv()


@tool
def get_weather(city: str) -> str:
    """Get the current weather for a city."""
    return f"The weather in {city} is sunny, 24 °C."


@tool
def add(a: int, b: int) -> int:
    """Add two integers."""
    return a + b


@tool
def multiply(a: int, b: int) -> int:
    """Multiply two integers."""
    return a * b


TOOLS = [get_weather, add, multiply]


def get_llm():
    """Return an LLM if an API key is configured, otherwise None."""
    key = os.getenv("OPENAI_API_KEY", "")
    placeholder = "sk-..."
    if not key or key.strip() == placeholder:
        return None
    return ChatOpenAI(model="gpt-4o-mini", temperature=0)


if __name__ == "__main__":
    llm = get_llm()
    question = "What is 6 times 7?"

    if llm is None:
        print("No OPENAI_API_KEY configured. Running in demo mode.\n")
        print(f"Question: {question}")
        print("The model would see these tools:")
        for tool_obj in TOOLS:
            print(f"  - {tool_obj.name}: {tool_obj.description}")
        simulated = AIMessage(
            content="",
            tool_calls=[
                {"name": "multiply", "args": {"a": 6, "b": 7}, "id": "call_demo_1"}
            ],
        )
        print("\nSimulated response.tool_calls:")
        print(simulated.tool_calls)
    else:
        llm_with_tools = llm.bind_tools(TOOLS)
        response = llm_with_tools.invoke([HumanMessage(content=question)])
        print(f"Question: {question}")
        print(f"Content: {response.content or '(empty)'}")
        print(f"Tool calls: {response.tool_calls}")
