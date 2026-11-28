# directory_loader work use to convert folder files into the document object

from langchain_community.document_loaders import DirectoryLoader,PyPDFLoader
from langchain_google_genai import GoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser 
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
load_dotenv() 

loader = DirectoryLoader(path ='directry',
 glob = '*.pdf',
loader_cls = PyPDFLoader,
) 
docs = loader.lazy_load() 
print(docs)  