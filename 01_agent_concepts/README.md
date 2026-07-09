# AI Agent Concepts

A lightweight introduction to what AI agents are and how they behave.

## What is an AI agent?

An AI agent is a program that can:

1. **Observe** its environment (a user message, sensor data, API state).
2. **Reason / plan** what to do next.
3. **Act** by calling tools, APIs, or other functions.
4. **Repeat** until the task is done.

The simplest agent loop is:

```
input → think → act → observe → think → act → observe → answer
```

## Key concepts

- **Agent loop**: the cycle that lets an agent keep working instead of answering in one shot.
- **Tools**: functions the agent can call. The agent does not run them itself — it asks the host to run them and returns the result.
- **Planning**: deciding which tool(s) to use and in what order.
- **Observation**: the result of a tool call, fed back into the loop.
- **Final answer**: when the agent decides no more tools are needed.

## Why use an agent instead of one prompt?

Single prompts work for one-step questions. Agents are useful when the answer requires several steps, external data, or decisions that depend on earlier results.

## Running the examples

No API key is needed for these scripts.

```bash
cd 01_agent_concepts
python 01_simple_reflex_agent.py
python 02_plan_act_observe_loop.py
python 03_planning_vs_reacting.py
```

## Practice exercises

### Exercise 1: Add a tool

In `02_plan_act_observe_loop.py`, add a `get_disk_usage(host)` tool and let the agent decide whether to call it based on the query.

### Exercise 2: Limit the loop

Add a `max_steps` safety guard to `02_plan_act_observe_loop.py` so the agent stops after a fixed number of actions.
