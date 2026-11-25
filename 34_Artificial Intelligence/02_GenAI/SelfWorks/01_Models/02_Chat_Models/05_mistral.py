from dotenv import load_dotenv
load_dotenv()
# from langchain.chat_models import init_chat_model

from langchain_mistralai import ChatMistralAI

model = ChatMistralAI(model="ministral-3b-latest",temperature=0,max_tokens=50) # temperature agar 1 ke aas pass hai to matlab usme thora mathematiccal use hai is liye 1 kiya gya hai 

response = model.invoke("Write a poem on indian culturte")
print(response.content)