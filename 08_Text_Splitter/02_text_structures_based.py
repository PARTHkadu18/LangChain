from langchain_text_splitters import RecursiveCharacterTextSplitter

text="""
For the frontend position, I am a strong fit because I have practical experience across the full stack, with React, Node.js, TypeScript, and MongoDB, plus backend exposure from my internship. I’ve built real projects, worked on scalable systems, and I like turning ideas into complete, working products.
"""

splitter = RecursiveCharacterTextSplitter(
    chunk_size=30,
    chunk_overlap=0,
    separators=["\n\n", "\n", ".", " "]
)

result=splitter.split_text(text)
print(result)