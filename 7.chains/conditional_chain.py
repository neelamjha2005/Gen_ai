from altair import condition
from langchain_google_genai import ChatGoogleGenerativeAI 
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv 
from langchain_core.output_parsers import StrOutputParser,PydanticOutputParser
from langchain_core.runnables import RunnableSequence, RunnableMap, RunnableParallel,RunnableBranch
from numpy import positive
from pydantic import BaseModel, Field 
from typing import Literal
load_dotenv()

model = ChatGoogleGenerativeAI(model = "gemini-3.1-flash-lite")

parser = StrOutputParser()
class feedback(BaseModel):
    sentiment: Literal['positive','negative'] = Field(description = 'give the sentiment of the feedback as positive or negative')

parser2 = PydanticOutputParser(pydantic_object=feedback)
prompt1 = PromptTemplate(
    template = "find out the sentiment of the following text as positive or negative\n{feedback}",
    input_variables = ["feedback"],
    partial_variables = {'format_instruction':parser2.get_format_instructions()}

)
classifier_chain = prompt1|model|parser2

result = classifier_chain.invoke({"feedback":'the dress is not fit to me'}).sentiment
print(result)
import conditional_chain

branch = RunnableBranch(
    (condition,chain)
    (condition,chain)
    (condition,chain)
)






