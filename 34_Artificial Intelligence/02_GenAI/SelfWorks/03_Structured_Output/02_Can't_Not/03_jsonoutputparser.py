
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(model = "gemini-2.5-flash-lite")

parser = JsonOutputParser()

# 1st prompt  -> detailed report
template = PromptTemplate(
    template='Give me the name, age and city of a famous cricketer \n {format_instruction}',
    input_variables=[],
    partial_variables={'format_instruction' : parser.get_format_instructions()}
)

# prompt = template.format()  # yha kuch pass nhi kar rhe hai ku ki input_variables me kuch nhi hai our ye ek static prompt hai ku ki user kuch nhi de rha hai 
# result = model.invoke(prompt)

# final_result = parser.parse(result.content)
# print(final_result)

chain = template | model | parser

result = chain.invoke({})  # kuch vejna prega is liye blank dict vej rhe hai    
print(result)

print(type(result)) 