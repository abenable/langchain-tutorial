# LangChain Basics

A concise self-study module for Python learners new to LangChain.

## What you need

Create a `.env` file in the project root or next to the scripts:

```env
OPENAI_API_KEY=sk-...
# Optional:
OPENAI_BASE_URL=https://api.openai.com/v1
```

If no key is set, the examples fall back to a fake chat model so the mechanics still run.

## Core ideas

### 1. LLM and ChatModel wrappers

- **LLM**: string-in, string-out (`langchain_community.llms`).
- **ChatModel**: list of messages in, message out. Prefer this for chat-style tasks.
- These examples use `ChatOpenAI` from `langchain_openai`.

### 2. PromptTemplates

Reusable prompts with placeholders:

```python
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant."),
    ("human", "Explain {topic} in one sentence."),
])
```

### 3. LCEL and the pipe operator

LangChain Expression Language connects components with `|`:

```python
chain = prompt | llm
```

Every component becomes a `Runnable` you can call with `.invoke()`, `.stream()`, or `.batch()`.

### 4. Simple chains

A chain is just a sequence of Runnables:

```python
chain = prompt | llm | output_parser
```

### 5. Output parsers

Turn raw model output into usable structures:

- `StrOutputParser()` — plain string.
- `JsonOutputParser(pydantic_object=...)` — Pydantic object.

### 6. Runnable sequences

Chain custom Python functions with `RunnableLambda` or the `@chain` decorator.

## Running the examples

```bash
python 03_langchain_basics/example_01_basic_chain.py
python 03_langchain_basics/example_02_output_parser.py
python 03_langchain_basics/example_03_runnable_conditional.py
python 03_langchain_basics/example_04_custom_functions.py
```

See `exercises.md` for hands-on challenges.
