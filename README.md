# LangChain Agent Training Modules

Self-contained practice modules for learning AI agents with LangChain.

## Setup

```bash
uv venv .venv
source .venv/bin/activate
uv pip install -r requirements.txt
cp .env.example .env
# Edit .env with your API key
```

Run examples with `.venv/bin/python <script.py>` (or activate the venv first).

## Modules

| Folder | Topic |
|--------|-------|
| `01_agent_concepts` | What agents are, agent loop, planning vs. acting |
| `02_tool_calling` | Calling tools/functions with LangChain |
| `03_langchain_basics` | Chains, prompts, models, output parsers |
| `04_langgraph_workflows` | Stateful multi-step workflows with LangGraph |
| `05_controlled_backend_tools` | Wrapping backend operations as safe tools |
| `06_agent_state_and_workflow_design` | Designing state schemas and flow control |
| `07_structured_incident_summaries` | Producing structured incident reports |
| `08_safety_boundaries` | Guardrails and hard stops for infrastructure agents |
| `09_human_approval` | Human-in-the-loop for sensitive operations |

Each folder has its own `README.md`, runnable examples, and practice exercises.
