from chat import run_chat
from ingestion import create_embeddings, load_documents, split_documents
from vector_store import create_or_load_vector_store, create_retriever
from bm25 import create_bm25_retriever

def ingestion():
    docs = load_documents()
    chunks = split_documents(docs)
    embeddings = create_embeddings()
    vector_store = create_or_load_vector_store(chunks, embeddings)
    
def chating():
    docs = load_documents()
    chunks = split_documents(docs)
    embeddings = create_embeddings()
    r2=create_bm25_retriever(chunks)
    vector_store = create_retriever(embeddings)
    r1 = vector_store.as_retriever(
        search_kwargs={"k": 2}
    )
    run_chat(r1,r2)



while True:
    chating()

# ingestion()

