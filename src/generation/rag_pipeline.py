
from src.retrieval.search import search_similar_chunks
from src.generation.llm import generate_answer


def answer_question(question: str, n_results: int = 3) -> dict:

    if not question.strip():
        raise ValueError("Question cannot be empty.")

    # Step 1: Retrieve relevant chunks
    retrieved_chunks = search_similar_chunks(
        query=question,
        n_results=n_results
    )

    if not retrieved_chunks:
        return {
            "answer": "I couldn't find relevant information in the indexed documents.",
            "sources": []
        }

    # Step 2: Build the context
    context_parts = []

    for chunk in retrieved_chunks:
        context_parts.append(chunk["text"])

    context = "\n\n".join(context_parts)

    # Step 3: Generate the answer
    answer = generate_answer(
        question=question,
        context=context
    )

    # Step 4: Collect source information
    sources = [
        {
            "source": chunk["metadata"].get("source"),
            "chunk_index": chunk["metadata"].get("chunk_index"),
            "distance": chunk["distance"]
        }
        for chunk in retrieved_chunks
    ]

    return {
        "answer": answer,
        "sources": sources
    }
