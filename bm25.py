from langchain_community.retrievers import BM25Retriever

def create_bm25_retriever(chunks):
    retriever = BM25Retriever.from_documents(
        documents=chunks,
        k=5
    )

    return retriever