
from src.embeddings.embedder import generate_embedding
from src.retrieval.chroma_store import get_collection


def search_similar_chunks(
    query: str,
    n_results: int = 3
) -> list[dict]:
    """
    Search ChromaDB for the most relevant chunks
    based on the user's question.
    """

    if not query.strip():
        raise ValueError("Search query cannot be empty.")

    # Step 1: Generate an embedding for the user's question
    query_embedding = generate_embedding(query)

    # Step 2: Retrieve the ChromaDB collection
    collection = get_collection()

    # Step 3: Search for the most similar chunks
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=n_results
    )

    # Step 4: Organize the retrieved results
    retrieved_chunks = []

    for i in range(len(results["documents"][0])):
        retrieved_chunks.append({
            "text": results["documents"][0][i],
            "metadata": results["metadatas"][0][i],
            "distance": results["distances"][0][i]
        })

    return retrieved_chunks
