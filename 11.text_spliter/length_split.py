# length based splitter -- used to split text into the chunks of specified length(characters).

from langchain_text_splitters import CharacterTextSplitter 
text = """
Python is a programming language.
LangChain is a framework for developing applications using language models.
Text splitting helps divide large documents into smaller chunks.
"""
splitter = CharacterTextSplitter(chunk_size=50, chunk_overlap=0,separator=" ")
print(splitter)

result = splitter.split_text(text)

print(result)