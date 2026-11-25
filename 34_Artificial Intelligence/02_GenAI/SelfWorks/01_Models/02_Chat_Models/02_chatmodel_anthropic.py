from langchain_anthropic import ChatAnthropic
from dotenv import load_dotenv

load_dotenv()

model = ChatAnthropic(model = 'claude-sonnet-4-6')   # credit balance (means after rechare then run)

result = model.invoke("what is ml")
print(result.content)