from langchain_community.document_loaders import CSVLoader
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

loader = CSVLoader(file_path=r'C:\Users\Test\Python_NIT\34_Artificial Intelligence\02_GenAI\SelfWorks\06_RAG\01_Document_Loaders\05_employee_sales_learning_dataset.csv')

docs = loader.load()

chain = prompt | model | parser

result = chain.invoke({'question':'What is the sum of all employee salaries?', 'text':[(docs[i].page_content) for i in range(20)]})

print(result)

# print(len(docs))
# for i in range(0,10):
#     print(docs[i].page_content)
#     print()
#     print()