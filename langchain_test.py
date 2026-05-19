import os
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("OPENROUTER_API_KEY")

llm = ChatOpenAI(
    model="openrouter/auto",
    openai_api_key=api_key,
    openai_api_base="https://openrouter.ai/api/v1"
)

messages = [
    SystemMessage(content="You are a helpful assistant."),
    HumanMessage(content="What is langchain in one sentence?")
]

response = llm.invoke(messages)
print(response.content)