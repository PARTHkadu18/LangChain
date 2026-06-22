from langchain_core.tools import tool
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage
from langchain_core.tools import InjectedToolArg
from typing import Annotated
from dotenv import load_dotenv
import json
import requests

load_dotenv()

@tool
def get_conversion_factor(base_currency: str, target_currency: str) -> float:
    """Return the conversion factor between two currencies"""
    
    url=f"https://v6.exchangerate-api.com/v6/f28c56ac53cde056a27650fc/pair/{base_currency}/{target_currency}"
    response=requests.get(url)

    return response.json()

@tool
def convert(base_currency_value: int, conversion_factor: Annotated[float, InjectedToolArg]) -> float:
    """return the converted value of the currency"""
    return base_currency_value * conversion_factor


result=get_conversion_factor.invoke({"base_currency":"USD","target_currency":"INR"})

final_result=convert.invoke({"base_currency_value":100,"conversion_factor":result["conversion_rate"]})

#tool binding

llm=ChatOpenAI()

llm_with_tools=llm.bind_tools([get_conversion_factor, convert])

messages=[HumanMessage("What is the capital of India?")]

result=llm_with_tools.invoke(messages)
messages.append(result)

for tool_call in result.tool_calls:
    # run the tools and get the values and append in messages
    if tool_call["name"] == "get_conversion_factor":
        tool_message1=get_conversion_factor.invoke(tool_call)
        conversion_rate=json.loads(tool_message1.content)["conversion_rate"]
        messages.append(tool_message1)
    if tool_call["name"] == "convert":
        tool_call["args"]["conversion_factor"]=conversion_rate
        tool_message2=convert.invoke(tool_call)
        messages.append(tool_message2)

result2=llm_with_tools.invoke(messages)
print(result2.content)
