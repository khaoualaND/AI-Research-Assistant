
from src.generation.rag_pipeline import answer_question


questions = [
    "What are the company's standard office hours?",
    "How many annual leave days do employees receive?",
    "Does the company provide free accommodation for employees?"
]

for question in questions:
    result = answer_question(question)

print("\nQuestion:", question)
print("\nAnswer:")
print(result["answer"])

print("\nSources:")
for source in result["sources"]:
    print(source)

