from langchain_openai import ChatOpenAI
from langchain_core.tools import tool
from langchain_core.messages import HumanMessage
from dotenv import load_dotenv

load_dotenv()

# tool create
@tool
def multiply(a: int, b: int) -> int:
    """Given two integer a and b this tool returns their product"""
    return a*b

llm=ChatOpenAI()
llm_with_tools=llm.bind_tools([multiply])

query=HumanMessage("What is 4 multiplied by 16")
messages=[query]
result=llm_with_tools.invoke(messages)
messages.append(result)

tool_result=multiply.invoke(result.tool_calls[0])
messages.append(tool_result)

final_result=llm_with_tools.invoke(messages)
print(final_result.content)