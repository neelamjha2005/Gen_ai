# with structure_output_typed_dict = extract data from structured output using typed dict 
# type iof it 
# 1.simpledct format- use for the simple structured dsts 
# 2.annoted- use for the redundancy
# 3.litral - for the key value ex-: positive or negative reviews
# 4.more complex

from typing import TypedDict,Annotated,Optional
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

model = ChatGoogleGenerativeAI(model="gemini-3.5-flash")

# schema 
class Review(TypedDict):
    product_name:str
    product_id:int
    product_catg:str
    summary:Annotated[list[str],'brief summary of the product']
    sentiment:str
    pros:Annotated[Optional[list[str]],'if present than give otherwise not']
    pros:Annotated[Optional[list[str]],'if present than give otherwise not']

structure_o = model.with_structured_output(Review)

result = structure_o.invoke(

"""
Review 1: The product name is Samsung Galaxy M14, product ID is 101, and product category is Smartphone. The product offers excellent battery life, good camera quality, and smooth performance. It is worth buying. The overall sentiment is Positive.
,
Review 2: The product name is boAt Rockerz 450, product ID is 102, and product category is Headphones. The sound quality is average, but the design is attractive and comfortable to wear. The overall sentiment is Neutral.
,
Review 3: The product name is HP Pavilion Laptop, product ID is 103, and product category is Laptop. The laptop becomes slow during multitasking, and its battery backup is disappointing. The overall sentiment is Negative.
,
Review 4: The product name is Noise ColorFit Smartwatch, product ID is 104, and product category is Smartwatch. It has a beautiful design, accurate fitness tracking, useful features, and good value for money. The overall sentiment is Positive.
"""
)
print(result)



