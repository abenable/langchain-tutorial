# LangGraph Workflows: Practice Exercises

## Exercise 1: Retry loop

Modify `03_loop_with_state.py` so that it retries only up to a `max_retries` limit. If the limit is exceeded, route to a new `give_up` node instead of `success`.

## Exercise 2: Dynamic tool choice node

In `04_tools_in_graph_node.py`, add a second tool (`get_forecast`) and a routing node that decides which tool to call based on whether `state["forecast"]` is requested.
