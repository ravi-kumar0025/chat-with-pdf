from prompts import build_system_prompt
from bm25 import create_bm25_retriever
from query_transformation import transform

from ollama import ChatResponse, chat
from config import CHAT_MODEL
from langchain_classic.retrievers import EnsembleRetriever

from langchain_classic.retrievers.contextual_compression import ContextualCompressionRetriever
from langchain_classic.retrievers.document_compressors import CrossEncoderReranker
from langchain_community.cross_encoders import HuggingFaceCrossEncoder

def run_chat(r1,r2):
    while True:
        query = input("user: ")
        queries = transform(query)
        
        ensemble_retriever = EnsembleRetriever(
        retrievers=[r1, r2],
            weights=[0.5, 0.5]
        )
        
        dup_results=[]
        for q in queries:
            result = ensemble_retriever.invoke(q)
            dup_results.append(result)
        
        # ab karna hoga deduplication
        results = []
        seen = set()

        for docs in dup_results:
            for doc in docs:
                key = (
                    doc.page_content,
                    doc.metadata.get("source"),
                    doc.metadata.get("page")
                )

                if key not in seen:
                    seen.add(key)
                    results.append(doc)
                    
                    
        # ab karni hogi reranking of the docs
        cross_encoder = HuggingFaceCrossEncoder(model_name="BAAI/bge-reranker-v2-m3")
        reranker = CrossEncoderReranker(model=cross_encoder, top_n=3)

        compression_retriever = ContextualCompressionRetriever(
            base_compressor=reranker,
            base_retriever=ensemble_retriever,
        )

        results = compression_retriever.invoke(query)
        
        # ab hogi baat-chit
        response: ChatResponse = chat(model=CHAT_MODEL, messages=[
            {"role": "system", "content": build_system_prompt(results)},
            {"role": "user", "content": query},
        ])
        print(response.message.content)

