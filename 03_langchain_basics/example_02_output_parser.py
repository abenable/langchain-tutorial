"""
example_02_output_parser.py

Prompt + model + output parser returning structured data.
"""

import os

from dotenv import load_dotenv
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel, Field

load_dotenv()


class Joke(BaseModel):
    setup: str = Field(description="Setup of the joke")
    punchline: str = Field(description="Punchline of the joke")


api_key = os.getenv("OPENAI_API_KEY")
base_url = os.getenv("OPENAI_BASE_URL")

if not api_key:
    print("Warning: OPENAI_API_KEY not found. Running with a mock chat model.")
    from langchain_community.chat_models.fake import FakeListChatModel

    fake_response = (
        '{"setup": "Why did the developer go broke?",'
        '"punchline": "Because he used up all his cache."}'
    )
    llm = FakeListChatModel(responses=[fake_response])
else:
    from langchain_openai import ChatOpenAI

    llm = ChatOpenAI(model="gpt-3.5-turbo")
    if base_url:
        llm = ChatOpenAI(model="gpt-3.5-turbo", base_url=base_url)

parser = JsonOutputParser(pydantic_object=Joke)

prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "Tell a joke about the requested topic. {format_instructions}",
        ),
        ("human", "{topic}"),
    ]
).partial(format_instructions=parser.get_format_instructions())

chain = prompt | llm | parser

if __name__ == "__main__":
    result = chain.invoke({"topic": "programming"})
    print(result)
