from langchain_openai import ChatOpenAI
from langchain_core.tools import tool
from langchain_core.messages import HumanMessage
from dotenv import load_dotenv
import requests

load_dotenv()

# tool create
@tool
def multiply(a: int, b: int) -> int:
    """Given two integer a and b this tool returns their product"""
    return a*b

llm=ChatOpenAI()
llm_with_tools=llm.bind_tools([multiply])

result=llm_with_tools.invoke("What is 4 multiplied by 6")
print(result.tool_calls)