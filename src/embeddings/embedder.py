
import ollama


EMBEDDING_MODEL = "bge-m3"


def generate_embedding(text: str) -> list[float]:
    """
    Generate an embedding vector for a text passage
    using the local BGE-M3 model.
    """

    if not text.strip():
        raise ValueError("Cannot generate an embedding for empty text.")

    response = ollama.embed(
        model=EMBEDDING_MODEL,
        input=text
    )

    embedding = response["embeddings"][0]

    return embedding
