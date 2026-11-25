from langchain_mistralai import ChatMistralAI
from dotenv import load_dotenv

load_dotenv()

model = ChatMistralAI(model="ministral-8b-latest")

chat_history = []

while True:
    user_input = input('You: ')
    chat_history.append(user_input)
    if user_input == 'exit':
        break
    
    result =  model.invoke(chat_history)
    chat_history.append(result)
    print("AI :", result.content)
print()
print()
print(chat_history)

# problem : 
# - jab context bara ho jayega to AI ko ye bata nhi chalega ki list me kon sa message kiska hai user ka ya phir AI ka Tab aaya mssages see 04