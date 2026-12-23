# Hybrid RAG Pipeline

A modular, locally hosted Retrieval-Augmented Generation (RAG) application for intelligent question answering over PDF documents.

This project combines **hybrid retrieval (BM25 + dense vector search)**, **Reciprocal Rank Fusion (RRF)** and **Cross-Encoder reranking** to retrieve relevant document context before generating answers using locally hosted LLMs through Ollama.

## Features

- **PDF Processing:** Load and process PDF documents using LangChain.
- **Intelligent Chunking:** Split documents into overlapping chunks for context-aware retrieval.
- **Local Embeddings:** Generate document embeddings using Ollama.
- **Vector Search:** Store and retrieve document embeddings using Qdrant.
- **Hybrid Retrieval:** Combine semantic search and keyword-based retrieval.
- **Reciprocal Rank Fusion:** Merge results from multiple retrieval methods.
- **Query Transformation:** Support query expansion, rewriting and multi-query retrieval.
- **Cross-Encoder Reranking:** Improve retrieval relevance by reranking candidate documents.
- **Local LLM Inference:** Generate context-grounded answers using Ollama.

## Architecture

```text
                    DOCUMENT INGESTION
                           |
                           v
                      PDF Documents
                           |
                           v
                      PyPDFLoader
                           |
                           v
                  Recursive Text Splitting
                           |
                           v
                     Document Chunks
                           |
                +----------+----------+
                |                     |
                v                     v
          Ollama Embeddings       BM25 Index
                |                     |
                v                     |
          Qdrant Vector DB             |
                |                     |
                +----------+----------+
                           |
                           v
                    USER QUERY
                           |
                           v
                  Query Transformation
                           |
                           v
                +----------+----------+
                |                     |
                v                     v
          Dense Retrieval       BM25 Retrieval
                |                     |
                +----------+----------+
                           |
                           v
                 Ensemble Retrieval (RRF)
                           |
                           v
                    Deduplication
                           |
                           v
                 Cross-Encoder Reranking
                           |
                           v
                   Top Relevant Chunks
                           |
                           v
                  Ollama LLM Generation
                           |
                           v
                     FINAL ANSWER
```

## Tech Stack

| Category | Technology |
|---|---|
| Language | Python |
| RAG Framework | LangChain |
| PDF Processing | PyPDFLoader |
| Text Splitting | RecursiveCharacterTextSplitter |
| Embedding Model | Qwen3 Embedding |
| LLM | Qwen2.5 3B |
| LLM Runtime | Ollama |
| Vector Database | Qdrant |
| Keyword Retrieval | BM25 |
| Hybrid Retrieval | EnsembleRetriever |
| Rank Fusion | Reciprocal Rank Fusion |
| Reranking Model | BAAI/bge-reranker-v2-m3 |
| Reranking Integration | LangChain Hugging Face |

## Project Structure

```text
rag/
│
├── main.py                  # Application entry point
├── config.py                # Centralized configuration
├── ingestion.py             # PDF loading, chunking and embeddings
├── vector_store.py          # Qdrant client and vector operations
├── bm25.py                  # BM25 retriever initialization
├── query_transformation.py  # Query expansion, rewriting and multi-query
├── chat.py                  # Retrieval, reranking and answer generation
│
├── data/                    # Input PDF documents
├── requirements.txt         # Project dependencies
├── .gitignore
└── README.md
```
## Getting Started

### Prerequisites

- Python 3.10+
- [Ollama](https://ollama.com/)
- [Docker](https://www.docker.com/) (for running Qdrant)

### 1. Clone the repository

```bash
git clone <YOUR_REPOSITORY_URL>
cd <YOUR_PROJECT_DIRECTORY>
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Download Ollama models

```bash
ollama pull qwen2.5:3b
ollama pull qwen3-embedding:latest
```

### 4. Start Qdrant

```bash
docker run -d \
  --name qdrant \
  -p 6333:6333 \
  -p 6334:6334 \
  -v qdrant_storage:/qdrant/storage \
  qdrant/qdrant
```

Qdrant dashboard: [http://localhost:6333/dashboard](http://localhost:6333/dashboard)

### 5. Configure the project

Update `config.py` with your Qdrant URL, collection name, Ollama model names and PDF input directory.

### 6. Run the application

Place your PDF documents in the configured data directory and execute:

```bash
python main.py
```

On the initial run, documents are processed and their embeddings are stored in Qdrant. Subsequent runs can reuse the existing collection.

## How the Pipeline Works

1. **Ingestion:** PDF documents are loaded and split into overlapping chunks.
2. **Embedding:** Chunks are converted into dense vectors using Ollama.
3. **Indexing:** Vectors are stored in Qdrant, while BM25 builds a keyword index.
4. **Query Processing:** The user's question can be transformed into alternative search queries.
5. **Retrieval:** BM25 and Qdrant independently retrieve candidate chunks.
6. **Fusion:** RRF combines the ranked retrieval results.
7. **Deduplication:** Duplicate document chunks are removed.
8. **Reranking:** The Cross-Encoder scores candidate chunks against the original question and selects the most relevant results.
9. **Generation:** The selected context is passed to the Ollama LLM to generate the final answer.

## Future Improvements

- FastAPI integration for API-based access.
- Multi-user support and session-based chat history.
- Retrieval and answer-quality evaluation.
- Document-level filtering and source references.
- Docker Compose for simplified deployment.
- Web-based user interface.

## License

Specify the repository license before distributing or allowing reuse of this project.