from langchain_google_genai import ChatGoogleGenerativeAI

from dotenv import load_dotenv  # dotenv import all secrets file from the .env file 

load_dotenv()
llm = ChatGoogleGenerativeAI(model="gemini-3.6-flash")
result = llm.invoke("What is the capital of India?")

print(result.content[0]['text'])
 