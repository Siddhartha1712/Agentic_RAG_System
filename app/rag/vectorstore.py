import time

from langchain_core.documents import Document
from langchain_pinecone import PineconeVectorStore
from langchain_huggingface import HuggingFaceEmbeddings
from pinecone import Pinecone, ServerlessSpec

from app.core.config import get_settings


settings = get_settings()

_embeddings: HuggingFaceEmbeddings | None = None
_vectorstore: PineconeVectorStore | None = None


EMBEDDING_DIMENSIONS = {
    "all-minilm-l6-v2": 384,
}


def get_embedding_dimension(model_name: str | None = None) -> int:
    """Return the vector dimension of the configured embedding model."""

    name = (model_name or settings.embedding_model or "").strip()

    if not name:
        raise RuntimeError("Embedding model is not configured")

    normalized = name.lower()

    for model_suffix, dimension in EMBEDDING_DIMENSIONS.items():
        if normalized.endswith(model_suffix):
            return dimension

    raise ValueError(f"Unsupported embedding model: {name}")


def get_embeddings() -> HuggingFaceEmbeddings:
    """Initialize and cache the Hugging Face embedding model."""

    global _embeddings

    if _embeddings is None:
        _embeddings = HuggingFaceEmbeddings(
            model_name=settings.embedding_model,
            model_kwargs={"device": "cpu"},
            encode_kwargs={"normalize_embeddings": True},
        )

    return _embeddings


def ensure_index():
    """Create or connect to an existing Pinecone index."""

    if not settings.pinecone_api_key:
        raise RuntimeError("PINECONE_API_KEY is missing")

    desired_dimension = get_embedding_dimension()
    index_name = settings.pinecone_index_name

    pc = Pinecone(api_key=settings.pinecone_api_key)

    existing_indexes = pc.list_indexes().names()

    # Validate the existing index
    if index_name in existing_indexes:

        index_info = pc.describe_index(index_name)
        current_dimension = index_info.dimension

        if current_dimension != desired_dimension:
            raise ValueError(
                f"Index dimension mismatch. "
                f"Existing dimension: {current_dimension}, "
                f"Required dimension: {desired_dimension}. "
                f"Create a new Pinecone index."
            )

    # Create a new index if it does not exist
    else:
        pc.create_index(
            name=index_name,
            dimension=desired_dimension,
            metric="cosine",
            spec=ServerlessSpec(
                cloud="aws",
                region="us-east-1",
            ),
        )

    # Wait until the index is ready
    deadline = time.monotonic() + 120

    while not pc.describe_index(index_name).status["ready"]:
        if time.monotonic() >= deadline:
            raise TimeoutError("Pinecone index readiness timed out")

        time.sleep(1)

    return pc.Index(index_name)


def get_vectorstore() -> PineconeVectorStore:
    """Initialize and cache the Pinecone vector store."""

    global _vectorstore

    if _vectorstore is None:
        index = ensure_index()

        _vectorstore = PineconeVectorStore(
            index=index,
            embedding=get_embeddings(),
            namespace=settings.pinecone_namespace,
        )

    return _vectorstore


def get_retriever():
    """Return a retriever configured to retrieve top-k documents."""

    return get_vectorstore().as_retriever(
        search_kwargs={"k": settings.top_k}
    )


def add_documents(chunks: list[Document]) -> list[str]:
    """Generate embeddings and store document chunks in Pinecone."""

    store = get_vectorstore()

    return store.add_documents(chunks)