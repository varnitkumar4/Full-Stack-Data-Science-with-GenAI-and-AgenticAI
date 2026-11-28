from langchain_community.document_loaders import WebBaseLoader
from langchain_openrouter import ChatOpenRouter
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenRouter(model="liquid/lfm-3-1.7b:free")

prompt = PromptTemplate(
    template= 'answer the following question \n {question} from the following text \n {text}',
    input_variables=['question','text']
)

parser = StrOutputParser()


url = 'https://en.wikipedia.org/wiki/Machine_learning'

loader = WebBaseLoader(url) # url ko list bana ke bhi pass kar sakte hai 

docs = loader.load()

# print(docs[0].page_content)
chain = prompt | model | parser

result = chain.invoke({'question':'why do we use machine learning',"text":docs[0].page_content})
print(result)