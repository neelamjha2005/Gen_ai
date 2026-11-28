from langchain_huggingface import HuggingFaceEmbaddings 

embedding = HuggingFaceEmbaddings(model_name="sentence-transformers/all-MiniLM-L6-v2"
)
document = [
"delhi is the capital of india"
"lucknow is the capital of uttar pradesh"
"noida is the film city of uttar pradesh"
]

print(document)