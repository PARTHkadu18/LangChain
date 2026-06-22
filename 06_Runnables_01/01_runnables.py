import random

class NakliLLM:
    def __init__(self):
        print("LLM create")
    
    def predict(self,prompt):
        response_list = ["Delhi is the capital of India","IPL is a cricket league", "AI stands for Artificial Intelligence"]

        return {"response": random.choice(response_list)}
    

class NakliPromptTemplate:
    def __init__(self,template,input_variables):
        self.template = template
        self.input_variables = input_variables
    
    def format(self, input_dict):
        return self.template.format(**input_dict)

class NakliLLMChain:
    def __init__(self,llm, prompt):
        self.llm = llm
        self.prompt = prompt
    
    def run(self, input_dict):
        final_prompt = self.prompt.format(input_dict)
        response = self.llm.predict(final_prompt)
        return response

template = NakliPromptTemplate(
    template="Write a {length} poem about {topic}",
    input_variables=["topic","length"]
)

llm = NakliLLM()

chain = NakliLLMChain(llm,template)

response = chain.run({"topic": "India", "length": "short"})
print(response)