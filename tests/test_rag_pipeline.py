
from src.generation.rag_pipeline import answer_question


question = "What is artificial intelligence?"

result = answer_question(question)

print("\nQuestion:", question)
print("\nAnswer:")
print(result["answer"])

print("\nSources:")
for source in result["sources"]:
    print(source)

