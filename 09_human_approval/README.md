# 09 Human Approval for Sensitive Operations

Self-study module: pause an AI agent and ask a human before it performs actions that matter — deleting accounts, transferring resources, changing permissions, running commands, etc.

Audience: Python learner building LangChain / LangGraph agents.

---

## Why sensitive operations need human approval

Agents can plan and call tools on their own. For low-risk tasks that is useful, but for sensitive operations an autonomous loop is dangerous:

- **Irreversible effects**: deleting data, disabling users, firing infrastructure.
- **Cost or compliance**: transfers, permission changes, public releases.
- **Ambiguity**: the agent may guess context the human actually knows.

A safe design is **human-in-the-loop**: the agent prepares the action, stops, shows it to a human, and only proceeds after explicit approval.

---

## Interrupting an agent loop

LangGraph provides `interrupt()` to pause a node and return control to the caller. While the graph is interrupted the agent state is frozen.

```python
from langgraph.types import interrupt

def ask_human(state):
    decision = interrupt("Approve deletion of user u-123?")
    return {"decision": decision}
```

`interrupt()` raises a special `Interrupt` event. The graph stops executing, and the next `stream`/`invoke` call can resume from the same point with `Command(resume=...)`.

---

## Persisting pending approvals

When you compile a graph with a checkpointer, every step is checkpointed. An interrupted step is therefore automatically persisted:

```python
from langgraph.checkpoint.memory import MemorySaver

graph = builder.compile(checkpointer=MemorySaver())
```

To survive a process restart, replace `MemorySaver` with a persistent checkpointer (for example, `PostgresSaver` or `SqliteSaver`) and pass the same `thread_id` when you resume.

This means a pending approval does not have to live in memory: it can wait in a database until a user clicks **Approve** in a UI, a Slack bot, or a ticket system.

---

## Implementing approve / deny paths

After the interrupt resumes, route the graph based on the human’s decision using `add_conditional_edges`:

```python
def route(state) -> Literal["execute", "notify_deny"]:
    if state["decision"] == "approve":
        return "execute"
    return "notify_deny"

builder.add_conditional_edges("ask_human", route)
```

- **Approve**: run the sensitive tool / operation.
- **Deny**: log the attempt, notify the operator, and exit cleanly.

Always keep the denied path explicit. Silently ignoring a denial makes debugging and auditing hard.

---

## Files in this module

| File | What it shows |
|------|---------------|
| `01_simple_cli_approval.py` | Ask `y/N` in the terminal before a mocked sensitive function runs. |
| `02_langgraph_interrupt.py` | A LangGraph node uses `interrupt()` and resumes with `Command(resume=...)`. |
| `03_conditional_execution.py` | Branch to either execute the operation or notify the denial. |
| `04_summarize_before_ask.py` | Summarize the pending action first; uses an LLM if configured, otherwise a fallback template. |

All sensitive operations are mocked and safe to run.

---

## Running the examples

```bash
# From the project root or this folder
pip install -r ../requirements.txt
# Optional: add an OpenAI key to .env for LLM-powered summaries
cp ../.env.example ../.env
# Edit ../.env with your key

python 01_simple_cli_approval.py
python 02_langgraph_interrupt.py
python 03_conditional_execution.py
python 04_summarize_before_ask.py
```

Scripts degrade gracefully when no `OPENAI_API_KEY` is set: the LLM summary step falls back to a deterministic template.

---

## Practice exercises

### Challenge 1: Approval with justification

Modify `03_conditional_execution.py` so that when the human denies the operation, the graph asks for a short reason and stores it in state before notifying the denial.

**Hints**

- Add a `denial_reason` field to the `State` typed dict.
- After the deny branch, add a new node that calls `interrupt()` to ask for the reason.
- Pass the reason through to the notification node.

### Challenge 2: Two-step sensitive workflow

Some operations have two independent risky steps: first disable a user, then archive their data. Build a graph that asks for approval before each step.

**Hints**

- Create two approval nodes (`ask_disable`, `ask_archive`) and two execution nodes.
- Reuse the same interrupt pattern in each approval node.
- If the first step is denied, skip the second and go straight to notification.
