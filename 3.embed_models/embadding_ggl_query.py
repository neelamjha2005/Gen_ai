from langchain_google_genai import GoogleGenerativeAIEmbeddings
embadding = GoogleGenerativeAIEmbeddings(model_name = "gemini-embedding-2",output_dimensionality="32")

text = "india is subcontinent country"
vector = embadding.embed_query(text)

print(str(vector))
