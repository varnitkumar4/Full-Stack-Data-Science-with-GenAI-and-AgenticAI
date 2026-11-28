from langchain_community.document_loaders import PyPDFLoader , DirectoryLoader

loader = DirectoryLoader(
    path= r'C:\Users\Test\Python_NIT\34_Artificial Intelligence\02_GenAI\SelfWorks\06_RAG\01_Document_Loaders\03_books',
    glob='*.pdf',
    loader_cls= PyPDFLoader
)

docs = loader.load()

print(len(docs)) # return sum of all pages in all pdf

print(docs[0].page_content)

# when we use more larged deta like pdf,text then use lazy_load()