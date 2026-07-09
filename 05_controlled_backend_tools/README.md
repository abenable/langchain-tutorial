# Controlled Backend Tools

A self-study module for adding **safe backend tools** to LangChain agents.

## Why wrap backend operations as tools?

Direct LLM access to backend services is risky: an agent may pass unvalidated strings, confuse a read with a write, or retry an operation that is not idempotent. 

Wrapping operations as **tools** exposes only the parameters you choose, validates them up front, and lets you enforce safety rules in ordinary Python before any backend is touched.

---

## Core principles

### 1. Input validation (fail fast)
Validate every input before it reaches a backend. Use Pydantic models via `args_schema` on `@tool` so the agent gets a clear schema and Python rejects bad or malicious values immediately.

Example danger: a sort string of `email; drop table users--`. A whitelist lets this fail before it reaches SQL.

### 2. Least-privilege design
Split broad backends into small, single-purpose tools. Keep **read** and **write** tools separate so an agent that only needs to look up data cannot accidentally modify it. Write tools should require explicit, validated parameters such as a target ID and a new value.

### 3. Idempotency
Design operations so running them twice has the same effect as running them once. Accept an `idempotency_key` and have the backend store it; reject or return the same result if the key repeats. This makes retries safe.

### 4. Timeouts
Bound every backend call. Python’s `requests` timeout, `signal.alarm`, or `threading.Timer` keeps a stuck service from hanging the agent loop. A timeout is especially important for write tools, because retries can be destructive.

### 5. Safe defaults
Default to read-only or non-destructive behavior:
- A search tool defaults to a safe scope.
- A list tool defaults to `active` users, sorted by `created_at`.
- A write tool requires an explicit quantity; it never assumes "all" or "true".

---

## Running the examples

Create a `.env` file inside this folder:

```bash
OPENAI_API_KEY=sk-...
# Optional:
# OPENAI_BASE_URL=https://...
```

Every example also runs **without** an API key: it validates inputs and demonstrates the mock backend directly. If a key is present, the script additionally runs a tiny agent.

Run each script:

```bash
python 01_wrapped_backend_with_validation.py
python 02_readonly_vs_write_tools.py
python 03_tool_results_back_to_agent.py
python 04_allowed_parameter_whitelist.py
```

---

## Files in this module

- `01_wrapped_backend_with_validation.py` — a tool with a typed schema and allowed-value checks.
- `02_readonly_vs_write_tools.py` — read inventory vs. update inventory, with separate input models.
- `03_tool_results_back_to_agent.py` — a manual loop that shows how tool results become agent context.
- `04_allowed_parameter_whitelist.py` — strict whitelists for filters and sort fields.
- `PRACTICE.md` — hands-on challenges.

---

## When to expand

This module mocks all backends. In production, replace the mock function with:
- An actual HTTP client with a timeout.
- A least-privilege credential stored in environment variables, never in code.
- Idempotency keys pushed to the real service and recorded in your store.
