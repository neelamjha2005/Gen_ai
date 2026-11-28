from langchain_core.prompts import PromptTemplate
from langchain_core.load import load
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
load_dotenv()

import streamlit as st
model = ChatGoogleGenerativeAI(model="gemini-3.5-flash")
st.header("Research Tool")

paper_input = st.selectbox( "Select Research Paper Name", ["Attention Is All You Need", "BERT: Pre-training of Deep Bidirectional Transformers", "GPT-3: Language Models are Few-Shot Learners", "Diffusion Models Beat GANs on Image Synthesis"] )

style_input = st.selectbox( "Select Explanation Style", ["Beginner-Friendly", "Technical", "Code-Oriented", "Mathematical"] ) 

length_input = st.selectbox( "Select Explanation Length", ["Short (1-2 paragraphs)", "Medium (3-5 paragraphs)", "Long (detailed explanation)"] )

template = load("template.json")
# fill the placeholder
prompt = template.invoke({

"paper_input":paper_input,
"style_input":style_input,
"length_input":length_input
})

template.save
if st.button("summarize"):
    result= model.invoke(prompt)
    st.write(result.content)
    

