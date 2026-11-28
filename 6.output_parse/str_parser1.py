from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate 
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser


model = ChatGoogleGenerativeAI(model = "gemini-3.5-flash")

#1st prompt
template1 = PromptTemplate(
    template = "write a detailed report on {topic}",
    input_variables = ['topic']
)

# 2nd prompt
template2 = PromptTemplate(
    template = "write 5 line summary on the following text.{text}",
    input_variables = ['text']
)

parser = StrOutputParser()
chain = template1|model|parser|template2|model|parser

result = chain.invoke({"topic":"ml"})
print(result)



