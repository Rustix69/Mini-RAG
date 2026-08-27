from qdrant_client import QdrantClient

from embeddings import client


COLLECTION_NAME = "mini-rag"


qdrant = QdrantClient(
    host="localhost",
    port=6333
)


def retrieve(query, top_k=3):

    # 1. Convert query into embedding
    result = client.models.embed_content(
        model="gemini-embedding-001",
        contents=query
    )

    query_embedding = result.embeddings[0].values

    # 2. Semantic search
    results = qdrant.query_points(
        collection_name=COLLECTION_NAME,
        query=query_embedding,
        limit=top_k,
        with_payload=True
    )

    # 3. Get the actual points
    results = results.points

    retrieved_chunks = []

    for result in results:
        retrieved_chunks.append({
            "text": result.payload["text"],
            "score": result.score
        })

    return retrieved_chunks