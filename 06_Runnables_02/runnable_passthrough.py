from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence, RunnableParallel, RunnablePassthrough
from dotenv import load_dotenv

load_dotenv() 

passthrough=RunnablePassthrough()

prompt1 = PromptTemplate(
    template="Tell me a joke about {topic}",
    input_variables=["topic"]
)

prompt2 = PromptTemplate(
    template="Explain the following joke \n {joke}",
    input_variables=["joke"]
)

model = ChatOpenAI()

parser = StrOutputParser()

joke_chain = RunnableSequence(prompt1, model, parser)

parallel_chain = RunnableParallel({
    "joke": RunnablePassthrough(),
    "explaination": RunnableSequence(prompt2,model,parser)
})

chain=RunnableSequence(joke_chain,parallel_chain)

result=chain.invoke({"topic":"IPL"})
print(result)