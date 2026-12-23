from langchain_qdrant import QdrantVectorStore
from qdrant_client import QdrantClient
from config import COLLECTION_NAME, QDRANT_URL

def create_client():
    return QdrantClient(url=QDRANT_URL)

def create_retriever(embeddings):
    return QdrantVectorStore.from_existing_collection(
    embedding=embeddings, 
    collection_name=COLLECTION_NAME,
    url=QDRANT_URL
    )

def create_or_load_vector_store(chunks, embeddings):
    client = create_client()

    if client.collection_exists(collection_name=COLLECTION_NAME):
        return QdrantVectorStore(
            client=client,
            collection_name=COLLECTION_NAME,
            embedding=embeddings,
        )

    return QdrantVectorStore.from_documents(
        documents=chunks,
        embedding=embeddings,
        collection_name=COLLECTION_NAME,
        url=QDRANT_URL,
    )
