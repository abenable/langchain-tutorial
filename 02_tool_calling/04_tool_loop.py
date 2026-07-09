"""04 - A tiny tool-using agent loop."""

import os
import sys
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


def run_tool_calls(tool_calls):
    """Run every tool call and return matching ToolMessage objects."""
    results = []
    for call in tool_calls:
        name = call["name"]
        args = call["args"]
        call_id = call["id"]
        print(f"  -> Calling tool '{name}' with args {args}")
        result = TOOL_BY_NAME[name].invoke(args)
        print(f"  <- Result: {result}")
        results.append(ToolMessage(content=str(result), tool_call_id=call_id, name=name))
    return results


def agent_loop(query, max_turns=3):
    """Run a small agent loop that can call tools up to max_turns times."""
    llm = get_llm()
    messages = [HumanMessage(content=query)]

    if llm is None:
        print("No OPENAI_API_KEY configured. Running in demo mode.\n")
        # Simulate a single tool call and a final answer without an LLM.
        if "weather" in query.lower():
            simulated = AIMessage(
                content="",
                tool_calls=[
                    {
                        "name": "get_weather",
                        "args": {"city": "Paris"},
                        "id": "call_demo_1",
                    }
                ],
            )
        else:
            simulated = AIMessage(
                content="",
                tool_calls=[
                    {"name": "add", "args": {"a": 5, "b": 6}, "id": "call_demo_1"}
                ],
            )
        messages.append(simulated)
        print("Assistant: I'll use a tool to answer that.")
        tool_messages = run_tool_calls(simulated.tool_calls)
        messages.extend(tool_messages)
        print("\nFinal simulated answer: Done — see the tool result above.")
        return

    llm_with_tools = llm.bind_tools(TOOLS)

    for turn in range(max_turns):
        response = llm_with_tools.invoke(messages)
        messages.append(response)

        if response.tool_calls:
            print(f"Turn {turn + 1}: assistant requested tool calls.")
            messages.extend(run_tool_calls(response.tool_calls))
        else:
            print(f"Turn {turn + 1}: final answer.\n")
            print("Assistant:", response.content)
            return

    print("Reached max turns without a final answer.")


if __name__ == "__main__":
    query = sys.argv[1] if len(sys.argv) > 1 else "What's the weather in Paris?"
    print(f"Query: {query}\n")
    agent_loop(query)
