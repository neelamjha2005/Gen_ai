from langchain_community.document_loaders import TextLoader  
from langchain_google_genai import GoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser 
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
load_dotenv() 
model = GoogleGenerativeAI(model="gemini-3.1-flash-lite")
parser = StrOutputParser()
prompt = PromptTemplate (
    template = "write a summary for the following text {text}",
    input_variables = ["text"]
)


loader = TextLoader('environ.txt', encoding='utf-8')

docs = loader.load()
print(type(docs))
print(len(docs))
chain = prompt | model | parser

print(chain.docs[0].page_content) 