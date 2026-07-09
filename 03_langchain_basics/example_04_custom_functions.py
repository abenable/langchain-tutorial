"""
example_04_custom_functions.py

Chain a custom Python function after a model using RunnableLambda and @chain.
"""

import os

from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableLambda, chain

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")
base_url = os.getenv("OPENAI_BASE_URL")

if not api_key:
    print("Warning: OPENAI_API_KEY not found. Running with a mock chat model.")
    from langchain_community.chat_models.fake import FakeListChatModel

    llm = FakeListChatModel(responses=["Mock summary text."])
else:
    from langchain_openai import ChatOpenAI

    llm = ChatOpenAI(model="gpt-3.5-turbo")
    if base_url:
        llm = ChatOpenAI(model="gpt-3.5-turbo", base_url=base_url)

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "Summarize the topic in one short sentence."),
        ("human", "{topic}"),
    ]
)


def add_exclamation(summary: str) -> str:
    return summary.strip() + "!"


@chain
def count_words(summary: str) -> dict:
    return {"summary": summary, "word_count": len(summary.split())}


# prompt -> model -> string -> custom function -> custom function
summarize_chain = (
    prompt | llm | StrOutputParser() | RunnableLambda(add_exclamation) | count_words
)

if __name__ == "__main__":
    result = summarize_chain.invoke({"topic": "LangChain"})
    print(result)
