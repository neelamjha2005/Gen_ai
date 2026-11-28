import os 
from youtube_transcript_api import YouTubeTranscriptApi ,TranscriptsDisabled
from langchain_core.prompts import PromptTemplate
from langchain_google_genai import GoogleGenerativeAI
from langchain_text_splitters import RecursiveCharacterTextSplitter 

# step--1. indexing

video_id = "on1L_jblaw8"

try:
    api = YouTubeTranscriptApi()
    transcript_list = api.fetch(video_id,languages = ['en'])

# flatten it to plain text 
    transcript = ' '.join(chunk.text for chunk in transcript_list)

    print(transcript)

except TranscriptsDisabled:
    print('no caption available for this video.')







