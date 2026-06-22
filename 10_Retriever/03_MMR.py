# Maximal Marginal Relevance
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings
from langchain_core.documents import Document
from dotenv import load_dotenv

load_dotenv()

docs = [
    Document(page_content="LangChain makes it easy to work with LLMs."),
    Document(page_content="LangChain is used to build LLM based applications."),
    Document(page_content="Chroma is used to store and search document embeddings."),
    Document(page_content="Embeddings are vector representations of text."),
    Document(page_content="MMR helps you get diverse results when doing similarity search."),
    Document(page_content="LangChain supports Chroma, FAISS, Pinecone, and more."),
]

embedding_model = OpenAIEmbeddings()

vector_store=FAISS.from_documents(
    documents=docs,
    embedding=embedding_model
)

retriever=vector_store.as_retriever(
    search_type="mmr",  # <- Enables MMR
    search_kwargs={"k":3, "lambda_mult":0.5} # top k results, lambda_mult = relevance-diversity balance (default:0.1)
)

query="What is LangChain?"

result=retriever.invoke(query)

for doc in result:
    print(doc.page_content)
    print("-"*20)