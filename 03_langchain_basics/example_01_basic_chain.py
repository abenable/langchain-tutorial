"""
example_01_basic_chain.py

A minimal prompt + chat model chain using LCEL.
"""

import os

from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")
base_url = os.getenv("OPENAI_BASE_URL")

if not api_key:
    print("Warning: OPENAI_API_KEY not found. Running with a mock chat model.")
    from langchain_community.chat_models.fake import FakeListChatModel

    llm = FakeListChatModel(
        responses=["Mock response: LangChain is a Python framework for LLM apps."]
    )
else:
    from langchain_openai import ChatOpenAI

    llm = ChatOpenAI(model="gpt-3.5-turbo")
    if base_url:
        llm = ChatOpenAI(model="gpt-3.5-turbo", base_url=base_url)


prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a helpful assistant."),
        ("human", "Explain {topic} in one sentence."),
    ]
)

chain = prompt | llm

if __name__ == "__main__":
    result = chain.invoke({"topic": "LangChain"})
    print(result)
