"""
example_03_runnable_conditional.py

Routes input to different prompt/model chains using RunnableBranch.
"""

import os

from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableBranch

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")
base_url = os.getenv("OPENAI_BASE_URL")


def make_llm():
    if not api_key:
        print("Warning: OPENAI_API_KEY not found. Running with a mock chat model.")
        from langchain_community.chat_models.fake import FakeListChatModel

        return FakeListChatModel(responses=["Mock answer for the routed branch."])

    from langchain_openai import ChatOpenAI

    model = ChatOpenAI(model="gpt-3.5-turbo")
    if base_url:
        model = ChatOpenAI(model="gpt-3.5-turbo", base_url=base_url)
    return model


llm = make_llm()

general_prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "Answer briefly."),
        ("human", "Tell me about {topic}."),
    ]
)

python_prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "Answer as a Python expert."),
        ("human", "{topic}"),
    ]
)

general_chain = general_prompt | llm | StrOutputParser()
python_chain = python_prompt | llm | StrOutputParser()

branch = RunnableBranch(
    (lambda x: "python" in x.get("topic", "").lower(), python_chain),
    general_chain,
)

# Pass the topic into the branch; the branch condition decides which sub-chain runs.
routed = {"topic": lambda x: x["topic"]} | branch

if __name__ == "__main__":
    print(routed.invoke({"topic": "Python decorators"}))
    print()
    print(routed.invoke({"topic": "the moon"}))
