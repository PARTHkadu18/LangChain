from langchain_text_splitters import CharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader

loader=PyPDFLoader("C:\\Users\\parth\\Downloads\\Internship Report BT22ECI057 (1).pdf")

docs=loader.load()

splitter = CharacterTextSplitter(
    chunk_size=200,
    chunk_overlap=0,
    separator=''
)

result=splitter.split_documents(docs)
print(result[33].page_content)
print(len(result))