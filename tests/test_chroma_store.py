
from src.embeddings.embedder import generate_embedding
from src.retrieval.chroma_store import store_chunk, get_collection


sample_text = """
Artificial intelligence allows computers to perform
tasks that normally require human intelligence.
"""

vector = generate_embedding(sample_text)

store_chunk(
    chunk_id="test_doc_001",
    text=sample_text,
    embedding=vector,
    metadata={
        "source": "test_document.txt",
        "chunk_index": 0
    }
)

collection = get_collection()

print("ChromaDB storage successful!")
print("Stored records:", collection.count())

result = collection.get(
    ids=["test_doc_001"],
    include=["documents", "metadatas"]
)

print("\nStored document:")
print(result["documents"][0])

print("\nStored metadata:")
print(result["metadatas"][0])

assert collection.count() >= 1
assert result["documents"][0] == sample_text

print("\nChromaDB test passed!")
