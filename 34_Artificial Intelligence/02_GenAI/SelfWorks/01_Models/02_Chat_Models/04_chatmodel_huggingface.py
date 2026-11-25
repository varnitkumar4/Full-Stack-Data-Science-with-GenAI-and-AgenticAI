from langchain_huggingface import ChatHuggingFace , HuggingFaceEndpoint 

# HuggingFaceEndpoint when we use API the requerement of this library
from dotenv import load_dotenv

load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id='deepseek-ai/DeepSeek-R1-0528',  # find another model id or repo_id
    task="text-generation",
    max_new_tokens= 100
)   

model = ChatHuggingFace(llm=llm)
result = model.invoke("what is the capital of india")

print(result.content)


