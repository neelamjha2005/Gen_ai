# pypdf ---- conert document_object to text 

from langchain_community.document_loaders import PyPDFLoader  
from langchain_google_genai import GoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser 
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
load_dotenv() 

loader = PyPDFLoader('cv.pdf')
pdf = loader.load()
print(pdf)
print(type(pdf))
print(pdf[0].page_content)
print(pdf[1].metadata)
