
from src.embeddings.embedder import generate_embedding


sample_text = """
Artificial intelligence allows computers to perform
tasks that normally require human intelligence.
"""

vector = generate_embedding(sample_text)

print("Embedding generated successfully!")
print("Vector dimensions:", len(vector))
print("First 10 values:", vector[:10])

assert len(vector) > 0
assert all(isinstance(value, float) for value in vector)

print("\nEmbedding test passed!")
