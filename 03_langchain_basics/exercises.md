# Practice Exercises

## Challenge 1: Build a translator chain

Create a chain that translates a given English sentence into another language.

Input format:

```python
{"sentence": "Hello, world!", "language": "French"}
```

Expected output: a plain string with the translation.

Hints:

- Use `ChatPromptTemplate.from_messages` and include both `{sentence}` and `{language}` in the prompt.
- End the chain with `StrOutputParser()`.

## Challenge 2: Add conditional routing

Build a chain that checks whether the `topic` contains the word `code`. If it does, route to a prompt specialized for programmers; otherwise, route to a general prompt.

Use `RunnableBranch` with two sub-chains.

Hints:

- Build a `code_chain` and a `general_chain` first.
- The branch condition is a lambda such as `lambda x: "code" in x["topic"].lower()`.
