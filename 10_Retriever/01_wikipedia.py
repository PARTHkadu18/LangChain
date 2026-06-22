from langchain_community.retrievers import WikipediaRetriever

retriever=WikipediaRetriever(top_k_retriever=2,lang="en")

query="The geopolitical history of India and Pakistan from the perspective of a chinese"

docs=retriever.invoke(query)

print(docs)