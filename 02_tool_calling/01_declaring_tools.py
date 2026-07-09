"""01 - Declaring tools with the @tool decorator."""

from langchain_core.tools import tool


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


if __name__ == "__main__":
    tools = [get_weather, add, multiply]

    print("Declared tools and their schemas:\n")
    for tool_obj in tools:
        print(f"Name: {tool_obj.name}")
        print(f"Description: {tool_obj.description}")
        print(f"Args schema: {tool_obj.args_schema.model_json_schema()}")
        print()

    print("Direct tool invocation:")
    print(get_weather.invoke({"city": "Paris"}))
    print(add.invoke({"a": 3, "b": 4}))
