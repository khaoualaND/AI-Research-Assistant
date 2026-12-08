
import chromadb

from src.embeddings.embedder import generate_embedding


CHROMA_PATH = "vector_store/chroma_db"
COLLECTION_NAME = "ai_research_assistant"


def get_collection():
    """
    Create or retrieve our persistent ChromaDB collection.
    """

    client = chromadb.PersistentClient(path=CHROMA_PATH)

    collection = client.get_or_create_collection(
        name=COLLECTION_NAME,
        metadata={"hnsw:space": "cosine"}
    )

    return collection


def store_chunk(
    chunk_id: str,
    text: str,
    embedding: list[float],
    metadata: dict
):
    """
    Store one text chunk, its embedding, and its metadata.
    """

    collection = get_collection()

    collection.add(
        ids=[chunk_id],
        documents=[text],
        embeddings=[embedding],
        metadatas=[metadata]
    )


def store_chunks(documents: list[dict]):
    """
    Generate embeddings and store multiple document chunks
    in ChromaDB.
    """

    collection = get_collection()

    for document in documents:
        text = document["text"]
        metadata = document["metadata"]

        chunk_id = (
            f"{metadata['source']}_{metadata['chunk_index']}"
        )

        embedding = generate_embedding(text)

        collection.upsert(
            ids=[chunk_id],
            documents=[text],
            embeddings=[embedding],
            metadatas=[metadata]
        )

    print(f"Stored {len(documents)} chunks in ChromaDB.")
