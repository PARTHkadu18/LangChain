from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

load_dotenv()

embeddings = OpenAIEmbeddings(model="text-embedding-3-large")

documents = [
    "Virat Kohli is an Indian cricketer known for his aggressive batting and leadership.",
    "MS Dhoni is a former Indian captain famous for his calm demeanor and finishing skills.",
    "Sachin Tendulkar, also known as the 'God of Cricket', holds many batting records.",
    "Rohit Sharma is known for his elegant batting and record-breaking double centuries.",
    "Jasprit Bumrah is an Indian fast bowler known for his unorthodox action and yorkers."
]

query = "Tell me about bumrah"

doc_embed = embeddings.embed_documents(documents)
query_embed = embeddings.embed_query(query)

similarity = cosine_similarity([query_embed], doc_embed)[0]

index, score = sorted(list(enumerate(similarity)),key=lambda x: x[1])[-1]

print("Query : ", query)
print("Document : ", documents[index])