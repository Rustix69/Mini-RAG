from loader import extract_text
from processor import clean_text, chunk_text
from embeddings import generate_embeddings, client
from qdrant_store import create_collection, store_chunks
from retriever import retrieve
from prompt import build_context, build_prompt, truncate_context


PDF_PATH = "data/document.pdf"


# 1. Extract text from PDF
raw_text = extract_text(PDF_PATH)


# 2. Clean text
cleaned_text = clean_text(raw_text)


# 3. Convert text into tokens
tokens = cleaned_text.split()


# 4. Create chunks
chunks = chunk_text(
    tokens,
    chunk_size=500,
    overlap=50
)


# 5. Generate Gemini embeddings
embeddings = generate_embeddings(chunks)



# 6. Create Qdrant collection
create_collection(vector_size=len(embeddings[0]))


# 7. Store chunks + embeddings
stored_count = store_chunks(
    chunks,
    embeddings
)


# 8. Query and Retreival
query = input("Enter the Query : ")
results = retrieve(query, top_k=3)


# 9. Build Context

context = build_context(results)



# 10. Truncate Context
context = truncate_context(
    context,
    max_tokens=1000
)


# 11. Build Final Prompt
prompt = build_prompt(
    query,
    context
)

# 12. Generate Final Answer

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=prompt,
    config={
        "automatic_function_calling": {
            "disable": True
        }
    }
)

print("\n--- FINAL ANSWER ---")
print(response.text)