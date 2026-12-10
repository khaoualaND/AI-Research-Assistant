
from src.retrieval.search import search_similar_chunks
from src.generation.llm import generate_answer


MAX_DISTANCE = 0.40


def answer_question(question: str, n_results: int = 3) -> dict:

    if not question.strip():
        raise ValueError("Question cannot be empty.")

    # Step 1: Retrieve relevant chunks
    retrieved_chunks = search_similar_chunks(
        query=question,
        n_results=n_results
    )

    # Step 2: Filter out irrelevant chunks
    relevant_chunks = [
        chunk for chunk in retrieved_chunks
        if chunk["distance"] <= MAX_DISTANCE
    ]

    # Step 3: Check whether relevant information exists
    if not relevant_chunks:
        return {
            "answer": (
                "I couldn't find relevant information "
                "in the company handbook."
            ),
            "sources": []
        }

    # Step 4: Build the context
    context_parts = [
        chunk["text"] for chunk in relevant_chunks
    ]

    context = "\n\n".join(context_parts)

    # Step 5: Generate the answer
    answer = generate_answer(
        question=question,
        context=context
    )

    # Step 6: Collect source information
    sources = [
    {
        "source": chunk["metadata"].get("source"),
        "chapter": chunk["metadata"].get("chapter"),
        "section": chunk["metadata"].get("section"),
        "page": chunk["metadata"].get("page"),
        "chunk_index": chunk["metadata"].get("chunk_index"),
        "distance": chunk["distance"]
    }
    for chunk in relevant_chunks
    ]
   

    return {
        "answer": answer,
        "sources": sources
    }
