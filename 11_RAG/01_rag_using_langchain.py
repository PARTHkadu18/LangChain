from youtube_transcript_api import YouTubeTranscriptApi, TranscriptsDisabled
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel, RunnablePassthrough, RunnableLambda
from dotenv import load_dotenv

load_dotenv()

def get_context(retrieved_docs):
    context_text="\n\n".join(doc.page_content for doc in retrieved_docs)
    return context_text 

# Step 1a: Indexing(Document Ingestion)

video_id="Gfr50f6ZBvo"
try:
    yt_api=YouTubeTranscriptApi()
    transcript_list=yt_api.fetch(video_id,languages=["en"])
    transcript=" ".join(chunk.text for chunk in transcript_list)
except TranscriptsDisabled:
    print("Error: Transcripts are disabled for this video")
    exit()
    
# Step 1b: Indexing(Chunking)

text_splitter=RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
)

chunks=text_splitter.create_documents([transcript])

# Step 1c & 1d - Indexing (Embedding Generation and Storing in Vector Store)

embeddings=OpenAIEmbeddings()
vector_store=FAISS.from_documents(chunks,embeddings)

# Step 2: Retrievel

retriever=vector_store.as_retriever(search_type="similarity", search_kwargs={"k": 4})

# Step 3: Augmentation

prompt=PromptTemplate(
    template="""
    You are helpful assistant.
    Answer ONLY from the provided transcript context.
    If the context is insufficient, just say you don't know.\n
    {context}
    Question: {question}""",
    input_variables=["context","question"]
)

question="Is the topic of aliens discussed in this video? If yes then what was discussed?"

# Step 4: Generation

model=ChatOpenAI()
parser=StrOutputParser()

parallel_chain=RunnableParallel({
    "context": retriever | RunnableLambda(get_context),
    "question": RunnablePassthrough()
})

chain=parallel_chain | prompt | model | parser

result=chain.invoke(question)

print(result)