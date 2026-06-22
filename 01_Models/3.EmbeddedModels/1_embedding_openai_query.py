from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

embedding = OpenAIEmbeddings(
    model = "text-embedding-3-large",
    dimensions = 2000
)

text = "Delhi is the capital of India"
result = embedding.embed_query(text)

print(len(result))
print(result)