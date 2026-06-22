from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

llm = ChatOpenAI(model="gpt-4", temperature=0.4)
result = llm.invoke("Tell me 5 line joke")

print(result.content)