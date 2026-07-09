"""04_summarize_before_ask.py

Builds a plain-language summary of the pending action before asking the human.
Uses an LLM if OPENAI_API_KEY is set; otherwise a deterministic template.
"""

import os
from dotenv import load_dotenv

load_dotenv()


def summarize_action(tool_name: str, args: dict) -> str:
    """Return a human-readable summary of a pending tool call."""
    if os.getenv("OPENAI_API_KEY"):
        from langchain_openai import ChatOpenAI
        from langchain_core.prompts import ChatPromptTemplate

        llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
        prompt = ChatPromptTemplate.from_messages([
            ("system", "Summarize the following pending action in one sentence for a human operator."),
            ("human", "Tool: {tool_name}\nArguments: {args}"),
        ])
        chain = prompt | llm
        return chain.invoke({"tool_name": tool_name, "args": args}).content
    return f"The agent wants to run '{tool_name}' with arguments {args}."


def run_with_summary(tool_name: str, args: dict) -> str:
    summary = summarize_action(tool_name, args)
    print(f"\nPending action summary: {summary}")
    decision = input("Approve? [y/N]: ").strip().lower()
    return "approved" if decision in ("y", "yes") else "denied"


if __name__ == "__main__":
    action = {"user_id": "u-123", "permanent": True}
    result = run_with_summary("delete_user_account", action)
    print(f"Result: {result}")
