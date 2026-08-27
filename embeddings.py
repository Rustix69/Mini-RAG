import os

from google import genai
from dotenv import load_dotenv

load_dotenv()

api_key =  os.getenv("GEMINI_API_KEY")

if not api_key : 
    print("API key not found")


client = genai.Client(api_key = api_key)

def generate_embeddings(chunks):

    result = client.models.embed_content(
        model="gemini-embedding-001",
        contents=chunks
    )

    embeddings = []

    for embedding in result.embeddings:
        embeddings.append(embedding.values)

    return embeddings