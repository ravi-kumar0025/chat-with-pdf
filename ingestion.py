from langchain_community.document_loaders import PyPDFLoader
from langchain_ollama import OllamaEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from config import CHUNK_OVERLAP, CHUNK_SIZE, EMBEDDING_DIMENSIONS, EMBEDDING_MODEL, PAGES_DELIMITER, PDF_FILE_PATH

def load_documents():
    loader = PyPDFLoader(file_path=PDF_FILE_PATH, pages_delimiter=PAGES_DELIMITER)
    docs = []
    for doc in loader.lazy_load():
        docs.append(doc)
    return docs

def split_documents(docs):
    splitter = RecursiveCharacterTextSplitter(chunk_size=CHUNK_SIZE, chunk_overlap=CHUNK_OVERLAP)
    return splitter.split_documents(docs)

def create_embeddings():
    return OllamaEmbeddings(model=EMBEDDING_MODEL, dimensions=EMBEDDING_DIMENSIONS)

def embed_documents(docs, embeddings):
    text = "\n".join(doc.page_content for doc in docs)
    return embeddings.embed_documents(text)
