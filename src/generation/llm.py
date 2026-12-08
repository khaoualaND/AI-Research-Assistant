
import ollama


LLM_MODEL = "qwen3:4b"


def generate_answer(
    question: str,
    context: str
) -> str:
    """
    Generate an answer using Qwen3 based on
    the retrieved document context.
    """

    if not question.strip():
        raise ValueError("Question cannot be empty.")

    if not context.strip():
        raise ValueError("Context cannot be empty.")

    prompt = f"""
    You are an AI research assistant.

    Answer the user's question using ONLY the
    information provided in the context below.

    If the answer is not available in the context,
    clearly say that you cannot find the answer
    in the provided document.

    Context:
    {context}

    Question:
    {question}

    Answer:
    """

    response = ollama.generate(
        model=LLM_MODEL,
        prompt=prompt
    )

    return response["response"].strip()
