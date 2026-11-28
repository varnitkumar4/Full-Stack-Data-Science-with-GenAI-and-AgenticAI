from langchain_community.document_loaders import TextLoader
from langchain_openrouter import ChatOpenRouter
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenRouter(model="liquid/lfm-3-1.7b:free")

prompt = PromptTemplate(
    template= 'write a summary for the folloeing poem - \n {poem}',
    input_variables=['poem']
)

parser = StrOutputParser()



loader = TextLoader('01_cricket.txt',encoding='utf-8')

docs = loader.load()
#print(docs)

# print(type(docs))
#print(docs[0])
chain = prompt | model | parser 

result = chain.invoke({'poem':docs[0].page_content})

print(result)
