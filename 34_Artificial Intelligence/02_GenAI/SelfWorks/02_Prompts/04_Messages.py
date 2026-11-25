from langchain_mistralai import ChatMistralAI
from langchain_core.messages import SystemMessage , HumanMessage, AIMessage
from dotenv import load_dotenv 
load_dotenv()

model = ChatMistralAI(model="ministral-3b-latest")

messages = [
    SystemMessage(content='you are a helpful assistant'),
    HumanMessage(content='tell me about langchain')
]

result = model.invoke(messages)

messages.append(AIMessage(content= result.content))

print(messages)

# With memory see 05