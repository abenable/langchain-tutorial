"""03 - Handling a tool-call response from the model."""

import os
from dotenv import load_dotenv

from langchain_core.messages import AIMessage, HumanMessage, ToolMessage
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
TOOL_BY_NAME = {tool_obj.name: tool_obj for tool_obj in TOOLS}


def get_llm():
    """Return an LLM if an API key is configured, otherwise None."""
    key = os.getenv("OPENAI_API_KEY", "")
    placeholder = "sk-..."
    if not key or key.strip() == placeholder:
        return None
    return ChatOpenAI(model="gpt-4o-mini", temperature=0)


def handle_tool_calls(response):
    """Execute every tool call in a response and return ToolMessage objects."""
    messages = []
    for call in response.tool_calls:
        name = call["name"]
        args = call["args"]
        call_id = call["id"]
        print(f"  -> Calling tool '{name}' with args {args}")
        result = TOOL_BY_NAME[name].invoke(args)
        print(f"  <- Result: {result}")
        messages.append(ToolMessage(content=str(result), tool_call_id=call_id, name=name))
    return messages


if __name__ == "__main__":
    llm = get_llm()
    question = "What is the weather in Lisbon?"

    if llm is None:
        print("No OPENAI_API_KEY configured. Running in demo mode.\n")
        print(f"Question: {question}")
        simulated = AIMessage(
            content="",
            tool_calls=[
                {"name": "get_weather", "args": {"city": "Lisbon"}, "id": "call_demo_1"}
            ],
        )
        print("Simulated model response has tool_calls:")
        print(f"  {simulated.tool_calls}\n")
        tool_messages = handle_tool_calls(simulated)
        print("\nToolMessages returned to the model:")
        for msg in tool_messages:
            print(f"  {msg}")
    else:
        llm_with_tools = llm.bind_tools(TOOLS)
        response = llm_with_tools.invoke([HumanMessage(content=question)])
        print(f"Question: {question}")
        if response.tool_calls:
            print("Model requested tool calls.")
            tool_messages = handle_tool_calls(response)
            print("\nToolMessages to return:")
            for msg in tool_messages:
                print(f"  {msg}")
        else:
            print(f"Model answered directly: {response.content}")
