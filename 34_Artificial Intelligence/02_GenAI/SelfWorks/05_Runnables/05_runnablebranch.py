from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence , RunnableParallel, RunnablePassthrough , RunnableLambda, RunnableBranch
load_dotenv()


prompt1 = PromptTemplate(
    template= "Write a detailed report on {topic}",
    input_variables=['topic']
)

prompt2 = PromptTemplate(
    template= "Summarize the following text in 5 line \n {text}",
    input_variables=['text']
)

model = ChatGroq(model = 'openai/gpt-oss-120b')
parser = StrOutputParser()

repot_gen_chain = RunnableSequence(prompt1 , model , parser)

branch_chain = RunnableBranch(
    (lambda x: len(x.split())>300, RunnableSequence(prompt2 , model , parser)),
    RunnablePassthrough()
)
final_chain = RunnableSequence(repot_gen_chain , branch_chain)

result = final_chain.invoke({'topic':'Russia vs ukraine'})

print(result)   