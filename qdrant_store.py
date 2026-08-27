import os
from dotenv import load_dotenv
from qdrant_client import QdrantClient
from qdrant_client.models import PointStruct, VectorParams, Distance

load_dotenv()
COLLECTION_NAME = 'mini-rag'


client = QdrantClient(
    host="localhost",
    port=6333
)

def create_collection(vector_size=3072):
    if client.collection_exists(collection_name=COLLECTION_NAME):
        return

    client.create_collection(
        collection_name=COLLECTION_NAME,
        vectors_config= VectorParams(
            size=vector_size,
            distance=Distance.COSINE
        )
    )

def store_chunks(chunks, embeddings):
    points = []

    for i, (chunk, embedding) in enumerate(zip(chunks, embeddings)):
        point = PointStruct(
            id=i,
            vector=embedding,
            payload= {
                "text" : " ".join(chunk)
            }
        )
        points.append(point)

    client.upsert(
        collection_name=COLLECTION_NAME,
        points=points
    )

    return len(points)
