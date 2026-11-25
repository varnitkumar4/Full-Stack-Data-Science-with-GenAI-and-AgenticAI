from langchain_mistralai import ChatMistralAI
from langchain_core.messages import SystemMessage , AIMessage , HumanMessage
from dotenv import load_dotenv

load_dotenv()

model = ChatMistralAI(model="ministral-8b-latest")

chat_history = [SystemMessage(content='you are a helpful assistant')]

while True:
    user_input = input('You: ')
    chat_history.append(HumanMessage(content=user_input))
    if user_input == 'exit':
        break
    
    result =  model.invoke(chat_history)
    chat_history.append(AIMessage(content=result.content))
    print("AI :", result.content)
print()
print()
print(chat_history)

# ye hai staic ab banayenge dynamic (chatpromptTemplate)  see 06