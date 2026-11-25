
from langchain_huggingface import HuggingFaceEmbeddings

embedding = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

result = embedding.embed_query(
    "Delhi is the capital of India"
)

print(result)
print("Dimensions:", len(result))

# this code is for localy download 



# from langchain_openai import OpenAIEmbeddings
# from dotenv import load_dotenv

# load_dotenv()

# embedding = OpenAIEmbeddings(model = "sentence-transformers/all-MiniLM-L6-v2", dimensions= 32)

# result = embedding.embed_query('Delhi is the capital of india')

# print(str(result))