# LangGraph Workflows

LangGraph is a library for building stateful, multi-step workflows on top of LangChain. While a simple chain runs one prompt after another in a straight line, LangGraph lets you define **nodes** (steps), **edges** (transitions), and a shared **state** object that every node can read and update. That makes it a good fit for loops, branches, retries, and agent-like behavior.

## Core Ideas

### 1. State Graph
A `StateGraph` is the workflow itself. You define the shape of the state once, then add nodes and edges.

```python
from typing import TypedDict
from langgraph.graph import StateGraph, START, END

class State(TypedDict):
    value: int
    message: str

graph = StateGraph(State)
```

### 2. Nodes
A node is just a Python function that receives the current state and returns updates to it. LangGraph merges those updates back into the state automatically.

```python
def double(state: State):
    return {"value": state["value"] * 2}

graph.add_node("double", double)
```

### 3. Edges
Edges connect nodes. `START` and `END` are special nodes that mark where execution begins and finishes.

```python
graph.add_edge(START, "double")
graph.add_edge("double", END)
```

### 4. Conditional Edges
A conditional edge lets the graph decide the next node at runtime based on the current state. Return the name of the next node as a string.

```python
def route(state: State):
    if state["value"] > 10:
        return "big"
    return "small"

graph.add_conditional_edges("double", route, {"big": "big", "small": "small"})
```

### 5. Compile and Run
After building the graph, compile it and invoke it with an initial state.

```python
app = graph.compile()
result = app.invoke({"value": 3})
print(result)
```

You can also stream steps:

```python
for step in app.stream({"value": 3}):
    print(step)
```

## When to Use LangGraph Over a Simple Chain

Use a simple chain when the flow is linear: prompt A → model → prompt B → model → output.

Use LangGraph when you need:

- **Branching**: different next steps based on intermediate results.
- **Loops**: retry a step until a condition is met.
- **Stateful multi-turn logic**: carry accumulated context, counters, or flags across steps.
- **Tool-calling agents**: a node decides whether to call a tool, another node runs the tool, and the graph loops until done.

## Running the Examples

Make sure the virtual environment is active and dependencies are installed (see the root `README.md`). Copy the root `.env.example` to `.env` if you want to use a real OpenAI key; every example also runs with a built-in mock so the module is safe without an API key.

```bash
cd 04_langgraph_workflows
python 01_basic_state_graph.py
python 02_conditional_branching.py
python 03_loop_with_state.py
python 04_tools_in_graph_node.py
```

## Practice Exercises

See `exercise_01.md` and `exercise_02.md` for hands-on challenges. Try each one first, then read the hints if you get stuck.
