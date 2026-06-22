from langchain_community.document_loaders import PyPDFLoader

loader=PyPDFLoader("C:\\Users\\parth\\Downloads\\Internship Report BT22ECI057 (1).pdf")

docs=loader.load()

print(docs[4])
