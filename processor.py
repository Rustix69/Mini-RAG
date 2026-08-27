import re

def clean_text(text) : 
    text = re.sub(r"\s+", " ", text)

    text = text.strip()

    return text

def chunk_text(tokens, chunk_size = 500, overlap = 50) : 
    chunks = []

    step = chunk_size - overlap

    for i in range(0, len(tokens), step) : 
        chunk = tokens[i:i+chunk_size]

        if chunk : 
            chunks.append(chunk)

    return chunks