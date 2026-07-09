# Safety Boundaries for Infrastructure Agents

Guardrails prevent an infrastructure agent from doing damage when it picks the wrong tool or receives a malicious prompt.

## Core ideas

- **Hard guardrails** are checks you cannot bypass. Example: a command block-list that rejects any tool call containing `rm -rf /`.
- **Soft guardrails** are warnings or constraints. Example: requiring a second confirmation for destructive actions.
- **Fail-closed design**: when in doubt, stop. A denied request is safer than a wrong destructive action.
- **Layered checks**: enforce boundaries at the tool layer *and* at the graph layer.

## Running the examples

No API key is needed.

```bash
cd 08_safety_boundaries
python 01_command_blocklist.py
python 02_tool_allowlist.py
python 03_graph_safety_node.py
python 04_output_filter.py
```

## Practice exercises

### Exercise 1: Add rate limiting

Extend `03_graph_safety_node.py` to reject a request if more than 3 destructive tools are requested in a single run.

### Exercise 2: Audit log

Add a small audit logger that writes every blocked action to `safety.log` with a timestamp, reason, and original request.
