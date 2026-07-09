"""03 - Show how a tool result is fed back to the agent loop."""

from langchain.tools import tool
from langchain_core.messages import HumanMessage, AIMessage, ToolMessage


@tool
def inventory_lookup(product_id: str) -> str:
    """Look up inventory for a product."""
    return f"MOCK: {product_id} has 42 units in stock"


def mock_agent_turn(query: str):
    """Simulate one turn of a tool-using agent."""
    messages = [HumanMessage(content=query)]

    # In a real agent this response would come from an LLM.
    simulated_tool_call = AIMessage(
        content="",
        tool_calls=[{
            "name": "inventory_lookup",
            "args": {"product_id": "SKU-123"},
            "id": "call_1",
        }],
    )
    messages.append(simulated_tool_call)

    result = inventory_lookup.invoke({"product_id": "SKU-123"})
    messages.append(ToolMessage(content=result, tool_call_id="call_1"))

    print("-- Messages after tool result --")
    for m in messages:
        print(m)


if __name__ == "__main__":
    mock_agent_turn("How many units of SKU-123 are in stock?")
