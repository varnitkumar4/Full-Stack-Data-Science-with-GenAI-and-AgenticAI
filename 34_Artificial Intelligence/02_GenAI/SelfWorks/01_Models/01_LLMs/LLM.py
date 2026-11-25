# import os
# from langchain.chat_models import init_chat_model

# os.environ[ "OPENAI_API_KEY"] = "REDACTED_API_KEY"

# model = init_chat_model("gpt-6-luna")

from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
load_dotenv()

llm = ChatOpenAI(model= 'gpt-6-luna')
result = llm.invoke("what is the capital of india")

print(result.content)