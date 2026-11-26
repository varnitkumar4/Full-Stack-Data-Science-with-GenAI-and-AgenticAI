from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence , RunnableParallel, RunnablePassthrough , RunnableLambda
load_dotenv()


prompt = PromptTemplate(
    template= "Write a one line joke about {topic}",
    input_variables=['topic']
)

model = ChatGroq(model = 'openai/gpt-oss-120b')
parser = StrOutputParser()

joke_chain =RunnableSequence(prompt , model , parser)

parallel_chain = RunnableParallel({
    'joke': RunnablePassthrough(),
    'word_count': RunnableLambda(lambda x :len(x.split()))
})

final_joke = RunnableSequence(joke_chain , parallel_chain)

result = final_joke.invoke({'topic':'Mobile'})

print(result)