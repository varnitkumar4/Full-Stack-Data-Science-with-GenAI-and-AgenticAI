from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader('02_pypdfloader_practice_document.pdf')

docs = loader.load()

#print(docs)
#print(len(docs))

print(docs[0].page_content)