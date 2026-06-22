from langchain_openai import ChatOpenAI
from langchain_core.tools import tool
from langchain_community.tools import DuckDuckGoSearchRun
from langchain_classic.agents import create_react_agent, AgentExecutor
from langsmith import Client
from dotenv import load_dotenv
import requests

load_dotenv()

search_tool=DuckDuckGoSearchRun()

@tool
def get_weather_data(city: str)-> str:
    """
    This function fetches the current weather data for a given city
    """
    url=f"https://api.weatherstack.com/current?access_key=1c563fc4e0963e4eebb19342ced1a3e1&query={city}"
    response=requests.get(url)
    return response.json()

llm=ChatOpenAI(model="gpt-4o-mini")

# Step 2: Pull the ReAct prompt from LangChain Hub
client = Client()
prompt = client.pull_prompt(
    "hwchase17/react",
    dangerously_pull_public_prompt=True
) # Pulls the standard ReAct agent prompt

# Step 3: Create the ReAct agent manually with the pulled prompt
agent=create_react_agent(
    llm=llm,
    tools=[search_tool, get_weather_data],
    prompt=prompt
)

# Step 4: Wrap it with Agent Executor
agent_executor=AgentExecutor(
    agent=agent,
    tools=[search_tool, get_weather_data],
    verbose=True
)

# Step 5: Invoke
response=agent_executor.invoke({"input": "What is 484 multipy by 4?"})
print(response)