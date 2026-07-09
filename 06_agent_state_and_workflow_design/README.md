# Agent State and Workflow Design

This module shows how to model agent state with typed schemas, update it across
the nodes of a LangGraph workflow, route on that state, and keep state from
growing without bound.

## What agent state should include

State is the memory of the graph. It should contain only what the rest of the
workflow needs to make decisions or to produce the final answer.

Common fields:

- **Input / request** (the original prompt or trigger)
- **Intermediate results** (tool outputs, classifications, lookups)
- **Control flags** (loop counters, retry counters, validation flags)
- **Output accumulator** (the answer being built up across nodes)
- **Metadata** (timestamps, run IDs for tracing)

Avoid duplicating the world. Store identifiers and compact results, not
full raw payloads you can look up again later.

## TypedDict state schemas in LangGraph

A `TypedDict` with `total=False` is the simplest way to declare a schema. It
gives you autocomplete and type checking without forcing every field to be
present on every node update.

```python
from typing import TypedDict, Annotated
from langgraph.graph import StateGraph, START, END

class AgentState(TypedDict, total=False):
    query: str
    intent: str
    tool_result: str
    final_answer: str
    step_count: int

def classify(state: AgentState):
    return {"intent": "status"}

def answer(state: AgentState):
    return {"final_answer": f"Intent was {state['intent']}"}

graph = StateGraph(AgentState)
graph.add_node("classify", classify)
graph.add_node("answer", answer)
graph.set_entry_point("classify")
graph.add_edge("classify", "answer")
graph.add_edge("answer", END)
app = graph.compile()
```

`total=False` lets each node return only the fields it changes.

## Designing state transitions

Build the graph by first listing the distinct decisions that need state:

1. What does each node read?
2. What does it write or append?
3. What edges route to the next node?

Keep nodes focused on one transformation. If a node both validates and calls
a tool, split it.

Entry edges come from `START`. Conditional edges call a function that returns
the name of the next node.

```python
graph.add_conditional_edges(
    "classify",
    lambda state: "answer" if state["intent"] == "status" else "escalate"
)
```

## When to store intermediate results

Store intermediate results when:

- A later node uses them for a decision or output.
- You need to debug or audit the trace.
- Re-computing is expensive or rate-limited.

Do not store when:

- They are only used once and immediately consumed by the next edge.
- You can re-read them deterministically from a durable source.
- Keeping them exposes sensitive data.

Prefer immutable snapshots: write a new value rather than mutating a dict in
place so LangGraph can track changes correctly.

## Avoiding unbounded state growth

Long-running agents or loopback workflows can accumulate messages and history
default. Strategies:

- **Truncate** lists to a fixed window.
- **Summarise** old turns into a compact context before adding new ones.
- **Use reducers** (`Annotated[list, add]` or custom reducer functions) so
  append semantics are explicit.
- **Persist externally** (database, file, KV store) and put references in state.
- **Expire** transient fields. After a tool call succeeds, clear scratch fields.

```python
def keep_last_n(items: list, n: int = 5):
    return items[-n:]
```

## Files in this folder

| File | Topic |
|------|-------|
| `example_01_state_schema.py` | Define a `TypedDict` state schema and run a graph. |
| `example_02_update_state.py` | Have distinct nodes read and write different fields. |
| `example_03_conditional_routing.py` | Route based on a state field. |
| `example_04_reduce_persist.py` | Limit list growth and save state to disk. |
| `exercises.py` | Two challenges with hints. |

## Running the examples

```bash
python example_01_state_schema.py
python example_02_update_state.py
python example_03_conditional_routing.py
python example_04_reduce_persist.py
```

The scripts use mock LLM calls where possible. If `OPENAI_API_KEY` is set in a
local `.env` file, `example_04_reduce_persist.py` will optionally call OpenAI
for a final summary; otherwise it degrades to a simulated summary.

## Further reading

- LangGraph docs: https://langchain-ai.github.io/langgraph/
- LangGraph `StateGraph`, `add_conditional_edges`, reducers.
