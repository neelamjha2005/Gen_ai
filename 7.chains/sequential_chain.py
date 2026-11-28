from langchain_google_genai import ChatGoogleGenerativeAI 
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv()

prompt1 = PromptTemplate(
template = "write on this : {topic}",
input_variables = ['topic']
)
prompt2 = PromptTemplate(
template = "summarize the following \n :{text}",
input_variables = ['text']
)

model = ChatGoogleGenerativeAI(model="gemini-3.1-flash-lite", temperature=0.5, max_output_tokens=500)

parser = StrOutputParser()

chain = prompt1|model|parser|prompt2|model|parser 

result = chain.invoke({"topic":"unemployment in india"})

print(result)

chain.get_graph().print_ascii()