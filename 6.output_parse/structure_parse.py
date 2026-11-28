from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate 
from dotenv import load_dotenv
from langchain.output_parsers import StructureOutputParser,ResponseSchema

model = ChatGoogleGenerativeAI(model = "gemini-3.5-flash")


template = PromptTemplate(
    template = 'give me the age,and the city of a person\n {formate_instruction}',
    input_variables = [],
    partial_variables={"format_insruction": parser.get_format_instruction()}
)