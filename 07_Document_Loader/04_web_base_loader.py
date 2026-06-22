from langchain_community.document_loaders import WebBaseLoader, TextLoader
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv

load_dotenv()

model=ChatOpenAI()

prompt = PromptTemplate(
    template="Answer the following question\n{question}\nfrom the following text\n{text}",
    input_variables=["question", "text"]
)

output_parser = StrOutputParser()

chain = prompt | model | output_parser

loader  = TextLoader('cricket.txt', encoding='utf-8')

docs = loader.load()

loader=WebBaseLoader("https://www.amazon.in/Apple-MacBook-Laptop-18%E2%80%91core-40%E2%80%91core/dp/B0GR1LB81D?th=1")

docs=loader.load()

result=chain.invoke({"question": "What is the price of this product?", "text": docs[0].page_content})

print(result)