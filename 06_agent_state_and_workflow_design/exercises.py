"""Two practice exercises with hints."""

# Exercise 1: Add a retry counter
# Add a `retries` field to the state. Increment it every time the graph routes
# through a "retry" edge. Stop the loop when retries reach 3.

# Exercise 2: Add a validation node
# Add a node that checks whether `query` is non-empty before the graph routes
# to the tool node. If empty, route to a new "error" node that sets an error
# field in state.

if __name__ == "__main__":
    print("Open 06_agent_state_and_workflow_design/example_*.py to see examples.")
