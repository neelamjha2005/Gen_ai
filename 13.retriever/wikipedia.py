from langchain_community.vectorstores import FAISS
# vector_store_retriever
# maximak marginal relevance (mmr)
# multi query retriever 
# contextual compression retriever 
from langchain_google_genai import GoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_text_splitters import CHROMA

model = GoogleGenerativeAI(model="gemini-3.1-flash-lite")

