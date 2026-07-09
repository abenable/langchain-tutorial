# Tool Calling with LangChain

Tool calling (also called *function calling*) lets an LLM emit structured requests
to run code instead of just returning plain text. The model decides **which** tool
to call, fills in **named arguments**, and the application runs the tool and
returns the result.

This module shows how LangChain expresses tools, binds them to a chat model, and
handles the call/response cycle.

## 1. What is tool / function calling?

- The model is given a list of available tools with JSON schemas.
- For a user question, the model can either answer directly or ask to invoke a tool.
- The application executes the tool, then sends the result back to the model.
- The model uses that result to produce a final answer.

This is the basic building block of an agent: **plan → act → observe → answer**.

## 2. Declaring a tool with `@tool`

A Python function decorated with `@tool` becomes a LangChain tool.
Its name, docstring, and type annotations define the schema the model sees.

```python
from langchain_core.tools import tool

@tool
def get_weather(city: str) -> str:
    """Get the current weather for a city."""
    return f"The weather in {city} is sunny, 24 °C."

print(get_weather.name)              # get_weather
print(get_weather.description)       # docstring text
print(get_weather.args_schema.model_json_schema())
```

Run `01_declaring_tools.py` to see the schema and call the tool directly.

## 3. Binding tools to a chat model

`bind_tools(tools)` tells the model which tools are available.

```python
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
llm_with_tools = llm.bind_tools([get_weather, add])

response = llm_with_tools.invoke([HumanMessage(content="What's the weather in Paris?")])
print(response.tool_calls)
```

`response.tool_calls` is a list of pending calls, each with `name`, `args`, and `id`.

Run `02_bind_tools.py` to see this output.

## 4. Handling a tool call response

When the model emits a tool call, the application looks up the tool, executes
it, and returns a `ToolMessage`. That message is sent back to the model so the
model can answer.

```python
for tc in response.tool_calls:
    selected = tool_by_name[tc["name"]]
    result = selected.invoke(tc["args"])
    print(result)
```

Run `03_handle_tool_call.py` to see a full call/result cycle.

## 5. A tiny tool-using loop

Putting it together: send the user message, get model response, run any tool
calls, feed the results back, and repeat until the model answers directly.

Run `04_tool_loop.py`. It runs a hard-coded query through a small loop.

## Setup

```bash
# From the repo root
cp .env.example .env
# Edit .env and set OPENAI_API_KEY
# Optional: set OPENAI_BASE_URL for a local OpenAI-compatible server.
```

All examples read the environment with `python-dotenv`. If no key is
configured they run in **demo mode** and print a simulated tool-call trace.

## Running the examples

```bash
python 01_declaring_tools.py
python 02_bind_tools.py
python 03_handle_tool_call.py
python 04_tool_loop.py
```

## Practice exercises

### Exercise 1: Add a new tool

Write a `roll_dice(sides: int = 6) -> str` tool that returns a random number,
add it to the tool list, and change the loop query to use it.

**Hints**

- Use `random.randint(1, sides)` inside the tool.
- Add it to the list passed to `bind_tools` in `03_handle_tool_call.py` and `04_tool_loop.py`.
- Try a query like *"Roll a 20-sided die."*

### Exercise 2: Handle multiple tool calls in one turn

Ask for something that needs two calls, e.g. *"What is 3 plus 4 and what is 3 times 4?"*
Make sure your loop runs every tool call in the list before asking the model
for a final answer.

**Hints**

- `response.tool_calls` may contain more than one item — use a `for` loop.
- Each `ToolMessage` must reference the matching `tool_call_id` from the call.
- Increment the loop counter only once per model response, not once per tool call.
