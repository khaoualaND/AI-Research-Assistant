
from src.retrieval.search import search_similar_chunks


query = "How many working hours are required per week?"

results = search_similar_chunks(query)

print("\nUser question:", query)
print("\nRetrieved chunks:\n")

for i, chunk in enumerate(results, start=1):
    print(f"Result {i}")
    print("Text:", chunk["text"])
    print("Metadata:", chunk["metadata"])
    print("Distance:", chunk["distance"])
    print("-" * 50)
