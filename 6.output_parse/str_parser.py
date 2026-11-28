from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate 
from dotenv import load_dotenv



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
prompt1 = template1.invoke({'topic': 'Artificial Intelligence'})

result1 = model.invoke(prompt1)
print(result1)


prompt2 = template2.invoke({'text': result1.content})
result2 = model.invoke(prompt2)
print(result2.content)