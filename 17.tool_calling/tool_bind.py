from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.tools import tool
from langchain_core.messages import HumanMessage
import requests
import os

# tool create 
@tool
def multiply (a:int,b:int)->int:
    "product of two numbers"
    return a*b


# tool binding
llm = ChatGoogleGenerativeAI( model="gemini-3.1-flash-lite")

binding = llm.bind_tools([multiply])  #hre can be add more tools in the given list if u want to bind 
print(binding)