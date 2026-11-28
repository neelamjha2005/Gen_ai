from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate 
from dotenv import load_dotenv
from langchain_core.output_parsers import JsonOutputParser

model = ChatGoogleGenerativeAI(model = "gemini-3.5-flash")

parser = JsonOutputParser()
# 1st prompt

template = PromptTemplate(
    template = 'give me the age,and the city of a person\n {formate_instruction}',
    input_variables = [],
    partial_variables={"format_insruction": parser.get_format_instruction()}
)
prompt = template.format() 
print(prompt) 
result=model.invoke(prompt)
final_result = parser.parse(result.content)
print(final_result)
print(type(final_result)) 