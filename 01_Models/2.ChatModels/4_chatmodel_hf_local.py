from langchain_huggingface import ChatHuggingFace, HuggingFacePipeline

# This will download all the files related to model in local machine
llm = HuggingFacePipeline.from_model_id(
    model_id = "HuggingFaceH4/zephyr-7b-beta",
    task = "text-generation",
    pipeline_kwargs={"max_new_tokens": 50}
)

chat_model = ChatHuggingFace(llm=llm)

result = chat_model.invoke("What is capital of India?")
print(result.content)