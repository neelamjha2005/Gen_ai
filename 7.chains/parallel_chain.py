from langchain_google_genai import ChatGoogleGenerativeAI 
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv 
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence, RunnableMap, RunnableParallel

load_dotenv()


model = ChatGoogleGenerativeAI(model = "gemini-3.1-flash-lite")

prompt1 = PromptTemplate(
    template = "make notes on the on the following text :{text}",
    input_variables = ["text"]
)
prompt2 = PromptTemplate(
    template = "generate 5 questions answer from the following text\n {text}",
    input_variables = ["text"]
)

prompt3 = PromptTemplate(
    template = "merge the provided notes and quiz into a single document \n notes->{notes} and quiz->{quiz}",
    input_variables = ["notes","quiz"]
)

parser = StrOutputParser()

p_chain = RunnableParallel({
    "notes": prompt1|model|parser,
    "quiz": prompt2|model|parser
})
merge_chain = prompt3|model|parser
chain = p_chain |merge_chain
text = " about the stakeholder management "
result = chain.invoke({"text": text})

print(result)




