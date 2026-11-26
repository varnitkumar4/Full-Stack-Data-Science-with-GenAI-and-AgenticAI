from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence , RunnableParallel, RunnablePassthrough
load_dotenv()


prompt1 = PromptTemplate(
    template= "Write a one line joke about {topic}",
    input_variables=['topic']
)

prompt2 = PromptTemplate(
    template= "explain the joke \n {text}",
    input_variables=['text']
)

model = ChatGroq(model = 'openai/gpt-oss-120b')
parser = StrOutputParser()

joke_gen_chain = RunnableSequence(prompt1 , model , parser)

parallel_chain = RunnableParallel({
    'joke' : RunnablePassthrough(),
    'explain' : RunnableSequence(prompt2 , model , parser)
})

final_chain = RunnableSequence(joke_gen_chain , parallel_chain)

result = final_chain.invoke({'topic':'AI'})
print(result)