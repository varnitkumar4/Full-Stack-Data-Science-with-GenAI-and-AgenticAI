from langchain_openrouter import ChatOpenRouter
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenRouter(
    model="liquid/lfm-3-1.7b:free"
)

response = model.invoke("Hello")
print(response.content)