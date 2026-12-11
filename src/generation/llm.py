
import ollama


LLM_MODEL = "qwen3:4b"


def generate_answer(
    question: str,
    context: str
) -> str:
    """
    Generate a concise, grounded answer using Qwen3.
    """

    if not question.strip():
        raise ValueError("Question cannot be empty.")

    if not context.strip():
        raise ValueError("Context cannot be empty.")

    prompt = f"""
You are Atlas Digital Solutions' internal HR assistant.

Your task is to answer employee questions using ONLY
the information provided in the company handbook context.

Follow these rules carefully:

1. Answer the employee's question directly and clearly.
2. Use only facts explicitly supported by the context.
3. Do not invent, assume, or add company policies.
4. If information is missing, say:
   "I couldn't find this information in the company handbook."
5. Avoid repeating the same information.
6. Keep answers concise and professional.
7. If the question contains multiple parts, answer only
   the parts supported by the context.

Company handbook context:
{context}

Employee question:
{question}

Answer:
"""

    response = ollama.generate(
    model=LLM_MODEL,
    prompt=prompt,
    keep_alive="30m"
)

    return response["response"].strip()
