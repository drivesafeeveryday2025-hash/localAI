from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from config import (
    DB_DIR,
    EMBEDDING_MODEL,
    COLLECTION_NAME,
    DEFAULT_TOP_K,
    configure_windows_encoding,
)
from llm import get_torch_device

configure_windows_encoding()


def get_embedding_model(model_name: str = EMBEDDING_MODEL) -> HuggingFaceEmbeddings:
    """Returns initialized local PyTorch HuggingFaceEmbeddings instance."""
    device = get_torch_device()
    return HuggingFaceEmbeddings(
        model_name=model_name,
        model_kwargs={"device": device},
    )


def get_vector_store(embeddings: HuggingFaceEmbeddings | None = None) -> Chroma:
    """Connects to the persistent ChromaDB collection without re-indexing."""
    if embeddings is None:
        embeddings = get_embedding_model()
    return Chroma(
        collection_name=COLLECTION_NAME,
        persist_directory=str(DB_DIR),
        embedding_function=embeddings,
    )


def get_retriever(k: int = DEFAULT_TOP_K, embeddings: HuggingFaceEmbeddings | None = None):
    """Returns a retriever object configured for Top-K semantic search."""
    vs = get_vector_store(embeddings=embeddings)
    return vs.as_retriever(search_kwargs={"k": k})
