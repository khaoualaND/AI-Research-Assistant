
from src.generation.llm import generate_answer


context = """
Artificial intelligence allows computers to perform
tasks that normally require human intelligence.
"""

question = "What is artificial intelligence?"


answer = generate_answer(question, context)

print("\nQuestion:", question)
print("\nGenerated answer:")
print(answer)
