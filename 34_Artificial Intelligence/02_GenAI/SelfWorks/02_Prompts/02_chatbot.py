from langchain_mistralai import ChatMistralAI
from dotenv import load_dotenv

load_dotenv()

model = ChatMistralAI(model="ministral-14b-latest")

while True:
    user_input = input('You: ')
    if user_input == 'exit':
        break
    
    result =  model.invoke(user_input)
    print("AI :", result.content)


#            in this code not store previous chat to solve this see 03 code 
#            use a list for storing previous message