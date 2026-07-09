"""
Conditional branching.

A node rates a topic, then the graph routes to either "reward" or "retry"
based on the score. If no OpenAI key is configured, a deterministic mock scorer
is used so the script still runs safely.
"""

import os
from typing import TypedDict
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, START, END

load_dotenv()


class State(TypedDict):
    topic: str
    score: int
    message: str


def _mock_score(topic: str) -> int:
    # Deterministic stand-in: longer, more technical-looking topics score higher.
    length = len(topic)
    if length > 40:
        return 85
    if length > 20:
        return 60
    return 35


def score_topic(state: State):
    """Assign a quality score to the topic."""
    api_key = os.getenv("OPENAI_API_KEY")
    if api_key:
        llm = ChatOpenAI(
            model="gpt-3.5-turbo",
            temperature=0,
            base_url=os.getenv("OPENAI_BASE_URL") or None,
        )
        prompt = (
            f"Rate the technical depth of the topic '{state['topic']}' on a scale "
            "0-100. Respond with only the integer number."
        )
        try:
            response = llm.invoke(prompt)
            text = response.content.strip()
            score = int(text)
        except Exception as e:
            print(f"LLM call failed, falling back to mock scorer: {e}")
            score = _mock_score(state["topic"])
    else:
        print("No OPENAI_API_KEY found; using mock scorer.")
        score = _mock_score(state["topic"])

    return {"score": score}


def reward(state: State):
    return {"message": f"Great topic! Score={state['score']}"}


def retry(state: State):
    return {"message": f"Topic needs work. Score={state['score']}"}


def route_by_score(state: State):
    if state["score"] >= 50:
        return "reward"
    return "retry"


def build_graph():
    graph = StateGraph(State)
    graph.add_node("score_topic", score_topic)
    graph.add_node("reward", reward)
    graph.add_node("retry", retry)

    graph.add_edge(START, "score_topic")
    graph.add_conditional_edges(
        "score_topic",
        route_by_score,
        {"reward": "reward", "retry": "retry"},
    )
    graph.add_edge("reward", END)
    graph.add_edge("retry", END)

    return graph.compile()


if __name__ == "__main__":
    app = build_graph()

    for topic in ["Python", "multi-agent orchestration with LangGraph", "cloud"]:
        print(f"\nInput: {topic!r}")
        result = app.invoke({"topic": topic, "score": 0, "message": ""})
        print(result)
